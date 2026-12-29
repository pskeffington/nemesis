# G01 installation baseline • 2026-12-29

Systems engineer, source 6a48482779c1608a7cb500a69cb3ff1be9244626. Reproduce with
`python3 scripts/baseline.py "$HOME" | diff -u verification/g01.json -`.
Both archives are verified. Rules classify G01 rows individually and the table reconciles G02 observations. Only grouped decisions
leave the workstation. Verified 31 G01 and 24 G02 manifest entries. G01 inventory
summary is covered only by the outer digest. These are inventory backups, not data
restores. R1 observed a root snapshot with separate home, service storage and EFI
outside coverage. Require an isolated restoration at G07. Preserve USB unlock,
existing encryption, firmware and boot path. Do not assume optional storage identity.

G01 reports 303 explicit packages among 1720. Zero foreign or orphan entries
does not establish official origin. Re-resolve from core and extra. Exclude both
Garuda and third-party repositories, multilib pending need, and unreviewed
Homebrew tools (54 formulae and one cask). Never copy host enablement wholesale.
The desktop file has 19 active-suffix entries plus one disabled file and one hook.
The original 25-line count includes section headings.

| Capability | Decision and reason |
|---|---|
| Plasma, Fish and USB | Retain local Wayland recovery independently of network and key brokerage. Replace duplicate display hooks with compositor ownership. |
| Wired and DNS | Retain NetworkManager and wait-online. R2 replacement needed automatic activation, unlimited retries, required IPv4 and ignored automatic DNS for both families. Provision Pi-hole separately. Unattended recovery pending. |
| Clock | Replace observed timesyncd with Chrony. No simultaneous clock managers. |
| Archive | Replace retired native mount with hard NFS 4.1 automount. R1 observed clean cycle and digest round trip. AUTH_SYS alone does not provide privacy. |
| Deskflow | Retain Wayland clipboard support and one TLS client per login. Manual interaction worked. Silent startup pending. |
| Heimdall | Retain externally provisioned daemon and dashboard. TLS and traffic observed. Application heartbeat pending. |
| WeeChat, LabChat, DOT, Git | Retain clients on demand, provision trust separately. Chat name unresolved. Gateway routing and authenticated Git still require tests. |
| Compute and radio | Replace host-specific units with optional profiles. Local Qwen and Podman smoke tests succeeded. No model weights in image. Hardware virtualization unavailable. Use TCG for development. |

Host G02/R1/R2 are observations for repository G01. They grant no downstream
acceptance. Roll back source via git revert on the relevant local commit.
