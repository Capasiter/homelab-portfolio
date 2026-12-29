# Project guide

The [portfolio](../../README.md) summarizes the results. This guide pairs the implementation with the check that supports each claim.

## Follow a change from code to a running service

| Layer | Implementation | What to inspect |
| --- | --- | --- |
| Infrastructure | [OpenTofu environments](../../proxmox/opentofu/environments/) | [VM creation and convergence](../../proxmox/opentofu/docs/k3s-live-validation.md) |
| Linux and Kubernetes | [Ansible roles](../../ansible/roles/) | [Cluster playbook rerun](../../ansible/docs/k3s-cluster-validation.md) |
| API access | [kube-vip role](../../ansible/roles/k3s_api_vip/) | [Ownership transfer after pod deletion](../../ansible/docs/k3s-api-vip-validation.md) |
| Web traffic | [Deployment, Service and Ingress](../../kubernetes/k8s-learning/web-demo.yaml) | [HTTP requests during rollout](../../kubernetes/k8s-learning/README.md) |
| Application delivery | [Argo CD Applications](../../kubernetes/argocd/applications/) | [Drift evidence before and after manual sync](../../kubernetes/argocd/evidence/) |
| Observability | [Monitoring configuration](../../kubernetes/observability/) | [Alert routing and delivery limits](../../kubernetes/observability/README.md#alert-delivery-ntfy) |

## Follow a backup through recovery

The [collector](../backup-evidence-collector.md) inventories artifacts. The [validator](../backup-artifact-validator.md) verifies snapshot checksums. The [isolated restore](../etcd-restore-g2-evidence-2026-11-26.md) checks whether a control plane can start from the saved state. Each answers a different question.

The demo uses an NFS volume. Historical [volume archive](../../ansible/roles/k3s_app_backup/) and [fresh-volume restore](../../kubernetes/storage-demo/README.md#full-volume-restore-to-a-fresh-pvc-2026-12-10-cst) evidence verifies file contents, owner, group and mode. Because the archive source was data stored on Unraid, D-026-8 retires this application-backup workflow. SSH access to the K3s node was historically blocked, but a read-only Proxmox guest-agent query on December 27 confirmed that the deployed `k3s-app-backup.timer` remains active and enabled on VM 401. The timer was not changed. The [offline restore verifier](../application-restore-verifier.md) documents the prior validation method.

## Review boundaries

The [CI workflow](../../.github/workflows/infrastructure-validation.yml) checks repository changes using fixtures, syntax checks, provider validation and rendered manifests. It has no deployment step. See the [open tests](../roadmap.md) for the measured API failover and diagnostic evidence still needed. The single Proxmox host remains a physical failure boundary. Per D-026-8, Unraid is never backed up and recovery after losing its stored data is not claimed.
