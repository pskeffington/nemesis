# Nemesis · Arch engineering workstation

Nemesis targets one machine, the existing older x86_64 Arch workstation. One package manifest, one configuration and one recovery-capable image serve engineering, research, local AI and lab operations.

**G00 accepted · G01 reviewed · G02 local development · deployment on hold.** The [Garuda workstation inventory](docs/G00_WORKSTATION.md) establishes the reference hardware. Candidate image compatibility and performance remain unverified.

- [Architecture](docs/ARCHITECTURE.md) defines the workstation and its dependencies.
- [Roadmap](ROADMAP.md) defines G00–G09 and the evidence required for acceptance.
- [Foundation plan](docs/FOUNDATION_PRIORITY_PLAN.md) defines the next repository work.
- [Execution handoff](codex/HANDOFF_CONTRACT.md) separates review from machine access.

## Development console

See [local build and verification](docs/DEVELOPMENT_ISO.md),
[the implementation map](ARCHITECTURE.md), [G01 decisions](docs/G01_BASELINE.md)
and [sanitized evidence](verification/STATUS.md). Run `bash scripts/validate.sh`
for offline checks. Only the workstation profile is active. The first image
is a disposable UEFI console without an installer or desktop.

## Previous builds

The [Intel](https://github.com/pskeffington/nemesis/actions/runs/44610122687) and [Air](https://github.com/pskeffington/nemesis/actions/runs/44612684836) build records concern earlier images. Mac, Air, Operator and separate rescue targets are retired from active planning. Previous selectors, workflows and fixtures are archived under history/editions outside active discovery. Their results cannot close workstation gates.

[Previous documentation and evidence index](https://github.com/pskeffington/nemesis/tree/b2d23e20e3dca3de3710ebbd1f8aaaa757a27a60)

## Repository sweep and change control

Documentation and maintenance passes follow the generalized [repository sweep decision-routing policy](https://github.com/pskeffington/agent_skills/blob/main/docs/REPO_SWEEP_DECISION_ROUTING.md). Hosted builds, ISO checksums, graphical boot, physical hardware, operator authorization, and release approval remain separate gates; no local deployment or firmware action is implied by a passing workflow.
