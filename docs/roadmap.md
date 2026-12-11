# Project Roadmap

This page tracks work to evaluate or complete. Proposed items are not descriptions of deployed infrastructure. Update their status only when supported by new evidence.

## Recovery and storage

- Completed the [first scheduled VM401 application backup](../kubernetes/storage-demo/README.md#first-scheduled-full-volume-backup-2026-12-11-cst). The timer fired automatically, the service exited 0, the artifact checksum passed, the independent verifier passed, and three rolling backups were retained.
- Completed the [full-volume restore drill](../kubernetes/storage-demo/README.md#full-volume-restore-to-a-fresh-pvc-2026-12-10-cst). A read-only pod verified both files on a fresh PVC.
- Test whether the application can reschedule to another K3s node while retaining access to its data.
- Consider a second backup destination outside the Unraid system that holds the application data and current backup copies.
- Keep etcd recovery validation separate from application-volume recovery. The isolated G2 etcd restore-validation drill passed on 2026-11-26; production failover was not tested.

## Operations and observability

- Evaluate redundant alert delivery, acknowledgement, and escalation.
- Consider Loki for centralized log search and NetworkPolicies for workload isolation; prepare and validate a deployment plan before describing either as operational.
- Keep controlled failure exercises scoped and record their limits.

## Local AI assistance

- Compare Hermes, Continue or OpenCode, K8sGPT, and local models on bounded tasks such as evidence collection, backup review, and small code changes.
- Record accuracy, evidence quality, tool use, speed, and human intervention.
- Keep agents read-only for live infrastructure. They may prepare findings and proposed code on a separate branch; a human reviews changes and deployment plans.
- Verify local model connectivity and tool support before relying on an agent for diagnosis.

## Working boundaries

- Do not place credentials, private keys, Kubernetes access files, or live infrastructure state in Git or public CI.
- Keep production deployment separate from repository validation.
- Describe a capability as complete only after its stated success criteria have been observed and recorded.
