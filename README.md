# Linux infrastructure and Kubernetes operations

**Lee Austin** · [Résumé](resume/Lee_Austin_Infrastructure_Support_Resume_2026.pdf) · [LinkedIn](https://www.linkedin.com/in/leeaustinmn/) · [Releases](https://github.com/Capasiter/homelab-portfolio/releases)

I built a three-server Kubernetes lab on a single Proxmox host. My main test is whether someone can still use an application while I change the system beneath it. I check that from outside the cluster, then trace failures through the ingress, service and pods.

**Seeking:** Linux support, systems administration and infrastructure operations roles.

> **Lab scope:** This is a self-managed homelab, not a production environment. The evidence demonstrates repeatable infrastructure practices, troubleshooting, automation, recovery testing and operational judgment within a controlled lab.

[![Infrastructure validation](https://github.com/Capasiter/homelab-portfolio/actions/workflows/infrastructure-validation.yml/badge.svg?branch=main)](https://github.com/Capasiter/homelab-portfolio/actions/workflows/infrastructure-validation.yml)

## Start here

- **Troubleshooting:** [When a rollout succeeded but a user request timed out](kubernetes/k8s-learning/README.md)
- **Recovery:** [Application volume restore and verification](kubernetes/storage-demo/README.md#full-volume-restore-to-a-fresh-pvc-2026-12-10-cst), plus the [selected engineering work](#selected-engineering-work)
- **Reproducibility:** [Run the safe local validation demo](#run-a-check-locally)

## How the lab works

OpenTofu creates the Ubuntu VMs. Ansible configures Linux and joins all three servers to a K3s cluster. Each runs a control plane and holds an embedded etcd member. A virtual IP gives administrators one Kubernetes API endpoint even when ownership moves between servers.

Applications take a different path. Traefik routes incoming requests to ready backends. The storage demo mounts an NFS volume on Unraid, so replacing a pod and recovering its files are two separate tests.

![Lab architecture showing the client request path, Kubernetes API, three K3s servers on one physical host, and separate cluster and file recovery paths.](diagrams/lab-overview.svg)

[Network topology](diagrams/network-topology.svg) · [Management and CI](diagrams/portfolio-architecture.svg) · [Backup and restore paths](diagrams/recovery-architecture.svg)

## A rollout succeeded. A user request timed out.

Kubernetes reported that a rolling restart had completed successfully. My HTTP test through Traefik caught a request timing out after **2,002 ms**. The original deployment had no readiness probe, so a running container could receive traffic before it could answer a request.

I added an HTTP readiness check and a five-second stability window. I set `maxUnavailable: 0` explicitly and delayed shutdown by ten seconds to let routing updates propagate. I kept an external request loop running during the next rollout.

**148 of 148 requests succeeded.** A second run passed **120 of 120**. I changed several controls together, so these tests establish how the combined configuration behaved. They don’t isolate the original cause.

[Read the investigation](kubernetes/k8s-learning/README.md) · [Inspect the deployment](kubernetes/k8s-learning/web-demo.yaml)

## Selected engineering work

| Question | What I tested | Evidence |
| --- | --- | --- |
| Would a second Ansible run change a healthy cluster? | Re-ran the full cluster playbook. All three servers reported `changed=0`. | [Deployment log](ansible/docs/k3s-cluster-validation.md) |
| Could the Kubernetes API move between servers? | Removed the pod holding the virtual IP. The address moved to another server. The original probe had no request timeout, so that run did not measure interruption length. A bounded read-only probe now has offline input and failure-handling tests; it has not yet been used in a repeat live failover run. | [Failover evidence](ansible/docs/k3s-api-vip-validation.md), [bounded probe](scripts/api-vip-probe.sh), [offline tests](scripts/test_api_vip_probe.py) |
| Could I recover cluster state? | Restored an etcd snapshot into an isolated VM. The API answered health checks, the node reached Ready and two namespaces were present. | [Restore record](docs/etcd-restore-g2-evidence-2026-11-26.md) |
| Could an application read its recovered files? | Restored a full archive into a fresh persistent volume. A read-only pod verified both files, including contents, ownership and permissions. | [Volume recovery](kubernetes/storage-demo/README.md#full-volume-restore-to-a-fresh-pvc-2026-12-10-cst) |
| Would GitOps detect an unexpected change? | Changed the replica count outside Git. Argo CD detected drift. Manual reconciliation returned the app to three available replicas. | [Before and after](kubernetes/argocd/README.md) |
| Would a service failure reach an operator? | Observed a controlled alert fire and recover. Confirmed a notification on the phone during a separate delivery test. | [Monitoring and alerts](kubernetes/observability/README.md) |

## Skills demonstrated by evidence

| Skill | Evidence in this repository |
| --- | --- |
| Linux systems administration | [Ansible baseline and idempotence validation](ansible/docs/k3s-cluster-validation.md) |
| Kubernetes operations | [K3s rollout troubleshooting](kubernetes/k8s-learning/README.md), [API VIP failover](ansible/docs/k3s-api-vip-validation.md) |
| Infrastructure as code | [OpenTofu environments and validation](proxmox/opentofu/README.md) |
| Backup and recovery (from an available archive) | [Fresh-PVC application recovery](kubernetes/storage-demo/README.md#full-volume-restore-to-a-fresh-pvc-2026-12-10-cst), [restore verifier](docs/application-restore-verifier.md) |
| Monitoring and alert delivery (lab) | [Controlled alert and delivery validation](kubernetes/observability/README.md#controlled-availability-test) |
| Testing and safe automation | [Offline validation demo](#run-a-check-locally), [CI workflow](.github/workflows/infrastructure-validation.yml) |

## Run a check locally

### Would the alert rules catch an incident?

From the repository root with Python 3.10 or newer, run this offline test. It needs no cluster, credentials or model server.

```sh
./demo.sh
python3 -IB labs/diagnostics/check.py
python3 -IB scripts/test_api_vip_probe.py
```

The first command runs the applied-learning checks and PVC fixture validator. The third command tests VIP probe argument validation, successful requests, evidence-file preservation and intermittent failures using a stub SSH command; it does not contact a cluster. The [diagnostics lab](labs/diagnostics/README.md) replays eight Kubernetes rules against **928 synthetic cases**. Only 60 should alert. A rule that stayed silent would score nearly 94% accuracy while missing every incident. The test counts missed alerts and false alarms separately.

The reviewed rules caught **all 60 expected alerts** with zero false alarms and zero invalid results. The script also runs 24 separate checks for the five-minute threshold and missing age values.

### Would a restore pass with the wrong permissions?

On Linux, run the [application restore verifier tests](docs/application-restore-verifier.md) from the repository root.

```sh
bash scripts/test-verify-app-restore.sh
```

Expect eight tests to pass. One fixture changes file permissions while leaving the contents intact. The verifier must reject that restore because a matching checksum alone cannot tell you who can read the file.

## What the tests leave open

The three K3s servers share **one physical host**. Losing that host is a different failure from losing one VM. Historical application data and archive tests used the same Unraid system. Per [D-026-8](docs/ai/DECISIONS.md), backing up Unraid or data stored on it is not part of the current recovery scope; the prior restore results do not establish recovery after Unraid loss. The previously deployed application-backup timer was confirmed active and enabled on VM 401 on December 27 through a read-only Proxmox guest-agent query. D-026-8 retires the workflow; the timer remains installed and running.

[Next tests and acceptance criteria](docs/roadmap.md)

## Explore the repository

- **Provision and configure** — [OpenTofu modules and environments](proxmox/opentofu/README.md) and [Ansible roles and playbooks](ansible/README.md).
- **Verify recovery** — [Backup inventory](docs/backup-evidence-collector.md), [archive validation](docs/backup-artifact-validator.md) and [workstation recovery results](docs/ai/OMARCHY-WORKSTATION.md#encrypted-backup-check).
- **Review changes** — [GitHub Actions](.github/workflows/infrastructure-validation.yml) checks code and fixtures without deploying to the lab. The [engineering notes](docs/ai/INDEX.md) cover local model evaluations and review decisions.

My background is in manufacturing, field service and computer repair.
