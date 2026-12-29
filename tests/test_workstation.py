import json
import tempfile
import unittest
from pathlib import Path

from scripts.workstation import ROOT, GENERATED, MANIFEST, stage, validate, unique


class Workstation(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(MANIFEST.read_text(), object_pairs_hook=unique)

    def test_single_target_and_generated(self):
        self.assertEqual(list((ROOT / 'profiles').iterdir()), [GENERATED.parent])
        self.assertEqual(validate(self.data), GENERATED.read_text())
        self.assertNotIn('ollama', GENERATED.read_text())
        for name in ('mac-intel', 'operator', 'air', '../escape'):
            self.data['target'] = name
            with self.assertRaises(ValueError):
                validate(self.data)

    def test_invalid_layers(self):
        with self.assertRaises(ValueError):
            json.loads('{"a":1,"a":2}', object_pairs_hook=unique)
        for invalid in ('linux', '../other', 'garuda-tools', 'a b'):
            self.data['optional']['test'] = [invalid]
            with self.assertRaises(ValueError):
                validate(self.data)

    def test_staging(self):
        with tempfile.TemporaryDirectory() as d:
            dest = Path(d) / 'profile'
            stage(dest)
            with self.assertRaises(FileExistsError):
                stage(dest)
            units = dest / 'airootfs/etc/systemd/system'
            self.assertEqual({p.name for p in (units / 'multi-user.target.wants').iterdir()},
                             {'chronyd.service', 'NetworkManager.service', 'nemesis-ready.service', 'nemesis-desktop-check.service'})
            self.assertFalse((dest / 'airootfs/etc/shadow').exists())
            self.assertIn('systemd.gpt_auto=0', (dest / 'grub/grub.cfg').read_text())
            self.assertEqual((dest / "grub/grub.cfg").read_text().count("systemd.firstboot=no"), 2)
            config = (dest / 'pacman.conf').read_text()
            self.assertIn('SigLevel = Required DatabaseOptional', config)
            self.assertNotIn('Never', config)
            self.assertEqual(config.count('/' + self.data['snapshot'] + '/'), 2)
