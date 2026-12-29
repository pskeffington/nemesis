from pathlib import Path
from tempfile import TemporaryDirectory
import os
import unittest

from scripts.payload import records


class Payload(unittest.TestCase):
    def test_metadata_and_content(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            f = root / 'sample'
            f.write_text('original')
            initial = list(records(root))
            os.utime(f, (100, 100))
            self.assertEqual(initial, list(records(root)))
            f.chmod(0o700)
            self.assertNotEqual(initial, list(records(root)))
            changed = list(records(root))
            f.write_text('different')
            self.assertNotEqual(changed, list(records(root)))

    def test_symlink_not_followed_and_hardlinks_tracked(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'link').symlink_to('/nonexistent')
            (root / 'a').write_text('fixture')
            (root / 'b').hardlink_to(root / 'a')
            data = list(records(root))
            self.assertEqual([r[0] for r in data], ['a', 'b', 'link'])
            self.assertEqual(data[1][5], 'a')
            self.assertNotIn('fixture', str(data))
