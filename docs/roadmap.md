# Infrastructure validation roadmap

The [portfolio](../README.md) links to completed tests. These are the open questions I would tackle next.

![Roadmap overview: three columns separate documented historical evidence, near-term work and proposed future experiments. No future capability is shown as deployed.](../diagrams/future-architecture.svg)

## Completed milestones

The following are now supported by recorded evidence and local validation:

- OpenTofu VM provisioning and Ansible-managed Linux/K3s configuration.
- Protected application rollout validation with external HTTP checks.
- Kubernetes API VIP failover between lab servers.
- Argo CD drift detection and manual reconciliation.
- Historical full-volume application archive and restore into a fresh PVC (the archive source was Unraid-hosted data; D-026-8 retires the workflow. A read-only Proxmox guest-agent query confirmed the deployed timer active and enabled on VM 401 on December 27; the SSH access path remains blocked).
- Read-only restore verification of file contents, ownership and permissions.
- Offline diagnostic replay against 928 synthetic Kubernetes observations.

These are linked from the [portfolio README](../README.md). The items below are intentionally still open.

## Recovery priorities

| Question | Evidence needed to close it |
| --- | --- |
| Which VMs can I recover? | Match the guest inventory to the latest successful backup for each VM. Restore a selected guest on an isolated network and verify the services it provides. |
| Can I recover without the original desktop? | Retrieve the recovery key independently, restore onto a second trusted machine, check repository integrity and run the tools without resuming queued work. |
| Would the application survive a node change? | Reschedule the storage demo onto another node in a controlled test. Verify the mount, file hashes, ownership and permissions from the replacement pod. |
| What if Unraid fails? | This is an explicit non-goal: never back up Unraid or data stored on it. Unraid remains a destination for approved backups of other systems. Recovery after losing Unraid-hosted data is not claimed. |

These exercises extend the [single-node etcd restore](etcd-restore-g2-evidence-2026-11-26.md), [application volume test](../kubernetes/storage-demo/README.md#full-volume-restore-to-a-fresh-pvc-2026-12-10-cst) and [workstation archive checks](ai/OMARCHY-WORKSTATION.md).

## Operations

- **Alert quality.** Compare firing alerts with notification attempts and failures. Check grouping and repeat intervals before changing routes. Verify one approved critical test end to end.
- **API availability.** A bounded read-only probe and offline input/failure tests are now available at [`scripts/api-vip-probe.sh`](../scripts/api-vip-probe.sh) and [`scripts/test_api_vip_probe.py`](../scripts/test_api_vip_probe.py). Still repeat the [virtual IP failover exercise](../ansible/docs/k3s-api-vip-validation.md) with the bounded probe and timestamped output, then record the longest observed interruption. The offline tests do not establish live failover behavior.
- **Diagnostic accuracy.** Compare a controlled Kubernetes fault with the diagnostic tool’s conclusion and the operator’s findings. Keep live evidence separate from [synthetic rule tests](../labs/diagnostics/README.md).

## Longer-term options

Centralized log search and workload network policies are longer-term design options. Each needs a cost or operational impact assessment, a rollback plan and an acceptance test before deployment. None changes the Unraid backup boundary in [D-026-8](ai/DECISIONS.md).
