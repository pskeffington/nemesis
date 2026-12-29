"""Render private provisioning inputs offline. Never activate a connection."""
import argparse
import ipaddress
from pathlib import Path


def render(dns, clock, archive):
    dns, clock, archive = map(ipaddress.IPv4Address, (dns, clock, archive))
    if any(not a.is_private or a.is_loopback or a.is_link_local or a.is_unspecified
           for a in (dns, clock, archive)):
        raise ValueError('expected private lab endpoints')
    return {
        'wired.nmconnection': f'''[connection]
id=nemesis-wired
type=ethernet
autoconnect=true
autoconnect-retries=0

[ethernet]

[ipv4]
method=auto
may-fail=false
ignore-auto-dns=true
dns={dns};

[ipv6]
method=auto
may-fail=true
ignore-auto-dns=true
''',
        'chrony.conf': f'''server {clock} iburst
driftfile /var/lib/chrony/drift
makestep 1.0 3
rtcsync
''',
        'archive.fstab': f'{archive}:/Research /srv/archive nfs vers=4.1,rw,hard,_netdev,nofail,'
                         'x-systemd.automount,x-systemd.mount-timeout=15s 0 0\n',
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ('dns', 'clock', 'archive'):
        parser.add_argument('--' + field, required=True)
    files = render(**vars(parser.parse_args()))
    dest = Path(__file__).resolve().parents[1] / '.private'
    dest.mkdir(mode=0o700)
    for name, text in files.items():
        with (dest / name).open('x') as out:
            out.write(text)
        (dest / name).chmod(0o600)
