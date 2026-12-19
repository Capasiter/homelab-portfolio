# Local AI connection

Verified setup for connecting the Linux devops-workstation to LM Studio
running on the Windows machine, via a reverse SSH tunnel.

## Endpoints and components

- [Windows] LM Studio serves OpenAI-compatible APIs at
  `http://127.0.0.1:1235/v1`.
- [Windows] PowerShell hosts the reverse SSH tunnel.
- [Linux] devops-workstation is the SSH destination and the machine that
  reaches LM Studio.
- Hermes uses the Linux endpoint `http://127.0.0.1:1235/v1`.
- Continue's "Qwen Local" entry uses `http://127.0.0.1:1235/v1`.
  Its extension execution location has not yet been verified.

## [Windows] Reverse SSH tunnel

In Windows PowerShell, keep this tunnel running:

```powershell
ssh -N -o ExitOnForwardFailure=yes -R 127.0.0.1:1235:127.0.0.1:1235 wickedgamingserver@192.168.0.159
```

- `-N` opens no remote command; the session only forwards the port.
- `-R 127.0.0.1:1235:127.0.0.1:1235` binds port 1235 on the Linux host
  (devops-workstation) and forwards it back to LM Studio on the Windows
  machine.
- `ExitOnForwardFailure=yes` exits if SSH cannot establish the requested
  forwarding. It does not guarantee that LM Studio remains reachable afterward.
- Closing the tunnel window disconnects the Linux endpoint;
  devops-workstation can no longer reach LM Studio until the tunnel is
  re-established.

## [Linux] Connectivity check

On devops-workstation, while the tunnel is running:

```bash
curl --connect-timeout 5 --max-time 10 http://127.0.0.1:1235/v1/models
```

A successful response confirms the tunnel and the LM Studio endpoint are
reachable from the Linux side.

## Assistant configuration

- Hermes: uses the Linux endpoint `http://127.0.0.1:1235/v1`.
- Continue, "Qwen Local" entry:
  - provider: `lmstudio`
  - model: `qwen/qwen3.8-27b`
  - apiBase: `http://127.0.0.1:1235/v1`

## Verification status and limits

- Both assistants returned Ready during the basic generation checks on October 11, 2026.
- These checks establish connectivity and basic generation only.
- They do not establish answer accuracy.

## [VM405] K8sGPT → LM Studio (UNVERIFIED)

**Status: UNVERIFIED.** The exact tunnel command, host hops, VM405 bind address, and K8sGPT base URL have not been inspected in this session. The following is the intended architecture from Lee's December 2 handoff; it requires live verification before being treated as a working recipe.

Intended path:

```
Windows LM Studio (127.0.0.1:1235)
    ↑ SSH forwarding (exact command: UNVERIFIED)
VM405 K8sGPT v0.4.41 (provider: localai, model: qwen/qwen3.5-9b)
    ↓ Kubernetes API
VM404 k3s-restore-lab-01 (192.168.0.182)
```

- K8sGPT on VM405 uses provider `localai` with a base URL that points through the SSH-forwarded endpoint to LM Studio.
- **Base URL (recovered LIVE 2026-12-03 from VM405 bash history):** `http://127.0.0.1:1235/v1` — loopback on VM405, so an SSH forward must expose a local port on VM405 to Windows LM Studio port 1235. See `docs/ai/K8SGPT-EVALUATION.md`.
- The exact SSH forwarding command (which host initiates, which port is forwarded, which user, bind address) has **not** been verified.
- Do not assume that `127.0.0.1:1235` on VM405 is the same endpoint as `127.0.0.1:1235` on devops-workstation.

**To verify (requires authorized live access):**

1. On VM405: check for active SSH tunnels or forwarding rules (`ss -tlnp`, `ps aux | grep ssh`).
2. From VM405: `curl --connect-timeout 5 --max-time 10 http://127.0.0.1:1235/v1/models` to confirm reachability.
3. Record the verified tunnel command and configuration in this section, replacing the UNVERIFIED marker.
