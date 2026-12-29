import json
from pathlib import Path
import tempfile
import unittest
from scripts.baseline import classify, verified


class Baseline(unittest.TestCase):
    def test_coverage(self):
        data = json.loads((Path(__file__).resolve().parents[1] / 'verification/g01.json').read_text())
        self.assertEqual(data['archives'], {'g01': 31, 'g02': 24})
        self.assertEqual({k: sum(v.values()) for k, v in data['inventory'].items()},
                         {'packages-all': 1720, 'repositories': 5, 'system-enabled': 48,
                          'user-enabled': 15, 'mounts': 34, 'desktop-autostart': 21})

    def test_private_values_not_returned(self):
        for kind in ('packages-all', 'mounts', 'user-enabled', 'desktop-autostart'):
            self.assertNotIn('private', classify(kind, 'private value'))

    def test_changed_input_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'bad'
            path.write_bytes(b'invalid')
            with self.assertRaises(ValueError):
                verified(path, 'g01')
