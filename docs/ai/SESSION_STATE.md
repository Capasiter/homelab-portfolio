# Session state

**Last updated:** 2026-12-20 (America/Chicago)

## Current state

- `DOC` A controlled G1 notification reached the phone. Public receiver examples use placeholders. Current delivery requires separate verification.
- `DOC` G2 isolated etcd restore passed in VM 404 on 2026-11-26. The last recorded state on December 11 had K3s stopped and the NIC connected; current live state is unverified.
- `CI` G3 full-volume application backup is implemented. PR #90 records a successful restore into a fresh PVC with pod-level checksum, UID, GID, and mode verification.
- `CI` PR #91 adds a repeatable read-only application restore verifier with eight fixture outcomes.
- `CI` PR #92 records the bounded Hermes and K8sGPT evaluations with their human-adjudicated limits.
- `CI` PR #93 records the first unattended VM401 application backup. The timer fired automatically, the service exited 0, the artifact checksum passed, the independent verifier exited 0, and three rolling backups were retained.
- `DOC` The initial read-only K8sGPT run produced unsafe ConfigMap advice without a captured exit code. A repeat scan exited 0 with no problems detected. Phase 6.5 still needs one controlled diagnostic finding with complete evidence.
- `DOC` Hermes reviewed the PR #91 staged diff with `qwen3.5-9b`. Human adjudication confirmed 0 of 4 claimed bugs; one claim prompted an additional regression fixture.
- `DOC` A corrected overnight Hermes audit completed 12 read-only tasks against pinned commit `7405c7b`. Human review found multiple false positives and contradictory claims; none were applied.
- `DOC` Live application data and current backup copies still share one physical Unraid system.

- `DOC` The operating model was published in PR #94.
- `CI` PR #98 added the [offline diagnostics replay](../../labs/diagnostics/README.md). The 928 cases test reviewed rules against synthetic inputs.
- `CI` The offline diagnostics replay passes 24 age-regression checks and 928 synthetic cases: 60 expected alerts, 0 false alarms, and 0 missed alerts.
- `CI` The safe local demo (`./demo.sh`) runs the applied-learning checks and PVC validator without live-cluster access; current result is 6/6 checks passing and 14 fixture cases passing.
- `CI` Public Alertmanager receiver examples pass `python3 scripts/check-alert-examples.py`. This validates placeholders and configuration examples only; it does not prove current phone delivery.
- `DOC` The [December 20 workstation check](OMARCHY-WORKSTATION.md#encrypted-backup-check) records a scheduled encrypted export, an isolated restore and a manual follow-up. Independent workstation recovery remains untested.

## Recovery limits

The [single-node etcd drill](../etcd-restore-g2-evidence-2026-11-26.md) did not test production failover. The [fresh-PVC drill](../../kubernetes/storage-demo/README.md#full-volume-restore-to-a-fresh-pvc-2026-12-10-cst) required an available archive. Both the source and the archive reside on Unraid, so recovery after loss of that host remains unverified.

## Next tasks

See the [active queue](MORNING-QUEUE.md) for outstanding checks and the [roadmap](../roadmap.md) for acceptance criteria.

## Source documents

- `docs/ai/MORNING-QUEUE.md` — current queue
- `kubernetes/storage-demo/README.md` — application backup and restore evidence
- `docs/application-restore-verifier.md` — repeatable restore verification
- `docs/ai/local-ai-code-review-evaluation-2026-12-10.md` — Hermes evaluation and human adjudication
- `docs/ai/k8sgpt-local-model-evaluation-2026-12-10.md` — read-only K8sGPT evaluation and limits
- `docs/etcd-restore-g2-evidence-2026-11-26.md` — isolated etcd restore evidence

## Working rules

Read-only by default. Ask Lee before writes, deletes, resets, reboots, networking changes, installs, cloud applies, or production-cluster actions. Never expose tokens, keys, passwords, or kubeconfigs. Report commands, results, and limits.
