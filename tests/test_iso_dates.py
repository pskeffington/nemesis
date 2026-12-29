"""Test the builder adapter without writing media or invoking xorriso."""
from pathlib import Path
import subprocess
import unittest


class IsoDates(unittest.TestCase):
    def run_adapter(self, args, epoch='1798416000'):
        adapter = Path(__file__).resolve().parents[1] / 'scripts/iso-dates.sh'
        source = adapter.read_text().replace('exec /usr/bin/xorriso', "printf '%s\\n'")
        return subprocess.run(['bash', '-s', '--', *args], input=source, text=True,
                              env={'SOURCE_DATE_EPOCH': epoch, 'PATH': '/usr/bin', 'TZ': 'UTC+5'},
                              capture_output=True)

    def test_utc_and_arguments(self):
        prefix = ['-no_rc', '-as', 'mkisofs']
        rest = ['-appid', 'NEMESIS workstation development', '/work/iso/']
        result = self.run_adapter(prefix + rest)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(),
                         prefix + ['--set_all_file_dates', '2026122800000000'] + rest)

    def test_refuse_wrong_mode_or_missing_epoch(self):
        for args, epoch in [(['-as', 'mkisofs', 'input'], '1'), (['-no_rc', '-as', 'mkisofs'], '')]:
            result = self.run_adapter(args, epoch)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(result.stdout)
