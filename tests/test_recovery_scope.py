from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Boundary(unittest.TestCase):
    def test_optional_services_stay_out_of_live_payload(self):
        packages = {line.split('=', 1)[0].split('/', 1)[1]
                    for line in (ROOT / 'packages/image.lock').read_text().splitlines()}
        self.assertFalse({'tar1090', 'dump1090_rs', 'readsb', 'soapyrtlsdr', 'ollama',
                          'gnuradio', 'openssh'} & packages)
        self.assertTrue({'networkmanager', 'chrony', 'kwin', 'kscreen', 'mesa'} <= packages)

    def test_no_host_unlock_files_in_overlay(self):
        root = ROOT / 'archiso/airootfs'
        for path in ('etc/crypttab', 'etc/fstab', 'etc/shadow', 'etc/machine-id',
                     'etc/cryptsetup-keys.d', 'etc/NetworkManager/system-connections'):
            self.assertFalse((root / path).exists(), path)
        for pattern in ('*.key', '*.p12', '*.pem'):
            self.assertEqual(list(root.rglob(pattern)), [])
