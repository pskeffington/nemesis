"""Boot an immutable optical image in a diskless UEFI guest without a network."""
import argparse
from pathlib import Path
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
MARKER = b'NEMESIS_PLASMA_WAYLAND_READY'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('iso', type=Path)
    parser.add_argument('--firmware', type=Path, default=Path('/usr/share/edk2/x64/OVMF.4m.fd'))
    parser.add_argument('--timeout', type=int, default=900)
    args = parser.parse_args()
    if not args.iso.is_file() or not args.firmware.is_file():
        parser.error('expected regular ISO and firmware files')
    work = Path(tempfile.mkdtemp(prefix='uefi-', dir=ROOT / '.build'))
    log = work / 'serial.log'
    cmd = ['qemu-system-x86_64', '-machine', 'q35,accel=tcg', '-cpu', 'max',
           '-smp', '2', '-m', '4096', '-vga', 'virtio', '-bios', str(args.firmware.resolve()),
           '-cdrom', str(args.iso.resolve()), '-boot', 'd', '-nic', 'none',
           '-monitor', 'none', '-display', 'none', '-serial', 'stdio', '-no-reboot']
    print(log, flush=True)
    with log.open('xb') as serial:
        guest = subprocess.Popen(cmd, stdout=serial, stderr=serial, stdin=subprocess.DEVNULL)
        try:
            end = time.monotonic() + args.timeout
            while guest.poll() is None and time.monotonic() < end:
                if MARKER in log.read_bytes():
                    print('PASS UEFI Plasma Wayland')
                    return
                time.sleep(1)
            raise SystemExit('UEFI readiness marker missing')
        finally:
            if guest.poll() is None:
                guest.terminate()
                try:
                    guest.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    guest.kill()
                    guest.wait()


if __name__ == '__main__':
    main()
