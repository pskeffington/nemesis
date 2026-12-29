# Building the Plasma development image

Use a fresh, reviewed clean checkout under a regular Arch user with subordinate
UID/GID maps, unshare, Bubblewrap, pacman, trusted Arch keyring, bsdtar, Git,
Python 3.11+, xorriso, QEMU and OVMF. Obtain separate execution authorization
for each build and VM run per the handoff contract. Do not invoke with sudo.

```sh
bash scripts/validate.sh
bash scripts/development.sh
(cd out && sha256sum -c SHA256SUMS)
python3 scripts/verify-iso.py out/nemesis-0.2.0-x86_64.iso
python3 scripts/boot-test.py out/nemesis-0.2.0-x86_64.iso
python3 scripts/offline-test.py out/nemesis-0.2.0-x86_64.iso
```

Only the current commit's named inputs are exported. Use a clean checkout per
attempt. Never reuse interrupted work. The signed bootstrap downloads tools
into .build, extracts them into a namespace and initializes a disposable
keyring. Treat this directory as private. The builder selects pacstrap's
existing unshare device setup because it already runs in mapped namespaces.
The snapshot date, package hashes and epoch constrain inputs. They do not
prove byte reproducibility. Retain the local logs, output digest, revision
and exact tool versions. Never commit generated artifacts or credentials.

The QEMU checker terminates its own guest after the readiness marker or timeout.
The Plasma marker checks KWin, the shell and an enabled output. Inspect
the private console capture from the separate GRUB fallback test. Neither
probe verifies actual input, network integration, data restore, hardware
compatibility or installation. See [comparison procedure](REPRODUCIBILITY.md). For rollback, close the disposable test and use a fresh
checkout of the last reviewed revision. No host service or disk restoration
is part of this process. Keep prior artifacts for comparison.

## Later measurements

`python3 scripts/resources.py observations.json` consumes two arrays named
`baseline` and `candidate` of three observations each. Use unique anonymous
sample labels. See tests/test_resources.py for the input fields and units.
Keep actual observations private until reviewed. Record five uninterrupted idle
minutes, unloaded models, equal physical memory and matching measurement
conditions. The evaluator reports medians and the strict 2 GiB check. It cannot
establish that an operator took observations under those conditions. The
unit-test fixtures do not count toward G03.

Historical note: the 0.1.0 timezone repack helper belongs to commit faf61e3.
It is specific to the first console artifact. Do not run it on the Plasma image.
