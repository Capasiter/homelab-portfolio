# Engineering milestones and local model evaluations

For active infrastructure work see the [validation roadmap](../roadmap.md). This page records what the earlier phases of the project established.

## Infrastructure milestones

| Exercise | Result | Remaining boundary |
| --- | --- | --- |
| G1 · [Alert delivery](../../kubernetes/observability/README.md#alert-delivery-ntfy) | One controlled alert reached the phone. | No independent delivery path. |
| G2 · [Isolated control-plane restore](../etcd-restore-g2-evidence-2026-11-26.md) | A single node reached Ready with both application namespaces. | Multi-node rejoin and physical host loss were outside the drill. |
| G3 · [Full-volume recovery](../../kubernetes/storage-demo/README.md#full-volume-restore-to-a-fresh-pvc-2026-12-10-cst) | A read-only pod verified both files and their metadata on a fresh volume. | The archive and source still share a storage server. |

## Local model evaluation

1. [Code review](local-ai-code-review-evaluation-2026-12-10.md) tested whether proposed defects survived inspection. One finding prompted a regression test. None of the four reported bugs was confirmed.
2. [Kubernetes diagnosis](k8sgpt-local-model-evaluation-2026-12-10.md) exposed unsafe advice. The next test needs a known fault, complete command results and a separate operator assessment.
3. [Unattended audit](local-ai-overnight-audit-evaluation-2026-12-11.md) showed why reviews need a pinned revision. Historical limitations can otherwise be mistaken for present defects.
4. [Synthetic diagnostic replay](../../labs/diagnostics/README.md) freezes the reviewed rules before evaluating the second set of cases. The fixtures exercise rule behavior independently of the model server.

## Evaluation criteria

For a new trial, record the exact input, revision, model, tool access, elapsed time, false alarms, missed cases and human corrections. Keep live operations read-only and obtain separate authorization for changes. The [capability evaluation plan](KUBERNETES-CAPABILITIES-EVALUATION.md) describes possible future experiments.
