# K8sGPT evaluation — results and remaining criteria

**Last updated:** 2026-12-03 (America/Chicago, Agent 6)

## Completed: basic analysis

**DOC — Lee's December 2 handoff; config and report details recovered LIVE 2026-12-03 (Agent 5).**

| Item | Value | Evidence |
|---|---|---|
| Execution host | VM405 `ai-inference-01`, `192.168.0.199`, Ubuntu 24.04.5 | DOC |
| K8sGPT version | v0.4.41 (3644ecf) | **LIVE** — `k8sgpt version` on VM405 |
| Backend | `localai`, model `qwen/qwen3.5-9b`, baseurl `http://127.0.0.1:1235/v1` | **LIVE** — `k8sgpt auth add` in VM405 bash history |
| Target cluster | VM404 `k3s-restore-lab-01`, `192.168.0.182` (isolated restore lab) | DOC + **LIVE** kubeconfig |
| Kubeconfig | `/home/aiadmin/.kube/vm404-kubeconfig` — server `https://192.168.0.182:6443`, user `k8sgpt-reader`, context `vm404` | **LIVE** — read on VM405 |
| Basic scan command | `k8sgpt analyze --backend localai --kubeconfig "$HOME/.kube/vm404-kubeconfig" --kubecontext vm404 --output json \| tee "$output"` | **LIVE** — VM405 bash history |
| Explain command (interrupted) | `k8sgpt analyze --backend localai --explain --kubeconfig "$HOME/.kube/vm404-kubeconfig" --kubecontext vm404 --output json \| tee "$output"` | **LIVE** — VM405 bash history |
| Result | Basic analysis completed successfully | DOC |
| Resource findings | 40 | **LIVE** — report `results` array length |
| Total problem instances | 52 | **LIVE** — report `problems` field |
| Execution errors | None (`errors: null`) | **LIVE** — report field |
| Report path (VM405) | `/home/aiadmin/k8sgpt-vm404-basic-20261203-030118.json` | DOC + **LIVE** verified |
| Report size | 21,397 bytes | **LIVE** — `stat` on VM405 |
| SHA-256 | `452b7e619501f6b894c809daafb08d1951ecbbc2dd66f280e7775345f4ea09df` | **LIVE** — `sha256sum` on VM405 |
| Report created | 2026-12-03 03:01:18 UTC (2026-12-02 21:01 CST) | **LIVE** — `stat` on VM405 |
| Explain mode | Interrupted (Ctrl+C, exit 130); incomplete | DOC |
| Remaining warning | `v1 Endpoints is deprecated in Kubernetes v1.33+; use EndpointSlice` | DOC |

### What the basic scan proves

- K8sGPT v0.4.41 can connect to the VM404 Kubernetes API and complete a scan.
- The isolated restore environment produces expected findings (stale nodes, missing workloads, scheduling constraints).
- The local model connection (provider `localai`, baseurl `http://127.0.0.1:1235/v1`) was configured and the scan completed without execution errors.
- **All 40 resource findings are consistent with the expected isolated-restore state** (Agent 5 review, 2026-12-03). No unexpected findings.

### What the basic scan does NOT prove

- A completed model explanation. The explain run was interrupted; a successful scan and a completed LLM explanation are separate events.
- The exact numeric exit code of the basic scan or its duration. The command is recovered from bash history; the exit code was not captured.
- That the model inferred correctly. Explanation quality has not been evaluated.
- Any autonomous remediation capability. No write-capable or autonomous mode was enabled.
- Effective RBAC permissions for `k8sgpt-reader`. The identity is known; the role bindings and verb grants are unverified.

## Expected findings in the isolated restore environment

These are expected observations in a single-node restored cluster, not a repair queue:

| Finding | Why it is expected |
|---|---|
| Stale `k3s-server-01/02/03` nodes (`NodeStatusUnknown`) | The restore is single-node; the original 3-node cluster members are stale records from the snapshot |
| kube-vip: 1 of 4 replicas ready | Single-node restore; the other 3 replicas reference missing nodes |
| node-exporter: 1 of 4 replicas ready | Same reason |
| Monitoring/Grafana/Alertmanager unavailable | Restored as single-node; dependent services not rescheduled |
| web-demo scheduling blocked (taints/topology) | Taints and topology constraints from the original multi-node cluster |
| Missing `traefik` ingress class | Traefik was not part of the restore scope |
| Argo/ConfigMap empty or unused | Configuration from the original cluster; not actively managed in the restore |
| Services with no ready endpoints | Backing pods not scheduled on the single restore node |

**Do not remediate:** no stale-node deletion, taint removal, workload scaling, Traefik install, Argo sync, or production reconnection.

## Remaining evaluation criteria

| # | Criterion | Status |
|---|---|---|
| 1 | Basic scan completes against isolated cluster | ✅ Done (DOC + **LIVE** report verified) |
| 2 | Local model connection confirmed | ✅ Configured (baseurl `http://127.0.0.1:1235/v1`); scan completed without execution errors (DOC + **LIVE**) |
| 3 | Explain mode produces model-generated explanations | ⏳ Interrupted (exit 130); not established |
| 4 | Explanations checked against report evidence and Kubernetes observations | ⏳ Blocked on criterion 3 |
| 5 | No autonomous remediation enabled | ✅ Confirmed (DOC) |
| 6 | Effective RBAC verified as read-only | ⏳ Identity `k8sgpt-reader` known (**LIVE**); role bindings and verb grants unverified |
| 7 | Report preserved byte-for-byte in a durable location | ✅ **DONE** — 4 copies (incl. byte-identical repo copy `docs/ai/evidence/k8sgpt-analysis-reviewed-20261203.json` + provenance), SHA-256 verified (LIVE, 2026-12-03; repo copy 2026-12-06) |
| 8 | Report timestamp/timezone resolved | ✅ **DONE** — 2026-12-03 03:01:18 UTC = 2026-12-02 21:01 CST (LIVE, 2026-12-03) |
| 9 | EndpointSlice deprecation: investigate if it blocks useful diagnostics | ⏳ Not blocking; investigate later if needed |

## Evidence preservation (COMPLETE — 2026-12-03)

**LIVE** — completed by Agent 5, 2026-12-03.

1. ✅ Original report exists and parses as valid JSON (dict with `provider`, `status`, `errors`, `problems`, `results`).
2. ✅ Recorded: source `192.168.0.199`, path, 21,397 bytes, SHA-256 `452b7e61...`, created 2026-12-03 03:01:18 UTC.
3. ✅ Copied to devops-workstation and Windows local (2 additional private copies).
4. ✅ Source and destination hashes compared — identical.
5. ✅ Original kept separate from any public summary; the repository copy is byte-identical to the source (no transformation applied — naming is "reviewed" per Lee, 2026-12-06, D-027-4). Content scan: 0 secret-pattern hits (PEM/JWT/kubeconfig-secret/credential patterns).
6. ✅ No kubeconfigs, tokens, private keys, or unsanitized diagnostics committed.

**Copies:**
- VM405: `/home/aiadmin/k8sgpt-vm404-basic-20261203-030118.json` (original)
- devops-workstation: `/home/wickedgamingserver/k8sgpt-vm404-basic-20261203-030118.json`
- Windows: `C:\Users\Lee\OneDrive\Documents\ChatGPT\homelab\k8sgpt-vm404-basic-20261203-030118.json`
- Repository (working tree, uncommitted): `docs/ai/evidence/k8sgpt-analysis-reviewed-20261203.json` + `docs/ai/evidence/k8sgpt-analysis-reviewed-20261203-provenance.md` — byte-identical copy, SHA-256 re-verified 2026-12-06

## Optional: explain run (requires authorization)

If Lee authorizes:

- Inspect installed v0.4.41 help for exact supported syntax.
- Explicitly select `/home/aiadmin/.kube/vm404-kubeconfig`; verify target resolves to VM404.
- Verify effective read permissions and bindings (check write verbs and wildcard grants without performing writes).
- Verify LM Studio reachability from VM405 using the configured base URL.
- Use a bounded scope and agreed runtime budget.
- Capture stdout, stderr, elapsed time, and actual process exit status into a new artifact.
- Check explanations against report evidence.
- Never mark partial output as completion.

## Cleanup inventory (requires a reviewed plan and explicit approval)

**Status: NOT executed.** This is an inventory of the temporary access surface created for the K8sGPT exercise, prepared for Lee's review. Nothing below has been removed.

**Principle:** deleting a kubeconfig does **not** revoke its credentials; removing one RBAC binding may leave other grants. Every item below needs its own verification step after removal.

| # | Item | Location | Owner | Dependency / shared use | Evidence prerequisite before removal | Removal effect | Verification after removal |
|---|---|---|---|---|---|---|---|
| 1 | VM404 kubeconfig copy | VM405: `/home/aiadmin/.kube/vm404-kubeconfig` | `aiadmin` | K8sGPT scans; explain run | K8sGPT report preserved (✅ done) + explain decision made | K8sGPT can no longer target VM404 from VM405 | `test -f` fails on VM405 |
| 2 | `k8sgpt-reader` identity + Role/ClusterRole bindings | VM404 cluster | cluster admin | **Unverified scope** (see ACCESS.md §7) | RBAC review completed (⏳ pending) | Identity loses API access | `kubectl get clusterrolebindings,rolebindings -A \| grep k8sgpt-reader` empty |
| 3 | `vm404_transfer` key pair | VM405: `~/.ssh/vm404_transfer` + VM404 `ansible` authorized_keys entry | `aiadmin` / `ansible` | File transfer VM405→VM404 | No pending transfers | File transfer route closed | SSH from VM405 to VM404 fails with that key; `ansible` account still reachable by retained admin route |
| 4 | `homelab_ansible_ed25519` usage for VM405 | devops-workstation: `~/.ssh/homelab_ansible_ed25519` | `wickedgamingserver` | **Shared** — also used for K3s node access (§3); do not remove the key, only assess VM405 authorized_keys entry | Retained admin route to VM405 identified | workstation→VM405 route closed (if only that entry) | SSH from workstation to VM405 fails; K3s node access unaffected |
| 5 | Dedicated SSH tunnel(s) for LM Studio forwarding | VM405 (and/or workstation) | `aiadmin` / `wickedgamingserver` | Explain runs only | Tunnel recipe recovered (⏳ unverified) + explain decision made | Inference path closed | `ss -ltnp` on VM405 shows no 1235 forwarder |
| 6 | K8sGPT auth store entry (`localai` backend) | VM405: K8sGPT internal auth store | `aiadmin` | K8sGPT analyze/explain | Report preserved (✅) + explain decision made | K8sGPT loses backend config | `k8sgpt auth list` shows no localai entry |

**Retained administration route (must exist before any removal):** Lee's normal admin path to VM405 and VM404 (Proxmox console / existing workstation routes) must be confirmed working **before** any temporary entry is removed. Do not remove the last working path.

**Explicit non-actions:**
- Do not delete the historical Node records, the restore snapshot, or evidence files.
- Do not remove unrelated SSH keys or authorized_keys entries.
- Do not touch the preserved Git work (`backup/pre-sync-20261202`, `stash@{0}`).
- Do not perform cleanup automatically; each row needs Lee's explicit approval.

## Architecture note

The intended arrangement (baseurl recovered LIVE 2026-12-03):

```mermaid
flowchart TB
    subgraph WIN["Windows desktop"]
        LM["LM Studio — port 1235<br/>OpenAI-compatible API"]
    end

    subgraph V5["VM405 — ai-inference-01 — 192.168.0.199"]
        K8["K8sGPT v0.4.41<br/>backend: localai<br/>model: qwen/qwen3.5-9b<br/>baseurl: http://127.0.0.1:1235/v1"]
        TN["SSH tunnel — UNVERIFIED<br/>forwards VM405:1235 → Windows:1235"]
    end

    subgraph V4["VM404 — k3s-restore-lab-01 — 192.168.0.182"]
        API["Kubernetes API<br/>https://192.168.0.182:6443<br/>user: k8sgpt-reader"]
    end

    subgraph PROD["Production — EXCLUDED"]
        PN["k3s-server-01/02/03<br/>10.20.0.101/.102/.103<br/>VIP 10.20.0.110"]
    end

    K8 -->|"Kubernetes API calls<br/>(kubeconfig: vm404-kubeconfig)"| API
    K8 -->|"Inference requests<br/>(http://127.0.0.1:1235/v1)"| TN
    TN -->|"SSH forwarding<br/>(exact command: UNVERIFIED)"| LM
    K8 -.->|"NOT connected"| PN
```

**Caption:** K8sGPT on VM405 collects Kubernetes observations from the isolated VM404 restore lab and requests model explanations from Windows LM Studio through an SSH-forwarded loopback endpoint. Production nodes are excluded. The SSH tunnel command, host hops, and bind address remain unverified. The execution host (VM405) and the inference host (Windows) are separate machines; loopback addresses are relative to each machine.

**Recovered (LIVE 2026-12-03):** K8sGPT base URL is `http://127.0.0.1:1235/v1` — loopback on VM405, meaning the SSH tunnel must forward a local port on VM405 to Windows LM Studio port 1235. The exact tunnel command, host hops, and bind address remain unverified. The older connection document (`docs/local-ai-connection.md`) describes Windows → devops-workstation reverse forwarding, not a verified VM405 forwarding recipe.

## Scope and limits

- This is a supervised diagnostic exercise on an isolated cluster.
- It is not a production deployment, not autonomous incident response, and not a license to change the live cluster.
- The EndpointSlice deprecation warning is a compatibility note, not an analysis failure. Do not upgrade K8sGPT or change Kubernetes resources to suppress it.