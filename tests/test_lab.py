import unittest
from scripts.lab import render


class Lab(unittest.TestCase):
    def test_private_output(self):
        config = render('10.1.2.3', '10.1.2.4', '10.1.2.5')
        wired = config['wired.nmconnection']
        self.assertEqual(wired.count('ignore-auto-dns=true'), 2)
        self.assertIn('autoconnect-retries=0', wired)
        self.assertIn('may-fail=false', wired)
        self.assertIn('hard,_netdev,nofail,x-systemd.automount', config['archive.fstab'])
        self.assertNotIn('pool', config['chrony.conf'])

    def test_reject_untrusted_input(self):
        for invalid in ('8.8.8.8', 'localhost', '127.0.0.1', '10.0.0.1\n[bad]'):
            with self.assertRaises(ValueError):
                render(invalid, '10.0.0.2', '10.0.0.3')
