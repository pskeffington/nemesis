"""Compare clean build worktrees and private normalized inventories."""
import argparse
import hashlib
import json
from pathlib import Path


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def summary(root, inventory):
    output = root / 'out'
    image, = output.glob('*.iso')
    files = root / '.build/arch-root/work/iso'
    parts = ['arch/pkglist.x86_64.txt', 'arch/boot/x86_64/vmlinuz-linux',
             'arch/boot/x86_64/initramfs-linux.img', 'arch/x86_64/airootfs.erofs',
             'boot/grub/grub.cfg', 'EFI/BOOT/BOOTx64.EFI']
    entries = sum(1 for _ in inventory.open())
    if not entries:
        raise ValueError('empty payload inventory')
    return dict(revision=(output / 'revision').read_text().strip(), iso=sha(image),
                components={name: sha(files / name) for name in parts},
                inventory=sha(inventory), entries=entries)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('first', 'first_inventory', 'second', 'second_inventory'):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    if args.first.samefile(args.second) or args.first_inventory.samefile(args.second_inventory):
        parser.error('supply two distinct worktrees and inventories')
    a = summary(args.first, args.first_inventory)
    b = summary(args.second, args.second_inventory)
    if not a['revision'] or a['revision'] != b['revision']:
        parser.error('source revisions must match')
    print(json.dumps(dict(builds=[a, b], identical_iso=a['iso'] == b['iso'],
                          equal_inventory=a['inventory'] == b['inventory']), indent=2))
    raise SystemExit(0 if a == b else 1)
