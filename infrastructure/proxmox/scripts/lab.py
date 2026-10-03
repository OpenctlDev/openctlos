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

Safety: every write path refuses to touch a VM without a definition in infrastructure/proxmox/vms/. The lab host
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

# Remote output is UTF-8 and often contains characters a Windows console cannot encode
# (systemd uses emoji in its output). Losing a character is acceptable; crashing on it is not.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

ROOT = pathlib.Path(__file__).resolve().parents[3]
NODE_NAME = "proxmox-debian"
VM_DEFS = pathlib.Path(__file__).resolve().parent.parent / "vms"
GUEST_USER = "openctl"


def vm_definitions() -> dict:
    """Every VM this project owns, keyed by vmid, read from infrastructure/proxmox/vms/.

    The definitions are the source of ownership: a machine with no definition is not ours,
    and no write path here will touch it."""
    import yaml

    out = {}
    for path in sorted(VM_DEFS.glob("*.yaml")):
        spec = yaml.safe_load(path.read_text(encoding="utf-8"))
        out[int(spec["vmid"])] = spec
    return out


def require_ours(vmid: int) -> dict:
    definitions = vm_definitions()
    if vmid not in definitions:
        sys.exit(
            f"vm {vmid} has no definition in {VM_DEFS} - refusing to touch a machine that is "
            f"not ours (see infrastructure/proxmox/AGENTS.md)"
        )
    return definitions[vmid]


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
        owner = "ours" if vm.get("vmid") in vm_definitions() else "NOT OURS"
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
    require_ours(vmid)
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

    require_ours(vmid)

    # The full hash and the commit time are build inputs (build/scripts/build-image.sh): an
    # abbreviated hash changes length between repositories, and the commit time is what
    # makes two builds of one commit stamp identical timestamps.
    commit = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT), capture_output=True, text=True, check=True,
    ).stdout.strip()
    epoch = subprocess.run(
        ["git", "log", "-1", "--format=%ct", "HEAD"],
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
        # Replace the tracked tree, but keep .build: it holds build output that is expensive
        # to reproduce and is not in git. Root owns some of it (the disk builder runs
        # privileged), which is why the removal goes through sudo.
        code, out, err = run(
            guest,
            f"mkdir -p {destination} && "
            f"sudo find {destination} -mindepth 1 -maxdepth 1 ! -name .build "
            f"-exec rm -rf {{}} + && "
            f"tar -xzf /tmp/openctlos-tree.tar.gz -C {destination} && "
            f"printf '%s\n' '{commit}' > {destination}/.openctl-source-commit && "
            f"printf '%s\n' '{epoch}' > {destination}/.openctl-source-epoch && "
            f"chmod +x {destination}/dev {destination}/build/scripts/*.sh "
            f"{destination}/core/cli/src/octl && "
            f"rm -f /tmp/openctlos-tree.tar.gz && ls {destination} | wc -l",
        )
        guest.close()
        node.close()
        if err.strip():
            print(err.rstrip(), file=sys.stderr)
        if code != 0:
            print(f"sync FAILED (exit {code}); the tree on vm {vmid} may be incomplete",
                  file=sys.stderr)
            return code
        print(f"synced {commit} to {GUEST_USER}@{address}:{destination} "
              f"({out.strip()} entries)")
        return 0


def cmd_publish_disk(config: dict, vmid: int, guest_path: str, name: str) -> int:
    """Move a built disk image from a guest to the node's template directory.

    The guest serves it over HTTP on the lab bridge and the node fetches it, so no credential
    has to be copied into the guest and nothing large passes through a developer machine."""
    require_ours(vmid)
    node = node_client(config)
    guest, address = guest_client(config, node, vmid)

    code, out, _ = run(guest, f"test -r {guest_path} && stat -c %s {guest_path}")
    if code != 0:
        sys.exit(f"no readable file at {guest_path} on vm {vmid}")
    size = int(out.strip())
    print(f"publishing {guest_path} ({round(size / 1024 ** 3, 2)} GB) from vm {vmid}")

    serve_dir = guest_path.rsplit("/", 1)[0]
    filename = guest_path.rsplit("/", 1)[1]
    guest.exec_command(f"cd {serve_dir} && timeout 1800 python3 -m http.server 8099 >/dev/null 2>&1")
    target = f"/var/lib/vz/template/openctlos/{name}"
    code, out, err = run(
        node,
        f"mkdir -p /var/lib/vz/template/openctlos && "
        f"curl -fsS --retry 5 --retry-delay 2 -o {target} http://{address}:8099/{filename} && "
        f"ls -lh {target}",
        timeout=3600,
    )
    print(out.strip() or err.strip())
    run(guest, "pkill -f 'http.server 8099' || true")
    guest.close()
    node.close()
    if code != 0:
        return code
    print(f"published to {target} on the node")
    return 0


def cmd_vm_create(config: dict, name: str) -> int:
    """Create one of our VMs from its definition in infrastructure/proxmox/vms/."""
    spec_path = VM_DEFS / f"{name}.yaml"
    if not spec_path.exists():
        sys.exit(f"no definition at {spec_path}")
    import yaml

    spec = yaml.safe_load(spec_path.read_text(encoding="utf-8"))
    vmid = int(spec["vmid"])
    require_ours(vmid)

    node = node_client(config)
    code, out, _ = run(node, f"qm status {vmid} 2>&1 | head -1")
    if "status:" in out:
        print(f"vm {vmid} already exists: {out.strip()}")
        node.close()
        return 0

    create = [
        f"qm create {vmid}",
        f"--name {spec['name']}",
        f"--cores {spec['cores']} --sockets 1 --cpu host",
        f"--memory {spec['memory']} --balloon {spec.get('balloon', 0)}",
        f"--net0 virtio,bridge={spec.get('bridge', 'vmbr0')}",
        "--ostype l26 --agent enabled=1 --onboot 0 --serial0 socket --vga serial0",
        f"--scsihw virtio-scsi-single --tags {spec.get('tags', 'openctlos')}",
    ]
    if spec.get("bios") == "ovmf":
        create.append(f"--bios ovmf --machine {spec.get('machine', 'q35')} "
                      f"--efidisk0 {spec['storage']}:1,efitype=4m,pre-enrolled-keys=0")
    code, out, err = run(node, " ".join(create))
    print(out.strip() or err.strip())
    if code != 0:
        node.close()
        return code

    if spec.get("disk_image"):
        code, out, err = run(
            node,
            f"qm importdisk {vmid} {spec['disk_image']} {spec['storage']} --format qcow2",
            timeout=3600,
        )
        print(out.strip()[-300:] or err.strip()[-300:])
        run(node, f"qm set {vmid} --scsi0 {spec['storage']}:{vmid}/vm-{vmid}-disk-1.qcow2,"
                  f"iothread=1,discard=on,ssd=1 --boot order=scsi0")
    elif spec.get("disk_gb"):
        run(node, f"qm set {vmid} --scsi0 {spec['storage']}:{spec['disk_gb']},"
                  f"iothread=1,discard=on,ssd=1 --boot order=scsi0")

    code, out, _ = run(node, f"qm config {vmid}")
    print(out.strip())
    node.close()
    print(f"created vm {vmid} ({spec['name']}) - record it in infrastructure/proxmox/VMS.md")
    return 0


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
    publish = sub.add_parser("publish-disk", help="move a built disk image from a guest to the node")
    publish.add_argument("vmid", type=int)
    publish.add_argument("guest_path")
    publish.add_argument("name")
    vm_create = sub.add_parser("vm-create", help="create one of our VMs from its definition")
    vm_create.add_argument("name")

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
    if args.command == "publish-disk":
        return cmd_publish_disk(config, args.vmid, args.guest_path, args.name)
    if args.command == "vm-create":
        return cmd_vm_create(config, args.name)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
