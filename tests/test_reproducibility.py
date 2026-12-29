import json
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Compare(unittest.TestCase):
    def test_only_distinct_inputs_and_equal_revisions(self):
        with tempfile.TemporaryDirectory() as tmp:
            paths = []
            for side in ('a', 'b'):
                tree = Path(tmp) / side
                out = tree / 'out'
                out.mkdir(parents=True)
                (out / 'revision').write_text('a'*40)
                (out / 'fixture.iso').write_bytes(b'fixture')
                inventory = tree / 'fixture.jsonl'
                inventory.write_text('["fixture"]\n')
                for name in ('arch/pkglist.x86_64.txt', 'arch/boot/x86_64/vmlinuz-linux',
                             'arch/boot/x86_64/initramfs-linux.img', 'arch/x86_64/airootfs.erofs',
                             'boot/grub/grub.cfg', 'EFI/BOOT/BOOTx64.EFI'):
                    item = tree / '.build/arch-root/work/iso' / name
                    item.parent.mkdir(parents=True, exist_ok=True)
                    item.write_bytes(b'fixture')
                paths.extend([tree, inventory])
            def compare(*args):
                return subprocess.run(['python3', ROOT / 'scripts/compare-builds.py', *args],
                                      capture_output=True, text=True)
            self.assertEqual(compare(*paths).returncode, 0)
            self.assertEqual(compare(*paths[:2], *paths[:2]).returncode, 2)
            (out / 'fixture.iso').write_bytes(b'changed')
            changed = compare(*paths)
            self.assertEqual(changed.returncode, 1)
            self.assertFalse(json.loads(changed.stdout)['identical_iso'])
            (out / 'revision').write_text('b'*40)
            self.assertEqual(compare(*paths).returncode, 2)

    def test_fixed_filesystem_parameters(self):
        profile = (ROOT / 'archiso/profiledef.sh').read_text()
        self.assertIn('--exclude-path=var/cache/ldconfig/aux-cache', profile)
        self.assertNotIn('--exclude-path=var/cache\'', profile)
        self.assertIn('--all-time', profile)
        self.assertIn('--workers=2', profile)
