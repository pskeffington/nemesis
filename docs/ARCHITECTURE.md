# Nemesis workstation architecture

## Deployment boundary

The sole target is the older x86_64 Arch workstation. The installed system supplies the baseline. The planned ArchISO image provisions or recovers that same profile. Recovery must allow inspection without writing to internal disks. There is no second edition, hardware matrix or headless release.

## Build contract

G00 records hardware capabilities. G01 records the working configuration. G02 reconciles both into one reviewed workstation manifest and a versioned configuration tree. Group packages by function within the manifest. Generate the image package list and installed-state checks from that source. Record the exact resolved versions, repository snapshot, build tools, configuration hashes and any recovery-only utilities. Reject conflicting providers, duplicate entries and unreviewed external packages.

Prefer signed Arch packages. Review provenance, licensing and update ownership for exceptions. Keep credentials, model weights, host addresses and user data outside the image. Supply machine-specific settings during authorized provisioning. Preserve the current filesystem and a bootable fallback. Use the [reported Garuda baseline](G00_WORKSTATION.md) to compare kernel and desktop changes. Retain Zen as the reference for any LTS comparison. Test Plasma Wayland with the reported Radeon display mode, input sharing and suspend before selecting defaults.

## Runtime ownership

| Owner | Responsibilities | Failure behavior |
| --- | --- | --- |
| System services | NetworkManager, Chrony, Heimdall daemon, hardware monitoring and Archive automount | Boot without lab connectivity. Display stale telemetry and unsynchronized time explicitly. |
| Graphical session | Plasma, fish in Konsole (reference session), shared keyboard and clipboard, WeeChat and workspace restore | Start once per login without prompts. Retain local input and visible failure notices. |
| Compute service | Qwen runtime for the Pi gateway, GPU access and bounded job concurrency | Report unavailable acceleration. Keep the desktop responsive and reject work beyond capacity. |
| On demand | Rust, Python, C/C++, Node.js, Codex, Git, Podman, Kubernetes client, R, SQL, JupyterLab, Quarto and LaTeX | Launch heavy applications only when requested. Preserve local work during outages. |

## Lab interfaces

The Pi hosts the agent gateway and LabChat. Preserve DOT integration through the existing communications path. The Mac mini hosts Git. The MacBook shares input with the workstation. Chrony consumes the lab time service. Use configured endpoints and authenticated connections. Keep inbound SSH disabled by default and restrict inference to approved clients.

Archive is primary persistent research storage. Use bounded local scratch for preprocessing. Check the mount identity before writing. On disconnect, retain unfinished files locally, report pending transfers and verify checksums before cleanup. Never silently write into an unmounted directory.

## Desktop and resource policy

Use the existing dark violet and cyan branding with adjustable terminal transparency and persistent visual alerts. Restore four workspaces in order.

1. **Command** for Heimdall, telemetry and communications.
2. **Engineering** for source, terminals and builds.
3. **Compute** for inference and job monitoring.
4. **Research** for statistics, literature and reports.

Measure idle memory separately from loaded models. Set compilation limits, GPU budgets and scratch quotas from G03 measurements. Keep dashboards interactive on demand while background services start silently.

[Acceptance and release sequence](../ROADMAP.md)
