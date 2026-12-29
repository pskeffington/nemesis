# Nemesis contributor contract

MODE: `REPO_FOUNDATION`. Work only on the single older x86_64 Arch workstation profile. Read README.md, docs/ARCHITECTURE.md, ROADMAP.md, docs/FOUNDATION_PRIORITY_PLAN.md and codex/PASS_QUEUE.md. G00 inventory accepted. G01 installation baseline is next. Mac, Air, Operator, rescue editions and associated issues are historical. Preserve existing build inputs until the coordinated G02 migration.

Repository source and ordinary hosted source checks are in scope. No machine access, privileged builds, VM runs, media writes or deployment without separate authorization under codex/HANDOFF_CONTRACT.md. Prior F02-V01 permission does not transfer to workstation builds. Preserve independent review, existing PRs and third-party licensing.



- No unattended partition/firmware writes, firmware extraction, insecure package signatures, default SSH credentials, secret/serial/network-identifying log commits, or unauthorized Apple firmware redistribution.
- Default to official signed Arch packages. External/AUR/T2 sources require provenance, license and security decision before any integration.
- Preserve GPL-3.0 and check third-party licenses independently. Upstream distros are research references, not permission to copy code.
- Source test != ISO build != VM boot != physical workstation test != release acceptance.
- Keep human-facing, grep-searchable comments and meaningful separators. Preserve current user/PR changes and never force-push.
- Repository source has no pricing or commercial valuation data.


## Pass protocol

Inspect the branch, open work and current gate. Record one owner, paths, tests, evidence, rollback and unresolved defects. Add deterministic checks for changed behavior and inspect CI. Stop at a failed gate. Never force-push.
