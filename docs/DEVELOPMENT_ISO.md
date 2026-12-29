# Building the development console

Use a fresh, reviewed clean checkout under a regular Arch user with subordinate
UID/GID maps, unshare, Bubblewrap, pacman, trusted Arch keyring, bsdtar, Git,
Python 3.11+, xorriso, QEMU and OVMF. Obtain separate execution authorization
for each build and VM run per the handoff contract. Do not invoke with sudo.

```sh
bash scripts/validate.sh
bash scripts/development.sh
(cd out && sha256sum -c SHA256SUMS)
python3 scripts/verify-iso.py out/nemesis-0.1.0-x86_64.iso
python3 scripts/boot-test.py out/nemesis-0.1.0-x86_64.iso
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
It does not validate a graphical desktop, manual recovery, networking, physical
boot or installation. For rollback, close the disposable test and use a fresh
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

The first candidate required manual timezone entry. The development menu now
passes systemd.firstboot=no for the transient guest. To reproduce the observed
correction from that exact first candidate, preserve the original ISO under
`.build/initial/`, leave the destination absent, and run
`bash scripts/repack-console.sh`. The helper rejects other input digests and
checks the rendered GRUB delta. Normal clean builds already include this fix.
