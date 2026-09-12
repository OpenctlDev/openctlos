#!/usr/bin/env python3
"""Talk to the OpenctlOS lab without remembering anything.

    python infrastructure/proxmox/scripts/lab.py audit
    python infrastructure/proxmox/scripts/lab.py vms
    python infrastructure/proxmox/scripts/lab.py node-exec "pvesm status"
    python infrastructure/proxmox/scripts/lab.py guest-exec 101 "uname -a"
    python infrastructure/proxmox/scripts/lab.py guest-ip 101

Credentials come from the git-ignored .env at the repository root (see .env.example).
Nothing here prints a credential, and nothing here writes to the host unless the subcommand
says so.

Safety: every write path refuses to touch a VM id that is not in OWNED_VMIDS. The lab host
runs unrelated workloads (VM 100), and they are not ours - see AGENTS.md in this directory.

The guest network is not routable from a developer machine, so guest commands are tunnelled
through the node over SSH. That is why this script exists rather than a list of manual steps.

Requires: pip install paramiko pyyaml
"""

from __future__ import annotations

import argparse
import json
import pathlib
import ssl
import sys
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[3]
NODE_NAME = "proxmox-debian"
OWNED_VMIDS = {101}          # extend only together with VMS.md
GUEST_USER = "openctl"


def env() -> dict:
    path = ROOT / ".env"
    if not path.exists():
        sys.exit("no .env at the repository root; copy .env.example and fill it in")
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if "=" in line and not line.strip().startswith("#"):
            key, value = line.split("=", 1)
            out[key.strip()] = value.strip()
    return out


def node_address(config: dict) -> str:
    # PROXMOX_HOST may be a tailnet name that a developer machine cannot resolve, so allow an
    # explicit address override in .env (PROXMOX_ADDR).
    return config.get("PROXMOX_ADDR") or config["PROXMOX_HOST"]


# ---------------------------------------------------------------- API (read-only helpers)

def api_session(config: dict):
    base = f"https://{node_address(config)}:8006/api2/json"
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE   # PROX-002: pin the fingerprint instead
    user = config["PROXMOX_SERVER_ACCOUNT"]
    user = user if "@" in user else user + "@pam"
    body = urllib.parse.urlencode(
        {"username": user, "password": config["PROXMOX_SERVER_ACCOUNT_PASSWORD"]}
    ).encode()
    with urllib.request.urlopen(base + "/access/ticket", data=body, context=context, timeout=20) as response:
        ticket = json.load(response)["data"]
    headers = {"Cookie": f"PVEAuthCookie={ticket['ticket']}"}

    def get(path: str):
        request = urllib.request.Request(base + path, headers=headers)
        with urllib.request.urlopen(request, context=context, timeout=30) as response:
            return json.load(response)["data"]

    return get


# ---------------------------------------------------------------- SSH

def node_client(config: dict):
    import paramiko

    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(
        node_address(config),
        username=config["PROXMOX_SERVER_ACCOUNT"],
        password=config["PROXMOX_SERVER_ACCOUNT_PASSWORD"],
        timeout=20, look_for_keys=False, allow_agent=False,
    )
    return client


def run(client, command: str, timeout: int = 600):
    _, stdout, stderr = client.exec_command(command, timeout=timeout)
    out = stdout.read().decode()
    err = stderr.read().decode()
    return stdout.channel.recv_exit_status(), out, err


def guest_ip(client, vmid: int) -> str:
    """Find a guest's address from the node's ARP table, by its configured MAC."""
    _, config_text, _ = run(client, f"qm config {vmid}")
    mac = ""
    for line in config_text.splitlines():
        if line.startswith("net0:") and "=" in line:
            mac = line.split("virtio=", 1)[-1].split(",")[0].strip().lower()
    if not mac:
        sys.exit(f"vm {vmid}: no net0 MAC in the configuration")
    _, neighbours, _ = run(client, f"ip neigh | grep -i '{mac}' | grep -v fe80 | head -1")
    if not neighbours.strip():
        # the guest may simply be quiet; provoke ARP on the bridge subnet
        run(client, "for i in $(seq 1 254); do ping -c1 -W1 192.168.86.$i >/dev/null 2>&1 & done; wait",
            timeout=120)
        _, neighbours, _ = run(client, f"ip neigh | grep -i '{mac}' | grep -v fe80 | head -1")
    if not neighbours.strip():
        sys.exit(f"vm {vmid}: address not found; is it running and on the network?")
    return neighbours.split()[0]


def guest_client(config: dict, node, vmid: int):
    """SSH into a guest through the node, using the developer's own key."""
    import paramiko

    address = guest_ip(node, vmid)
    channel = node.get_transport().open_channel(
        "direct-tcpip", (address, 22), ("127.0.0.1", 0)
    )
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    key_path = pathlib.Path.home() / ".ssh" / "id_ed25519"
    client.connect(
        address, username=GUEST_USER, sock=channel,
        key_filename=str(key_path), look_for_keys=False, allow_agent=False, timeout=30,
    )
    return client, address


# ---------------------------------------------------------------- subcommands

def cmd_audit(config: dict) -> int:
    get = api_session(config)
    gb = lambda value: round((value or 0) / 1024 ** 3, 1)
    status = get(f"/nodes/{NODE_NAME}/status")
    print(f"node        {NODE_NAME}  PVE {get('/version')['version']}")
    cpu = status.get("cpuinfo", {})
    print(f"cpu         {cpu.get('model')}  {cpu.get('cores')} cores / {cpu.get('cpus')} threads")
    memory = status.get("memory", {})
    print(f"memory      {gb(memory.get('total'))} GB total, {gb(memory.get('free'))} GB free")
    for store in get(f"/nodes/{NODE_NAME}/storage"):
        print(f"storage     {store['storage']:<16} {gb(store.get('avail'))} GB free of {gb(store.get('total'))} GB")
    for interface in get(f"/nodes/{NODE_NAME}/network"):
        if interface.get("type") == "bridge":
            print(f"bridge      {interface.get('iface')}  {interface.get('cidr', '-')}  ports={interface.get('bridge_ports', '-')}")
    return 0


def cmd_vms(config: dict) -> int:
    get = api_session(config)
    gb = lambda value: round((value or 0) / 1024 ** 3, 1)
    for vm in sorted(get("/cluster/resources?type=vm"), key=lambda item: item.get("vmid", 0)):
        owner = "ours" if vm.get("vmid") in OWNED_VMIDS else "NOT OURS"
        print(f"{vm.get('vmid'):<5} {vm.get('name', ''):<24} {vm.get('status'):<9} "
              f"cpu={vm.get('maxcpu')} mem={gb(vm.get('maxmem'))}G  [{owner}]")
    return 0


def cmd_node_exec(config: dict, command: str) -> int:
    node = node_client(config)
    code, out, err = run(node, command)
    node.close()
    print(out.rstrip())
    if err.strip():
        print(err.rstrip(), file=sys.stderr)
    return code


def cmd_guest_exec(config: dict, vmid: int, command: str) -> int:
    if vmid not in OWNED_VMIDS:
        sys.exit(f"vm {vmid} is not in OWNED_VMIDS - refusing to touch a machine that is not ours")
    node = node_client(config)
    guest, address = guest_client(config, node, vmid)
    code, out, err = run(guest, command)
    guest.close()
    node.close()
    print(out.rstrip())
    if err.strip():
        print(err.rstrip(), file=sys.stderr)
    return code


def cmd_sync(config: dict, vmid: int, destination: str) -> int:
    """Copy the committed tree to a guest, so a build runs from what git holds, not from a
    developer's uncommitted state."""
    import subprocess
    import tempfile

    if vmid not in OWNED_VMIDS:
        sys.exit(f"vm {vmid} is not in OWNED_VMIDS - refusing to touch a machine that is not ours")

    commit = subprocess.run(
        ["git", "rev-parse", "--short", "HEAD"],
        cwd=str(ROOT), capture_output=True, text=True, check=True,
    ).stdout.strip()

    with tempfile.TemporaryDirectory() as workdir:
        archive = pathlib.Path(workdir) / "tree.tar.gz"
        subprocess.run(
            ["git", "archive", "--format=tar.gz", "-o", str(archive), "HEAD"],
            cwd=str(ROOT), check=True,
        )
        node = node_client(config)
        guest, address = guest_client(config, node, vmid)
        sftp = guest.open_sftp()
        sftp.put(str(archive), "/tmp/openctlos-tree.tar.gz")
        sftp.close()
        code, out, err = run(
            guest,
            f"rm -rf {destination} && mkdir -p {destination} && "
            f"tar -xzf /tmp/openctlos-tree.tar.gz -C {destination} && "
            f"printf '%s\n' '{commit}' > {destination}/.openctl-source-commit && "
            f"rm -f /tmp/openctlos-tree.tar.gz && ls {destination} | head -20",
        )
        print(out.rstrip())
        if err.strip():
            print(err.rstrip(), file=sys.stderr)
        print(f"synced {commit} to {GUEST_USER}@{address}:{destination}")
        guest.close()
        node.close()
        return code


def cmd_guest_ip(config: dict, vmid: int) -> int:
    node = node_client(config)
    print(guest_ip(node, vmid))
    node.close()
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("audit", help="print measured node capacity (read-only)")
    sub.add_parser("vms", help="list VMs and mark which are ours (read-only)")
    node_exec = sub.add_parser("node-exec", help="run a command on the Proxmox node")
    node_exec.add_argument("shell_command")
    guest_exec = sub.add_parser("guest-exec", help="run a command inside one of our guests")
    guest_exec.add_argument("vmid", type=int)
    guest_exec.add_argument("shell_command")
    guest_ip_parser = sub.add_parser("guest-ip", help="print a guest's address")
    guest_ip_parser.add_argument("vmid", type=int)
    sync = sub.add_parser("sync", help="copy the committed tree (git HEAD) into a guest")
    sync.add_argument("vmid", type=int)
    sync.add_argument("destination", nargs="?", default="~/openctlos")

    args = parser.parse_args()
    config = env()

    if args.command == "audit":
        return cmd_audit(config)
    if args.command == "vms":
        return cmd_vms(config)
    if args.command == "node-exec":
        return cmd_node_exec(config, args.shell_command)
    if args.command == "guest-exec":
        return cmd_guest_exec(config, args.vmid, args.shell_command)
    if args.command == "guest-ip":
        return cmd_guest_ip(config, args.vmid)
    if args.command == "sync":
        return cmd_sync(config, args.vmid, args.destination)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
