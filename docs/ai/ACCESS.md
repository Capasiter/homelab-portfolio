# AI Access Map — homelab-portfolio

> **Purpose:** one place that records *how* to reach each system, *what works*, *what is blocked*,
> and the password protocol. This is the main speed bottleneck for every AI tool, so it lives here.
>
> **Last updated:** 2026-12-05 (America/Chicago) — added Windows-desktop direct-access probe (§1.1) and pending Unraid access-route decision (P-6)
> **Status:** Part of the shared brain; read via `INDEX.md`.
>
> **All paths below are read-only by default.** Nothing in this file changes live state.
>
> **Working machine (2026-10-25, Lee's preference):** the **Linux box (`devops-workstation`)** is Lee's
> primary working surface — VS Code → Linux terminal → **Hermes** (preferred) and **Continue** (parameters
> still unfinished). Bionic reads the repo and the `Z:` handoff share directly, so *reading* never needs Lee;
> *executing* on the Linux box is Lee's keyboard (the agent hands him complete commands). See
> `DECISIONS.md` D-026-1 / D-026-2.

---

## 1. The machines

| Host | IP | Role | How we reach it |
|---|---|---|---|
| `devops-workstation` | `192.168.0.159` | Lee's Linux box (VS Code, our work surface) | we are already here |
| Windows desktop | local | LM Studio inference server (port 1235) | local process |
| VM405 `ai-inference-01` | `192.168.0.199` | K8sGPT execution host (v0.4.41, provider localai) | `ssh -o IdentitiesOnly=yes -i ~/.ssh/homelab_ansible_ed25519 aiadmin@192.168.0.199` (from devops-workstation) |
| VM404 `k3s-restore-lab-01` | `192.168.0.182` | Isolated K3s restore lab (single-node, v1.36.5+k3s1) | via VM405: `ssh -o IdentitiesOnly=yes -i ~/.ssh/vm404_transfer ansible@192.168.0.182` |
| Unraid | `192.168.0.102` | Backup tier (etcd snapshots, token, app data) | `ssh root@192.168.0.102` |
| Proxmox host | `192.168.0.202` | PVE management; also SSH bastion into K3s VMs | `ssh -i ~/.ssh/homelab_bastion_ed25519 k3s-jump@192.168.0.202` |
| k3s-server-01 | `10.20.0.101` | Production K3s control-plane + etcd | via bastion, `ansible@10.20.0.101` |
| k3s-server-02 | `10.20.0.102` | Production K3s control-plane + etcd | via bastion (rarely needed) |
| k3s-server-03 | `10.20.0.103` | Production K3s control-plane + etcd | via bastion (rarely needed) |
| API VIP | `10.20.0.110` | Production K3s API virtual IP | via bastion (port 22 only; 6443 blocked) |
| `.162` | `192.168.0.162` | Unraid NFS ACL allow-list entry | **Currently unreachable** — do not use |

### 1.1 Windows-desktop direct access (LIVE probe 2026-12-05, Agent 27)

Probed from the Windows desktop (TCP + SSH BatchMode, one attempt per host, no retries):

| Route | Result | Notes |
|---|---|---|
| Windows → devops-workstation `192.168.0.159:22` | ✅ key auth works | `wickedgamingserver`, exit 0 |
| Windows → Unraid SSH `192.168.0.102:22` | 🟡 reachable, password-only | BatchMode fails: `Permission denied (publickey,password,keyboard-interactive)` |
| Windows → Unraid NFS `192.168.0.102:2049` | 🟡 port open | mount still blocked by `.162`-only export ACL |
| Windows → Proxmox bastion `192.168.0.202:22` | 🔒 key auth denied | `k3s-jump` rejects the Windows key |
| Windows → VM405 `192.168.0.199:22` | 🔒 key auth denied | `aiadmin` rejects the Windows key |
| Windows → K3s nodes `10.20.0.x:22` | ❌ unreachable | timeout; behind the bastion network |

**Implication for Task 0:** backup artifacts physically live on Unraid (`/mnt/user/k3s-backups`, `/mnt/user/k3s-app-data`). Unraid SSH is the only live-infra route reachable from this machine without an auth-policy change, and it covers artifact freshness + integrity for both the etcd and app categories. K3s-node checks (timers, service results, live NFS mounts, storage-demo) still need the bastion route or Lee's console.

**Pending decision (P-6):** Route A = add the Windows `id_rsa.pub` to Unraid `root@192.168.0.102` authorized_keys (agent runs the §8 read-only checks non-interactively); Route B = Lee SSHes to Unraid himself, runs the read-only command block, agent records the output as LIVE evidence. See `DECISIONS.md` P-6.

## 2. VM405 access (K8sGPT host)

**DOC — Lee's December 2 handoff; not rerun in this session.**

From **devops-workstation** to VM405:

```bash
ssh -o IdentitiesOnly=yes \
  -i ~/.ssh/homelab_ansible_ed25519 \
  aiadmin@192.168.0.199
```

From **VM405** to VM404 (transfer account):

```bash
ssh -o IdentitiesOnly=yes \
  -i ~/.ssh/vm404_transfer \
  ansible@192.168.0.182
```

- The second route transfers files; K8sGPT does not use SSH for Kubernetes API calls.
- Each key path belongs to its stated source host and user. Do not copy private keys between machines.
- Preserve host-key checking. If authentication fails, report the failed hop without changing authentication policy.
- **Temporary access lifecycle:** pending. These keys and entries were created for the K8sGPT exercise. Cleanup requires a reviewed plan (see `K8SGPT-EVALUATION.md` §Evidence preservation).

## 3. K3s inspection (the path that works)

**Two-terminal SSH-through-bastion.** Open the tunnel **first** (terminal A), inspect **second** (terminal B).

Terminal A — open the bastion forward (keeps running; this is the "reverse ssh" Lee set up):

```bash
ssh -N -f -L 2222:10.20.0.101:22 \
  -i ~/.ssh/homelab_bastion_ed25519 -o IdentitiesOnly=yes \
  k3s-jump@192.168.0.202
```

Terminal B — inspect (read-only). Replace `<cmd>` with the specific kubectl/systemctl command:

```bash
ssh -p 2222 -i ~/.ssh/homelab_ansible_ed25519 -o IdentitiesOnly=yes ansible@127.0.0.1 \
  'sudo -n k3s kubectl <cmd>'
```

**Verified working (2026-10-24):** `get nodes`, `get ns`, `get pvc -A`, `get sc`,
`get cronjobs -A`, `get cm <name> -n monitoring -o yaml`, `systemctl list-timers`.

**Keys:**
- Bastion key: `~/.ssh/homelab_bastion_ed25519` (user `k3s-jump`). Has a passphrase → Lee types it.
- Node key: `~/.ssh/homelab_ansible_ed25519` (user `ansible`).
- `sudo -n` works for `k3s kubectl` (no password needed) — do not fall back to a passworded sudo.

**Bastion constraint (why the easy path is blocked):** `authorized_keys` has
`permitopen="10.20.0.101:22","10.20.0.102:22","10.20.0.103:22"` — **port 22 only**. That is why
`kubectl --kubeconfig` through `127.0.0.1:16443` gets *connection reset by peer* (it needs 6443).
**Do not "fix" this by widening `permitopen`** without Lee's explicit go — it's a live-config change.

## 3. Unraid (read-only)

```bash
ssh root@192.168.0.102          # Lee types the password at the prompt
# then, read-only, e.g.:
ls -ld /mnt/user/k3s-backups
find /mnt/user/k3s-backups -printf '%y %u %g %m %s %TY-%Tm-%Td %TH:%TM %p\n'
# verify (never reads the token itself):
(cd <dir> && sha256sum -c <snapshot>.sha256)
```

- **Never** open, print, copy, hash, or expose the real token. Check it for *presence* + *regular-file* + *0600* only.
- NFS mount from `.159` is **not usable**: Unraid exports `k3s-backups` only to `.162`, which is unreachable. Use SSH instead.

## 4. What is blocked / not usable (do not retry blindly)

| Path | Why it fails | Use instead |
|---|---|---|
| `kubectl --kubeconfig ~/.kube/k3s-homelab.yaml` | bastion `permitopen` allows 22 only, not 6443 → reset by peer | the SSH-through-bastion path in §2 |
| NFS mount from `.159` | export ACL is `.162`-only; `.162` unreachable | `ssh root@192.168.0.102` (§3) |
| `apt-get install kubectl` | package not in this Ubuntu repo | snap, or just use `k3s kubectl` on the node (§2) |

## 5. Password & credential protocol (hard rule)

- When a **sudo or SSH password/passphrase prompt** appears, the agent **stops and tells Lee exactly
  which prompt is waiting**. **Lee types it at the keyboard.**
- **Never** ask Lee to paste, dictate, save, print, or place a credential in chat, a command, a
  report, or a handoff.
- **Never** read, print, hash, copy, or expose the real K3s token or kubeconfig credentials.

## 6. Read-only default

Every command in this file is read-only. Any command that would *apply a manifest, restart/scale a
workload, modify alerts, change firewall/routes/kubeconfig, create a backup, or edit Unraid/NFS
config* is **out of scope** until Lee explicitly authorizes that specific action.

## 7. RBAC review — K8sGPT identity (read-only verification pending)

**Purpose:** record what is known about the `k8sgpt-reader` identity and what must be verified before
treating K8sGPT as *effectively* read-only. **Diagnostic intent does not enforce read-only access** —
the bindings are the source of truth, not the name.

| Item | Known | Evidence |
|---|---|---|
| Identity (user) | `k8sgpt-reader` | **LIVE** — kubeconfig on VM405 (2026-12-03) |
| Target API | `https://192.168.0.182:6443` (VM404) | **LIVE** — kubeconfig |
| Context | `vm404` | **LIVE** — kubeconfig |
| Role / ClusterRole bindings | **Unverified** | not inspected |
| Verb grants (get/list/watch) | **Unverified** | not inspected |
| Wildcard grants (`*`) | **Unverified** | not inspected |
| Namespace scope (cluster vs. namespace) | **Unverified** | not inspected |
| Write verbs (create/delete/patch/update) | **Unverified — must confirm absent** | not inspected |

**Read-only verification procedure (requires authorized live scope; inspection only, no mutations):**

1. List the bindings that reference the identity:
   `k3s kubectl get clusterrolebindings,rolebindings -A -o wide | grep k8sgpt-reader`
2. For each binding, read the referenced Role/ClusterRole and record the exact `apiGroups`, `resources`, and `verbs`.
3. Flag any `*` (wildcard) in apiGroups, resources, or verbs.
4. Confirm no write verbs (`create`, `delete`, `patch`, `update`, `bind`, `escalate`) are granted.
5. Record namespace scope: cluster-wide vs. a specific namespace.
6. Record the result in `K8SGPT-EVALUATION.md` criterion 6 and `EVIDENCE-LEDGER.md`.

**Hard rules:**
- **Never test permissions by mutating resources.** No test writes, no test deletes.
- A name that says "reader" is intent, not proof.
- If any write verb or wildcard grant is found, **stop and report it**; do not remove or change it without Lee's explicit approval.
- This is read-only inspection of RBAC objects; it changes nothing.
