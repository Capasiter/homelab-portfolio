# Omarchy workstation integration

**Initial assessment** 2026-12-18. See the [December 20 restore results](#encrypted-backup-check) for the follow-up.

## December 27 Omarchy check

- The Omarchy desktop has two NVIDIA RTX 3060 GPUs (12 GiB each); the driver sees both. The operator reports 64 GiB installed RAM.
- Ollama and LM Studio were both installed. LM Studio had loaded a model using about 19 GiB of GPU memory. After Lee unloaded that model, Hermes' existing Ollama provider (`Homelab-Desktop-30B`, `qwen3-coder:30b`) passed a one-shot local inference check. The model used about 22 GiB across both GPUs at a 262K context and was stopped after the check.
- A separate `homelab-qwen35:9b` Ollama check passed with a 2K context and thinking disabled. Codex CLI is the Omarchy default agent and reports an active ChatGPT login. A Codex open-source-provider test against the Ollama 9B model failed on a model-template message-order error; the Hermes Ollama path passed.
- Omarchy is now the daily-driver OS. The current shell has no `k3s` binary and `kubectl` has no current context. This does not indicate whether the K3s cluster is healthy. Do not copy cluster credentials into this checkout or ChatGPT.

See the [current local AI connection check](../local-ai-connection.md#current-omarchy-desktop-checked-2026-12-27).

## Roles and boundaries

| Component | Role | Evidence level |
|---|---|---|
| Omarchy desktop | Primary Linux engineering workstation and local AI host; dual RTX 3060 (12 GiB each), 64 GiB installed RAM | Hardware and inference checked on 2026-12-27; independent RAM inventory remains operator-reported |
| Proxmox desktop | Physical host for the three K3s server VMs | Project docs; connection from the new Omarchy install remains unverified |
| Unraid desktop | Shared NFS storage and approved backup destination for other systems | Project docs; never back up Unraid or data stored on it under D-026-8 |
| Two laptops | Deferred from the current setup work | Operator scope; exact roles and connection status not yet mapped |
| VM405 | Separate local inference environment | Prior bounded inference evidence; current availability unverified |
| GitHub | Authoritative published project, CI and human-reviewed change history | Repository evidence |

The [operating model](../operating-model.md) separates private operational tools and personal job-search records from this public portfolio. AI tools do not have authority to deploy infrastructure or merge their own changes.

## Local engineering observations

The operator supplied these local reports. Their original logs were not available for independent review during this documentation update.

| Date | Reported result | Limit |
|---|---|---|
| Dec 16 | 52 offline checks (10 PVC, 18 evidence collection, 24 backup validator), six applied-learning checks and OpenTofu formatting passed | Historical report; not a fresh run against this PR |
| Dec 17 | Automated review stopped after a local inference HTTP 500 response; no fallback was observed | Retry and failure-handling improvements remain unverified |
| Dec 18 | A subsequent team review completed its lead, three topic reviews and ranked decisions | Completion does not establish accuracy |
| Dec 18 | Four archive sets reportedly extracted with 715 files byte-matched per archive; Git integrity checks reportedly passed for both restored repositories | Original logs not independently reviewed; full workstation recovery on another target not demonstrated |

The local AI also reported a separate clean Git worktree based on current upstream. A clean worktree alone does not prove that older uncommitted changes were integrated. Review each intended change against upstream, retain the original checkout, and inspect the proposed diff before publication.

## Recovery acceptance criteria

- Preserve dated archive manifests, integrity results and command exit codes, without publishing sensitive paths or secrets.
- Exercise missing, corrupt and stale artifacts separately; assert expected failures rather than accepting unconditional success.
- Restore to an isolated target; verify essential files, permissions, Git integrity and repeatable tool availability.
- Record elapsed recovery time and unresolved dependencies. Do not claim a full workstation restore before those checks pass.

See the [recovery architecture](../../diagrams/recovery-architecture.svg), [engineering workflow](../../diagrams/engineering-workflow.svg), and the separately verified [application backup and restore evidence](../../kubernetes/storage-demo/README.md).

## Encrypted backup check

On December 20, 2026, the first scheduled export copied encrypted engineering and homelab archives to Unraid. A separate verification job read the bundle back and extracted it into temporary storage. The original working directories stayed in place.

| Local time (CST) | Observed result |
| --- | --- |
| 00:00 and 00:20 | Homelab and engineering snapshots completed. |
| 00:40 | The export service wrote the encrypted bundle and verified its contents on readback. |
| 01:00 | The isolated restore verified 1,090 engineering files, 965 homelab files, 24 queue records, both Git repositories and 32 unpublished paths. |
| 08:07 | After new tooling was added, a second export and restore verified 1,110 engineering files and 965 homelab files. The decrypted bundle matched a rebuild from the latest two snapshots byte for byte. |

The first scheduled test ran once. I then enabled a recurring 01:00 check and ran that service manually. A separate negative test showed why the timestamp matters. The same valid archive passed for its own backup day and failed when evaluated against the next day’s requirements.

These are summarized workstation service and restore logs. The private archives, keys and controller stay outside this repository. This exercise used the original desktop to decrypt the copy. Independent key retrieval and full reconstruction on a different machine remain open.

## December 24 follow-up

The `ntfs-recovery-copy.service` journal records three digest-verified encrypted Engineering/Homelab exports on the local NTFS recovery volume (19,167,733 bytes total). The `daily-recovery.service` journal records a successful isolated restore of the latest workspace bundle: 1,159 Engineering files and 1,163 Homelab files verified, with both repository checks passing. These exports support workstation and repository recovery only; they do not establish recovery of K3s etcd snapshots or Unraid-backed application data.

The NTFS volume was observed mounted read-only after the copy. No remount or write was performed during the December 24 follow-up. A read-only inventory of Unraid found current etcd and application artifacts; snapshot and application artifact sidecars and application tar readability passed. A root-client check from `k3s-server-01` opened the protected token backup without reading bytes. Later that day, an explicitly approved restore in the isolated restore target used a temporary staged token copy; see the [restore evidence](../etcd-restore-g2-evidence-2026-11-26.md#repeat-drill--2026-12-24). Neither result proves recovery after Unraid loss.
