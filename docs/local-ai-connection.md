# Local AI connection

## Current Omarchy desktop (checked 2026-12-27)

Omarchy is now the daily-driver desktop. The installed version is `4.6.3-1`; the desktop has two NVIDIA RTX 3060 GPUs with 12 GiB each and 64 GiB system RAM (RAM capacity from the operator's inventory). The NVIDIA driver sees both GPUs.

Ollama listens locally on `127.0.0.1:11434`. Hermes' existing `Homelab-Desktop-30B` provider points to that local endpoint and uses `qwen3-coder:30b`. After the operator unloaded the LM Studio model, a one-shot Hermes request through this default provider returned the expected response. A separate Ollama request using `homelab-qwen35:9b`, a 2K context and thinking disabled also passed. No Hermes configuration was changed.

The 30B model used about 22 GiB across both GPUs at a 262K context and was stopped after the check. LM Studio had been using about 19 GiB across the GPUs before the operator unloaded its model. Keep only one large model loaded at a time. A Codex CLI test using its Ollama open-source provider with the 9B model failed on a model-template message-order error; this does not affect the verified Hermes local path. Codex remains the Omarchy default agent and its ChatGPT login is present.

This confirms local text inference and the paid Codex login separately. It does not establish a shared local model across other desktops or laptops. The Omarchy desktop currently has no Kubernetes context and no local `k3s` binary; this is a management-access gap, not evidence of cluster health or failure.

## Omarchy desktop (observed 2026-12-19)

LM Studio answered at `http://127.0.0.1:1234/v1` and Ollama at
`http://127.0.0.1:11434/v1`. Hermes and Continue used the local Ollama
configuration. Port 1235 was closed on this desktop.

## Historical Windows reverse tunnel

This section describes the older Windows setup for connecting the Linux devops-workstation to LM Studio
running on the Windows machine, via a reverse SSH tunnel.

### Endpoints and components

- [Windows] LM Studio serves OpenAI-compatible APIs at
  `http://127.0.0.1:1235/v1`.
- [Windows] PowerShell hosts the reverse SSH tunnel.
- [Linux] devops-workstation is the SSH destination and the machine that
  reaches LM Studio.
- Hermes uses the Linux endpoint `http://127.0.0.1:1235/v1`.
- Continue's "Qwen Local" entry uses `http://127.0.0.1:1235/v1`.
  Its extension execution location has not yet been verified.

### [Windows] Reverse SSH tunnel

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

### [Linux] Connectivity check

On devops-workstation, while the tunnel is running:

```bash
curl --connect-timeout 5 --max-time 10 http://127.0.0.1:1235/v1/models
```

A successful response confirms the tunnel and the LM Studio endpoint are
reachable from the Linux side.

### Assistant configuration

- Hermes: uses the Linux endpoint `http://127.0.0.1:1235/v1`.
- Continue, "Qwen Local" entry:
  - provider: `lmstudio`
  - model: `qwen/qwen3.8-27b`
  - apiBase: `http://127.0.0.1:1235/v1`

### Verification status and limits

- Both assistants returned Ready during the basic generation checks on October 11, 2026.
- These checks establish connectivity and basic generation only.
- They do not establish answer accuracy.
