import runpy
from pathlib import Path
import unittest

from scripts.audit_sbat import generation


class BootAudit(unittest.TestCase):
    def test_global_generation(self):
        row = b'grub,4,FSF,grub,2.16,url\n'
        vendor = b'grub.arch,1,Arch,grub,2.16,url\n'
        self.assertEqual(generation(vendor + row), 4)
        for data in (vendor, row * 2, row.replace(b',4,', b',0,'), b'grub,4'):
            with self.assertRaises(ValueError):
                generation(data)

    def test_guest_probe(self):
        script = Path(__file__).resolve().parents[1] / 'scripts/offline-test.py'
        keys = list(runpy.run_path(str(script))['diagnostic_keys']())
        self.assertEqual(keys.count('ret'), 5)
        self.assertIn('shift-2', keys)
        for key in keys:
            self.assertRegex(key, r'^(?:[a-z0-9]|shift-[a-z2]|dot|minus|slash|spc|ret)$')

    def test_mismatch_blocks_even_with_identical_loaders(self):
        from scripts.audit_sbat import check_log
        from contextlib import redirect_stdout
        import io
        with self.assertRaises(ValueError):
            check_log('')
        with self.assertRaises(SystemExit) as failure, redirect_stdout(io.StringIO()):
            check_log('[mkarchiso]\ngrub-mkstandalone: warning: Global SBAT level 4 differs')
        self.assertEqual(failure.exception.code, 1)
