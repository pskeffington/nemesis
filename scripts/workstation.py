"""Render exactly one UEFI development target from the reviewed manifest."""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / 'packages/workstation.json'
GENERATED = ROOT / 'profiles/workstation/packages.x86_64'


def unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError('duplicate manifest key')
    return dict(pairs)


def validate(data):
    if set(data) != {'target', 'architecture', 'snapshot', 'image', 'optional'}:
        raise ValueError('unknown manifest fields')
    if (data['target'], data['architecture']) != ('workstation', 'x86_64'):
        raise ValueError('unsupported target')
    if data['snapshot'] != '2026/12/28':
        raise ValueError('review snapshot and builder together')
    names = set()
    for section in ('image', 'optional'):
        for packages in data[section].values():
            if not isinstance(packages, list) or not packages:
                raise ValueError('empty package group')
            for name in packages:
                if (not re.fullmatch(r'[a-z0-9][a-z0-9+._-]*', name) or
                        name.startswith(('garuda', 'chaotic-', 't2linux')) or name in names):
                    raise ValueError(f'invalid or duplicate package {name}')
                names.add(name)
    image = [item for layer in data['image'].values() for item in layer]
    if not {'base', 'linux', 'mkinitcpio-archiso', 'networkmanager', 'chrony'} <= set(image):
        raise ValueError('missing boot or network component')
    return ''.join(name + '\n' for name in image)


def stage(destination):
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(destination)
    shutil.copytree(ROOT / 'archiso', destination)
    shutil.copyfile(GENERATED, destination / 'packages.x86_64')
    units = destination / 'airootfs/etc/systemd/system'
    shutil.copyfile(ROOT / 'services/nemesis-ready.service', units / 'nemesis-ready.service')
    shutil.copyfile(ROOT / 'services/nemesis-desktop-check.service', units / 'nemesis-desktop-check.service')
    wants = units / 'multi-user.target.wants'
    wants.mkdir()
    for name in ('NetworkManager', 'chronyd', 'nemesis-ready', 'nemesis-desktop-check'):
        base = '/etc' if name.startswith('nemesis-') else '/usr/lib'
        (wants / f'{name}.service').symlink_to(f'{base}/systemd/system/{name}.service')
    generators = units.parent / 'system-generators'
    generators.mkdir()
    (generators / 'systemd-gpt-auto-generator').symlink_to('/dev/null')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--resolve', action='store_true')
    parser.add_argument("--dbpath", type=Path)
    parser.add_argument('--stage', type=Path)
    args = parser.parse_args()
    data = json.loads(MANIFEST.read_text(), object_pairs_hook=unique)
    rendered = validate(data)
    if args.write:
        GENERATED.write_text(rendered)
    if GENERATED.read_text() != rendered:
        raise SystemExit('stale package list')
    if args.resolve:
        cmd = ['pacman', '--config', str(ROOT / 'archiso/pacman.conf'), '--noconfirm']
        if args.dbpath:
            cmd.extend(["--dbpath", str(args.dbpath)])
        resolved = subprocess.check_output(cmd + ['-Sp', '--print-format', '%r/%n=%v %h',
                                                  *rendered.split()], text=True)
        if sorted(resolved.splitlines()) != (ROOT / 'packages/image.lock').read_text().splitlines():
            raise SystemExit('snapshot resolution differs from image.lock')
        print(resolved, end='')
        for group in data['optional'].values():
            subprocess.run(cmd + ['-Si', *group], stdout=subprocess.DEVNULL, check=True)
    if args.stage:
        stage(args.stage)
    print('workstation')


if __name__ == '__main__':
    main()
