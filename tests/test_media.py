"""Negative and positive checks on synthetic optical media metadata."""
import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('verify', ROOT / 'scripts/verify-iso.py')
media = importlib.util.module_from_spec(spec)
spec.loader.exec_module(media)


class Optical(unittest.TestCase):
    def test_missing_catalog(self):
        with patch.object(media.subprocess, 'check_output', return_value='El Torito boot img : 1 BIOS y'):
            with self.assertRaisesRegex(ValueError, 'UEFI'):
                media.verify('fixture')

    def test_case_insensitive_loader(self):
        with patch.object(media.subprocess, 'check_output', side_effect=[
                'El Torito boot img : 1 UEFI y', 'EFI/BOOT/BOOTx64.EFI']):
            with self.assertRaisesRegex(ValueError, 'vmlinuz'):
                media.verify('fixture')

    def test_ambiguous_loader(self):
        with patch.object(media.subprocess, 'check_output', side_effect=[
                'El Torito boot img : 1 UEFI y', 'EFI/BOOT/BOOTx64.EFI\nEFI/BOOT/BOOTX64.EFI']):
            with self.assertRaisesRegex(ValueError, 'ambiguous'):
                media.verify('fixture')
