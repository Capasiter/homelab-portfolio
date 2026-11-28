# Session state

**Last updated:** 2026-11-27 (America/Chicago)

## Current state

- **G1 alert delivery:** complete.
- **G3 PVC backup:** Phase A non-destructive restore proof complete.
- **G2 etcd restore:** **PASS 2026-11-26** in isolated Proxmox VM 404 (k3s-restore-lab-01).
- Proxmox host: 192.168.0.202; restored VM address: 192.168.0.182; Unraid: 192.168.0.102.
- K3s v1.36.5+k3s1 restored the selected compressed etcd snapshot. Snapshot checksum was OK, restore completion was logged, the service was active, /readyz returned ok, restored namespaces were Active, and the restore node was Ready control-plane,etcd.
- Air-gapped K3s system images and kube-vip were imported locally; kube-vip reached Ready.
- G2 proves isolated restore validation only. It does not prove production failover, application-volume recovery, or multi-node rejoin.

## Next task

Run one read-only K8sGPT diagnosis against isolated VM 404. Capture the model, command, output, and exit code. Do not enable autonomous remediation or modify the production cluster.

## Source documents

- docs/ai/MORNING-QUEUE.md — current queue
- docs/etcd-restore-g2-evidence-2026-11-26.md — live G2 evidence
- docs/ai/K8SGPT-EVALUATION.md — next-step plan

## Working rules

Read-only by default. Ask Lee before writes, deletes, resets, reboots, networking changes, installs, or production-cluster actions. Never expose tokens, keys, passwords, or kubeconfigs. Report command, result, and exit code.
