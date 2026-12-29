"""Check both EFI paths on a local development ISO against its builder."""
import argparse
from pathlib import Path
import re
import subprocess
import tempfile


def generation(data):
    rows = [line.split(b',') for line in data.splitlines() if line.startswith(b'grub,')]
    row, = rows
    if len(row) != 6 or not row[1].isdigit() or int(row[1]) < 1:
        raise ValueError('invalid global GRUB SBAT row')
    return int(row[1])


def check_log(text):
    if 'grub-mkstandalone' not in text or '[mkarchiso]' not in text:
        raise ValueError('missing GRUB or archiso evidence')
    warnings = [line for line in text.splitlines() if 'Global SBAT level' in line]
    for warning in warnings:
        print(warning)
    if warnings:
        raise SystemExit(1)


def audit(image, root, log):
    pkg, = (root / 'var/cache/pacman/pkg').glob('grub-*.pkg.tar.zst')
    csv = subprocess.check_output(['bsdtar', '-xOf', pkg, 'usr/share/grub/sbat.csv'])
    if csv != (root / 'usr/share/grub/sbat.csv').read_bytes():
        raise ValueError('builder SBAT CSV differs from package')
    level = generation(csv)
    catalog = subprocess.check_output(['xorriso', '-indev', image, '-report_el_torito', 'plain'],
                                      stderr=subprocess.DEVNULL, text=True)
    lba, = re.findall(r'^El Torito boot img\s+:\s+\d+\s+UEFI\s+y\s+none\s+\S+\s+\S+\s+\d+\s+(\d+)$',
                      catalog, re.M)
    with tempfile.TemporaryDirectory(dir=image.parent) as tmp:
        for arch in ('x64', 'IA32'):
            path = f'EFI/BOOT/BOOT{arch}.EFI'
            pe = Path(tmp) / 'loader.efi'
            pe.write_bytes(subprocess.check_output(['bsdtar', '-xOf', image, path]))
            esp = subprocess.check_output(['mcopy', '-i', f'{image}@@{int(lba)*2048}', '::/'+path, '-'])
            if esp != pe.read_bytes():
                raise ValueError('El Torito loader differs from ISO tree')
            section = Path(tmp) / 'sbat'
            subprocess.run(['objcopy', '-O', 'binary', '-j', '.sbat', pe, section], check=True)
            if section.read_bytes().rstrip(b'\0') != csv:
                raise ValueError('embedded SBAT differs from package')
            print(path, 'ISO and El Torito match package generation', level)
    check_log(log.read_text(errors='replace'))
    print('No global SBAT warning in supplied log. Secure Boot remains untested.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('image', 'root', 'log'):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    audit(args.image.resolve(), args.root, args.log)
