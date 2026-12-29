# Nemesis workstation roadmap

Only the existing older x86_64 Arch workstation is in scope. **[G00 inventory](docs/G00_WORKSTATION.md) accepted on 2026-12-28. G01 inventory review passed. G02 has local evidence. Hosted checks and G03–G09 acceptance remain pending.** Complete gates in order. Drafting later specifications is permitted. Earlier ISO builds and open edition issues confer no acceptance.

| Gate | Accountable role | Required evidence and pass condition |
| --- | --- | --- |
| G00 · Hardware | Platform engineer | Review a sanitized inventory of CPU, RAM, GPU and driver, boot mode, storage, filesystem, network and input devices. Resolve every boot or driver uncertainty before selecting the kernel. |
| G01 · Baseline | Systems engineer | Capture packages and sources, enabled system and user units, mounts, desktop autostart and working lab clients. Reconcile each item to retain, replace or remove with rationale. Verify the redacted backup inventory. |
| G02 · Single build | Build engineer | Produce one workstation manifest. Migrate legacy selectors, workflows, tests and edition records together. CI must enumerate exactly one release target, resolve all packages, reject duplicate and retired targets and verify generated files are current. |
| G03 · Resources | Performance reviewer | Record three comparable baseline and candidate measurements after five idle minutes with models unloaded. Report total minus MemAvailable, CPU, GPU memory and temperature. Target median idle RAM below 2 GiB. Require measured compliance or an explicitly approved revised budget. Freeze workload limits before G07. |
| G04 · Desktop | Desktop engineer | Three consecutive cold starts restore four workspaces with one instance per startup service, no prompts or unwanted windows. Verify local input, shared input, clipboard, visual alerts and offline login. |
| G05 · Lab services | Integration engineer | Verify gateway round trip, LabChat and DOT test delivery, Git fetch, Heimdall heartbeat, Chrony source and offset, and Archive checksum round trip. Disconnect and restore dependencies in a test setting. Require responsive login, visible degradation and no lost or misplaced writes. |
| G06 · Compute | Research engineer | Pin model digest, runtime, prompt, seed where supported and dataset. Compare three runs of inference, clean compilation and an R/Python/SQL report against G03 budgets. Require correct reference outputs, responsive desktop and no out-of-memory events. |
| G07 · Recovery | Independent reviewer | Restore configuration and a sample dataset in isolation, verify hashes and fallback boot, and test a failed update. Review package signatures, exposed services and image secrets. Resolve critical findings before imaging. |
| G08 · Image | Release engineer | Build twice from pinned inputs in clean environments. Record both SHA-256 digests and compare normalized payloads. Explain all differences. Require successful virtual UEFI desktop and recovery boots. Claim byte reproducibility only for matching hashes. |
| G09 · Workstation | Operator and independent reviewer | With explicit approval and verified rollback, boot the approved artifact on the reference machine. Verify storage, GPU, networking, suspend and recovery. Repeat G04–G06 on installed hardware. Record operator sign-off against the exact image digest. |

## Evidence and rollback

For each gate record owner, reviewer, UTC date, commit, environment, commands, expected and observed results, redacted evidence links, defects and rollback outcome. Use pending, blocked, failed or accepted. A failed check stops progression. Restore the last accepted state and rerun affected checks after correction. A changed manifest invalidates downstream evidence affected by the change.

G03–G07 may use an authorized reversible staging configuration before image assembly. G08 tests the resulting artifact. Only G09 establishes physical deployment. [Execution approval](codex/HANDOFF_CONTRACT.md) is separate from technical acceptance.


## Development directive mapping

Keep the existing gates and dependencies. Host G02 service passes feed G01.
The requested minimal architecture and one build belong to G02. Performance
remains G03. Deskflow and local input belong to G04. Ethernet, Pi-hole, Chrony,
Heimdall, LabChat, DOT, Git and Archive belong to G05. Engineering, AI, SDR,
ADS-B and tar1090 are optional G06 work. Review Pi key brokerage and USB fallback
under G07 before any deployment. Two clean Archiso builds and virtual desktop
and recovery tests remain G08. G09 requires separate physical approval.
A development console experiment does not advance the later acceptance gates.
