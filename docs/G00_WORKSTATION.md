# G00 · Reference workstation

Operator reports received 2026-12-28. Capture date unknown. These values describe the existing installation. Independent review and Nemesis validation remain pending.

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

Preserve both disks and the existing encryption layout. Mount roles, EFI partition use and bootloader are unconfirmed. Do not assign the NVMe to scratch based on capacity alone.

## Acceptance pending

All [G00](../ROADMAP.md) hardware categories have operator evidence. Confirm the boot path and local input driver bindings before kernel selection. Independent completeness and redaction review remains open. Driver binding alone does not verify connectivity or inference acceleration.

Confirm the display mode on the candidate build at G04. Benchmark the actual inference backend at G06. RADV reporting alone cannot establish Qwen acceleration. Submit the completed inventory for redaction and independent review under [G00](../ROADMAP.md).
