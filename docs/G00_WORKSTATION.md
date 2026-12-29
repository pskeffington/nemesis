# G00 · Reference workstation

Operator reports received 2026-12-28. Capture date unknown. These values describe the existing installation. G00 inventory accepted. Nemesis runtime validation remains pending.

| Component | Reported value |
| --- | --- |
| Platform | Garuda Linux x86_64 desktop, Linux 7.3.9-zen1-1-zen |
| CPU | Intel Core i7-6700K, 8 logical CPUs reported, 4.20 GHz displayed |
| Graphics | Discrete AMD Radeon RX 9060 XT |
| Graphics interfaces | OpenGL 4.6 compatibility profile, Vulkan 1.4.363 RADV, Mesa 26.3.3-arch1.1 |
| Display | External 27-inch, 2560 × 1440 at 144 Hz |
| Session | KDE Plasma 6.8.4, KWin Wayland, Plasma Login |
| Terminal | Konsole 26.12.0, fish 4.10.0 |
| Appearance | Sweet-Dark, Dr460nized (Sweet) Qt colors, Sweet-Dark GTK, BeautyLine icons, Fira Sans 10 pt |
| G01 context | 1,720 pacman packages (stable), 54 brew, 1 brew-cask. Counts alone do not establish dependencies. |

## Additional operator evidence · 2026-12-28

Source commands include free -h, lsblk, lspci -nnk, DRM sysfs, the EFI directory check and /proc/bus/input/devices. Device UUIDs and mapper names omitted.

| Component | Observation |
| --- | --- |
| RAM | 31 GiB visible, 17 GiB used and 13 GiB available at capture |
| Swap | 65 GiB total, 3.3 GiB used at capture |
| GPU | Navi 44 (1002:7590), amdgpu bound, 17,095,983,104 bytes VRAM (15.921875 GiB) |
| Ethernet | Intel I219-V (8086:15b8), e1000e |
| Wi-Fi | Qualcomm Atheros QCA6174 (168c:003e), ath10k_pci |
| Boot | UEFI |
| Local input | Logitech G502 HERO mouse and keyboard interface, DasKeyboard, power and sleep buttons, WMI hotkeys |
| Audio events | AMD HDMI/DP and Intel PCH analog jack events |

The PCI description covers RX 9050 and 9060 XT. The earlier desktop report supplies the 9060 XT designation. Memory use is a single workload snapshot. G03 still requires controlled idle and workload measurements.

## Storage layout

| Device | Reported layout |
| --- | --- |
| 238.5 GiB disk | 300 MiB VFAT, 203.8 GiB LUKS containing Btrfs, 34.4 GiB LUKS containing swap |
| 372.6 GiB NVMe | One 372.6 GiB ext4 partition |
| zram | 31.3 GiB swap device |

Preserve both disks and the existing encryption layout. The NVMe mount role remains unknown. Do not assign it to scratch based on capacity alone.

## Boot and input evidence · 2026-12-28

- findmnt and lsblk agree on device 8:1. The 300 MiB VFAT partition /dev/sda1 is mounted at /boot/efi. Root and /home use Btrfs subvolumes /@ and /@home respectively. No separate /boot mount was reported.
- bootctl reports GRUB 2.16 and Secure Boot disabled. efibootmgr reports BootCurrent 0000 and BootOrder 0000,0003,0004.
- Both /EFI/Garuda/grubx64.efi and /EFI/boot/bootx64.efi exist on the mounted EFI partition. The operator supplied the missing entry with the disk descriptor redacted. `Boot0000* Garuda HD(REDACTED)/\EFI\GARUDA\GRUBX64.EFI` matches the Garuda file after normalizing case and separators. The firmware entry selects GRUB directly.
- The G502 HERO mouse and keyboard interfaces and both DasKeyboard events show hid-generic and usbhid bindings through USB and xhci_hcd in sysfs. The loaded module list alone does not establish device ownership.

## G00 accepted · 2026-12-28

The platform inventory passed independent coverage and redaction review. The follow-up efibootmgr entry resolves the last path question against BootCurrent 0000. [G01](../ROADMAP.md) can proceed. No machine changes or rollback were needed. Driver binding alone does not verify connectivity or inference acceleration.

Confirm the display mode on the candidate build at G04. Benchmark the actual inference backend at G06. RADV reporting alone cannot establish Qwen acceleration.
