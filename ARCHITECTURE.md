# NEMESIS workstation

[Runtime architecture](docs/ARCHITECTURE.md) and [gate order](ROADMAP.md)
govern a single x86_64 workstation. The initial UEFI development medium supplies
a disposable local console. No installer, provisioned NAS connection, key
broker, SSH server, desktop or model weights are part of this bootstrap.

`packages/workstation.json` separates live image roles and optional deployment
groups. `profiles/workstation/packages.x86_64` is generated. The official package
closure in `packages/image.lock` must match the dated Arch snapshot. Zen remains
the installed performance reference. The development kernel is Arch linux.
Firmware and GPU support need separate review before physical testing.

`archiso/` supplies the GRUB menu and live filesystem, with GPT automount
discovery disabled. Getty opens a local unprivileged session on tty1.
`services/nemesis-ready.service` emits the serial readiness marker only after
checking UEFI, the live environment and the user. Offline inspection additionally
masks the two network services for that boot. No private provisioning data
enters the source export. The disposable builder uses subordinate UIDs and
a private device tree. The VM has optical media, no attached hard disks and no NIC.
