# Engineering decisions and tradeoffs

## A. Operating principles

- **Evidence.** Record the environment, date, command, output and exit status. Identify synthetic inputs and distinguish them from observations on a running system. Use the [evidence labels](INDEX.md#evidence-labels).
- **Change control.** Start with read-only inspection. Changes to live infrastructure, notification delivery and repository publication require explicit approval. Define the rollback path before execution.
- **Credentials.** The operator handles authentication privately. Never read, copy, print or hash the real cluster token in review tooling. Inspect only the permitted metadata. Keep private inventory, connection details and receiver values outside Git.
- **Reproducibility.** Pin reviews to a commit and preserve uncommitted work. Verify model findings against the actual diff and repeat the test with a known failure. Keep the [decision log](DECISIONS.md) as historical context.

## B. Technical decisions

### Keep a baseline as well as rolling snapshots

The rolling set provides recent recovery points. The baseline survives ordinary rotation and provides an older reference. An archive checksum catches a changed file, while a restore exercise tests whether the service can use it. Both sets remain vulnerable to losing the storage host.

### Test two kinds of recovery

The Kubernetes database holds the volume claim and the workload specification. The files live on NFS. I tested the [control plane](../etcd-restore-g2-evidence-2026-11-26.md) and the [application data](../../kubernetes/storage-demo/README.md) independently because either can succeed while the other fails.

### Separate detection from delivery

Prometheus evaluates rules. Alertmanager groups and routes alerts. A successful phone test covers one delivery path at a point in time. A single receiver remains a dependency, and repeated messages can obscure actionable failures. Review grouped alerts and delivery counters before adjusting the thresholds.

### Reconcile deliberately

I use manual Argo CD sync to inspect the affected resource before applying a correction. This makes drift visible and keeps the exercise reproducible. The tradeoff is that an unexpected change can persist until someone acts. The [drift record](../../kubernetes/argocd/README.md) shows the complete sequence.

### Measure missed incidents

A diagnostic that stays silent can appear accurate on a dataset dominated by healthy controls. The [diagnostic replay](../../labs/diagnostics/README.md) counts false alarms and missed cases separately. It evaluates rules against fixtures. A model still needs independent review before its advice informs a live change.
