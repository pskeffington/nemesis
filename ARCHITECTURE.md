# NEMESIS workstation

[Runtime architecture](docs/ARCHITECTURE.md) and [gate order](ROADMAP.md)
govern a single x86_64 workstation. The 0.2.0 UEFI medium supplies a disposable Plasma Wayland session
and an offline console. No installer, provisioned NAS connection, key
broker, SSH server or model weights are part of this bootstrap.

`packages/workstation.json` separates live image roles and optional deployment
groups. `profiles/workstation/packages.x86_64` is generated. The official package
closure in `packages/image.lock` must match the dated Arch snapshot. Zen remains
the installed performance reference. The development kernel is Arch linux.
Firmware and GPU support need separate review before physical testing.

`archiso/` supplies the GRUB menu and live filesystem, with GPT automount
discovery disabled. Getty opens a local unprivileged session on tty1.
`services/nemesis-ready.service` emits the serial readiness marker only after
checking UEFI, the live environment and the user. Offline inspection additionally
masks NetworkManager, Chrony, systemd-timesyncd, systemd-networkd and its activation sockets for that boot. No private provisioning data
enters the source export. The disposable builder uses subordinate UIDs and
a private device tree. The VM has optical media, no attached hard disks and no NIC.


The live account has a temporary private home. Only its first local TTY
launches Plasma. The offline GRUB flag keeps the console, with network and
clock services masked for the lifetime of that boot. The desktop checker
runs as the session user. It asks both KWin and Plasma Shell to respond on
the user bus and checks KScreen through a live Wayland socket. Neither a
desktop package nor graphical.target alone satisfies the smoke test.
