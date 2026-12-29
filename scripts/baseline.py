"""Reconcile the operator archives without extracting or publishing host data."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import tarfile

DIGESTS = {
    'g01': '7a104dbe4d6e6544eea07cb0be8478fc2384a65c28648ce8fd65989031692018',
    'g02': 'e0d329a8e523a4cab6a63f0bc68e615025a3a900b7b8d36cbb974d113a808f68',
}
RETAIN = set('base linux-zen intel-ucode linux-firmware btrfs-progs cryptsetup grub '
             'networkmanager plasma-desktop kwin konsole fish systemd git snapper '
             'pipewire wireplumber mesa vulkan-radeon weechat deskflow wl-clipboard '
             'firewalld openssh archlinux-keyring sudo'.split())
OPTIONAL = set('gcc make python nodejs npm rust cargo podman libvirt qemu-desktop '
               'r sqlite clang cmake gdb jupyterlab'.split())


def verified(path, gate):
    root = 'nemesis-' + gate + '/'
    with path.open('rb') as stream:
        if sha256(stream.read()).hexdigest() != DIGESTS[gate]:
            raise ValueError('unexpected archive digest')
        stream.seek(0)
        with tarfile.open(fileobj=stream) as archive:
            files = {}
            for item in archive:
                if item.isdir():
                    continue
                name = item.name.removeprefix(root)
                if not item.isfile() or not item.name.startswith(root) or name in files:
                    raise ValueError('unexpected archive member')
                files[name] = archive.extractfile(item).read()
    manifest = files.pop('SHA256SUMS').decode().splitlines()
    seen = set()
    for line in manifest:
        digest, name = line.split(None, 1)
        if digest.startswith(chr(92)):
            digest = digest[1:]
            name = name.replace(chr(92)*2, chr(92))
        name = name.removeprefix('./')
        if name in seen or sha256(files[name]).hexdigest() != digest:
            raise ValueError('invalid manifest')
        seen.add(name)
    if files.keys() - seen != ({'inventory-summary.log'} if gate == 'g01' else set()):
        raise ValueError('unaccounted file')
    return files, len(seen)


def classify(kind, line):
    name = line.split()[0]
    if kind == 'packages-all':
        if name in RETAIN:
            return 'retain: workstation capability, resolve from signed Arch'
        if name in OPTIONAL:
            return 'retain: provision on demand outside live base'
        if name.startswith(('garuda', 'chaotic-', 'dr460nized')):
            return 'remove: distribution customization'
        return 'replace: resolve dependencies afresh, omit unrequested applications'
    if kind == 'repositories':
        return ('retain: official source' if name in ('core', 'extra') else
                'remove: no approved base requirement')
    if kind == 'mounts':
        if line.split()[-1] in ('btrfs', 'vfat', 'ext4'):
            return 'retain: protect existing storage, never import host device paths'
        return 'replace: kernel or session recreates runtime mount'
    if kind == 'desktop-autostart':
        if name.startswith(('garuda-', 'linux-live-wallpaper', 'autorandr')):
            return 'remove: retired customization or redundant Wayland display hook'
        return 'replace: use packaged session defaults, review at G04'
    if name == 'systemd-timesyncd.service':
        return 'replace: Chrony owns lab time'
    if name == 'srv-archive.mount':
        return 'replace: provision on-demand NFS with mount identity checks'
    if name.startswith(('garuda-', 'preload.', 'ananicy-', 'gamemoded.')):
        return 'remove: no measured base requirement'
    if name.startswith(('NetworkManager', 'systemd-userdbd', 'snapper', 'pipewire',
                        'wireplumber', 'firewalld', 'plasmalogin', 'heimdall')):
        return 'retain: workstation infrastructure, audit activation'
    return 'replace: upstream activation defaults or explicitly provisioned workload'


def report(directory):
    result = {'archives': {}, 'inventory': {}}
    for gate in DIGESTS:
        files, count = verified(directory / f'nemesis-{gate}.tar.gz', gate)
        result['archives'][gate] = count
        if gate == 'g01':
            baseline = files
    for kind in ('packages-all', 'repositories', 'system-enabled', 'user-enabled',
                 'mounts', 'desktop-autostart'):
        lines = baseline[kind + '.txt'].decode().splitlines()
        rows = [classify(kind, line) for line in lines if line.strip() and not line.startswith('===')]
        result['inventory'][kind] = dict(Counter(rows))
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    print(json.dumps(report(parser.parse_args().directory), indent=2, sort_keys=True))
