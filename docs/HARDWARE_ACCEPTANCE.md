# Physical compatibility remains blocked

Candidate 063e02b is a guest experiment. Neither a clean VM nor a healthy
Garuda driver proves the candidate works on the workstation. No installation,
disk write, key change, physical boot or firmware change is authorized.

## Before any physical session

1. Complete the G03–G08 acceptance sequence and obtain approval for one named
   image digest, medium, operator and recovery window. Preserve the current boot
   selection and verified fallback. Keep local USB input available before login.
2. Resolve the reported GRUB global SBAT mismatch and review the exact EFI
   loader, firmware policy, licensing and GPU firmware inventory. The candidate
   does not include linux-firmware-amdgpu. Mesa alone cannot close this gate.
   Do not copy binaries from the host or turn off firmware protections.
3. Demonstrate offline recovery on a disposable guest. Verify that the
   inspection session does not mount or unlock internal storage automatically.
   Fail closed on a mismatched device, unexpected write or missing rollback.
4. Review the separately provisioned NetworkManager profile and DNS policy.
   The generic development medium does not contain the private Pi-hole address.
   Isolate unprovisioned testing from production networks.

## Acceptance during a separately approved session

- **GPU**. Confirm amdgpu binding and expected firmware loading with no reset
  loops. Compare enabled connector, resolution and refresh against G00. Record
  hardware rendering and test compositor responsiveness and suspend/resume.
- **Network**. Confirm intended driver, stable carrier and automatic DHCP before
  login, the expected route, exclusive approved DNS over UDP and TCP and no
  automatic IPv6 override. Exercise offline login and reconnection on a test LAN.
- **Boot and input**. Verify UEFI, unmodified fallback and USB input without
  dependence on shared peripherals. Check local input before and after Plasma.
- **Evidence**. Store only anonymized driver, version, status, elapsed time
  and image digest. Never commit raw firmware logs, device IDs, endpoints,
  private data or secrets. Stop on any mismatch and use the previously tested
  fallback with the operator. No installation follows from these checks.
