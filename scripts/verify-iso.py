"""Verify the optical boot catalog, embedded root hash and complete package closure."""
import hashlib
from pathlib import Path
import re
import subprocess
import sys


def verify(image):
    catalog = subprocess.check_output(
        ['xorriso', '-indev', image, '-report_el_torito', 'plain'],
        stderr=subprocess.DEVNULL, text=True)
    if not re.search(r'El Torito boot img\s+:\s+\d+\s+UEFI\s+y', catalog):
        raise ValueError('missing bootable UEFI catalog entry')
    entries = subprocess.check_output(['bsdtar', 'tf', image], text=True).splitlines()
    paths = {name.removeprefix('./'): name for name in entries}
    if sum(p.upper() == 'EFI/BOOT/BOOTX64.EFI' for p in paths) != 1:
        raise ValueError('missing or ambiguous UEFI loader')
    for required in ('arch/boot/x86_64/vmlinuz-linux',
                     'arch/boot/x86_64/initramfs-linux.img', 'boot/grub/grub.cfg'):
        if required not in paths:
            raise ValueError(required)

    def read(name):
        return subprocess.check_output(['bsdtar', '-xOf', image, paths[name]])

    lock = (Path(__file__).resolve().parents[1] / 'packages/image.lock').read_text()
    expected = sorted(line.split()[0].split('/', 1)[1].replace('=', ' ', 1)
                      for line in lock.splitlines())
    observed = sorted(read('arch/pkglist.x86_64.txt').decode().splitlines())
    if observed != expected:
        raise ValueError(f'package mismatch: {set(expected) ^ set(observed)}')
    prefix = 'arch/x86_64/airootfs.'
    with subprocess.Popen(['bsdtar', '-xOf', image, paths[prefix+'erofs']],
                          stdout=subprocess.PIPE) as proc:
        actual = hashlib.file_digest(proc.stdout, 'sha512').hexdigest()
        if proc.wait() or actual != read(prefix+'sha512').decode().split()[0]:
            raise ValueError('embedded EROFS digest mismatch')
    print('PASS UEFI, kernel, initramfs, EROFS SHA512 and', len(observed), 'packages')


if __name__ == '__main__':
    verify(Path(sys.argv[1]))
