# G00 · Reference workstation

Partial operator report received 2026-12-28. Capture date unknown. These values describe the existing installation. Independent review and Nemesis validation remain pending.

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

## Outstanding evidence

- RAM capacity and dedicated VRAM are unknown. Defer model sizing and concurrency limits.
- Boot mode, storage layout, filesystem types and capacities are unknown. Defer boot and recovery configuration.
- GPU kernel driver binding, network adapters and their drivers, local input devices and bindings are unknown. Record classes and drivers without identifiers.

Confirm the display mode on the candidate build at G04. Benchmark the actual inference backend at G06. RADV reporting alone cannot establish Qwen acceleration. Submit the completed inventory for redaction and independent review under [G00](../ROADMAP.md).
