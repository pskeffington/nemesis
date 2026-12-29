"""Exercise the GRUB fallback and collect a private local-console screenshot."""
import argparse
from pathlib import Path
import subprocess
import tempfile
import time


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('iso', type=Path)
    parser.add_argument('--firmware', type=Path, default=Path('/usr/share/edk2/x64/OVMF.4m.fd'))
    args = parser.parse_args()
    if not args.iso.is_file() or not args.firmware.is_file():
        parser.error('missing image or firmware')
    directory = Path(tempfile.mkdtemp(prefix='fallback-', dir=Path(__file__).resolve().parents[1] / '.build'))
    print(directory, flush=True)
    command = ['qemu-system-x86_64', '-machine', 'q35,accel=tcg', '-cpu', 'max',
               '-smp', '2', '-m', '4096', '-vga', 'virtio', '-bios', str(args.firmware.resolve()),
               '-cdrom', str(args.iso.resolve()), '-boot', 'd', '-nic', 'none',
               '-display', 'none', '-serial', 'file:serial.log', '-monitor', 'stdio', '-no-reboot']
    serial = directory / 'serial.log'
    with (directory / 'monitor.log').open('xb') as out:
        guest = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=out, stderr=out, cwd=directory)

        def send(command):
            guest.stdin.write((command + '\n').encode())
            guest.stdin.flush()

        def wait_for(text, seconds):
            end = time.monotonic() + seconds
            while time.monotonic() < end and guest.poll() is None:
                if serial.exists() and text in serial.read_bytes():
                    return
                time.sleep(0.1)
            raise SystemExit(f'missing {text!r}')

        try:
            wait_for(b'NEMESIS offline inspection', 90)
            send('sendkey down')
            time.sleep(0.4)
            send('sendkey ret')
            wait_for(b"*NEMESIS offline inspection", 40)
            wait_for(b'NEMESIS_UEFI_LIVE_READY', 750)
            wait_for(b'Multi-User System', 90)
            time.sleep(15)
            send('screendump console.png -f png')
            time.sleep(3)
            for line in serial.read_bytes().splitlines():
                if b'Started' in line and (b'Verify live Plasma' in line or
                                          b'Network Management' in line or b'Network Manager' in line or
                                          b'Network Time Synchronization' in line or b'NTP client/server' in line):
                    raise SystemExit('unexpected service started during fallback')
            if not (directory / 'console.png').is_file():
                raise SystemExit('missing screenshot')
            print('Offline entry booted. Inspect console.png and guest journal.')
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
