# Session state

**Last updated:** 2026-12-10 (America/Chicago)

## Current state

- `CI` G1 alert delivery is complete.
- `DOC` G2 isolated etcd restore passed in VM 404 on 2026-11-26. VM 404 currently has K3s stopped and its NIC connected; leave K3s stopped.
- `CI` G3 full-volume application backup is implemented. PR #90 records a successful restore into a fresh PVC with pod-level checksum, UID, GID, and mode verification.
- `CI` PR #91 adds a repeatable read-only application restore verifier with eight fixture outcomes. GitHub Actions passed and the PR merged.
- `DOC` The initial read-only K8sGPT run produced unsafe ConfigMap advice without a captured exit code. A repeat scan exited 0 with no problems detected. Phase 6.5 still needs one controlled diagnostic finding with complete evidence.
- `DOC` Hermes reviewed the PR #91 staged diff with `qwen3.5-9b`. Human adjudication confirmed 0 of 4 claimed bugs; one claim prompted an additional regression fixture.
- `DOC` Live application data and current backup copies still share one physical Unraid system.

## Next tasks

1. After 2026-12-11 03:49:54 CST, verify the first scheduled VM401 application backup and its artifacts.
2. Begin the cost-controlled AWS S3 offsite-backup design when Lee is rested. Do not create cloud resources before reviewing an OpenTofu plan and cost controls.
3. Keep cross-node application rescheduling as a later controlled validation.

## Source documents

- `docs/ai/MORNING-QUEUE.md` — current queue
- `kubernetes/storage-demo/README.md` — application backup and restore evidence
- `docs/application-restore-verifier.md` — repeatable restore verification
- `docs/ai/local-ai-code-review-evaluation-2026-12-10.md` — Hermes evaluation and human adjudication
- `docs/ai/k8sgpt-local-model-evaluation-2026-12-10.md` — read-only K8sGPT evaluation and limits
- `docs/etcd-restore-g2-evidence-2026-11-26.md` — isolated etcd restore evidence

## Working rules

Read-only by default. Ask Lee before writes, deletes, resets, reboots, networking changes, installs, cloud applies, or production-cluster actions. Never expose tokens, keys, passwords, or kubeconfigs. Report commands, results, and limits.
