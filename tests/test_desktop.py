import json
import subprocess
import unittest

from scripts.workstation import MANIFEST, ROOT


class Desktop(unittest.TestCase):
    def test_desktop_is_separate_from_compute(self):
        data = json.loads(MANIFEST.read_text())
        packages = set(data['image']['desktop'])
        self.assertTrue({'kwin', 'kscreen', 'plasma-desktop', 'plasma-workspace'} <= packages)
        self.assertFalse({'ollama', 'gnuradio', 'podman'} & packages)
        self.assertNotIn('kwin', data['image']['base'])

    def test_recovery_does_not_autostart(self):
        menu = (ROOT / 'archiso/grub/grub.cfg').read_text()
        self.assertEqual(menu.count('nemesis.offline=1'), 1)
        self.assertIn('systemd.mask=NetworkManager.service', menu)
        for unit in ("systemd-networkd.service", "systemd-networkd.socket", "systemd-timesyncd.service"):
            self.assertEqual(menu.count("systemd.mask=" + unit), 1)
        hook = ROOT / 'archiso/airootfs/etc/profile.d/nemesis.sh'
        self.assertIn('! grep -qw', hook.read_text())
        result = subprocess.run(['bash', '-c', '. "$1"; echo survived', 'bash', str(hook)],
                                stdin=subprocess.DEVNULL, capture_output=True, text=True, check=True)
        self.assertEqual(result.stdout.strip(), 'survived')

    def test_desktop_probe_requires_session(self):
        unit = (ROOT / 'services/nemesis-desktop-check.service').read_text()
        self.assertIn('User=nemesis', unit)
        self.assertIn('ConditionKernelCommandLine=!nemesis.offline=1', unit)
        probe = (ROOT / 'archiso/airootfs/usr/local/lib/nemesis/check-desktop').read_text()
        for requirement in ('org.kde.KWin', 'org.kde.plasmashell', 'kscreen-doctor'):
            self.assertIn(requirement, probe)
        self.assertNotIn('NEMESIS_PLASMA_WAYLAND_READY', (ROOT / 'services/nemesis-ready.service').read_text())
