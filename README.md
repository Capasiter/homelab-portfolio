# Homelab Infrastructure Portfolio

I’m **Lee Austin**. I build, operate, and improve infrastructure, then document what the evidence proves. This lab is where I practice Linux administration, automation, Kubernetes operations, monitoring, and recovery.

[Résumé](resume/Lee_Austin_Infrastructure_Support_Resume_2026.pdf) · [GitHub](https://github.com/Capasiter) · [LinkedIn](https://www.linkedin.com/in/leeaustinmn/) · [Latest release: v0.10.0](https://github.com/Capasiter/homelab-portfolio/releases/tag/v0.10.0)

[![Infrastructure validation](https://github.com/Capasiter/homelab-portfolio/actions/workflows/infrastructure-validation.yml/badge.svg)](https://github.com/Capasiter/homelab-portfolio/actions/workflows/infrastructure-validation.yml)

## The lab

Three production K3s virtual machines run on one Proxmox host. A separate disposable VM is used for isolated etcd restore validation, and VM405 has been used as a local Ollama endpoint for AI-assisted experiments. OpenTofu provisions infrastructure; Ansible configures Linux and K3s.

![Current architecture: GitHub validation, Proxmox with three K3s servers plus isolated restore and local inference VMs, monitoring, Argo CD, and Unraid storage.](diagrams/portfolio-architecture.svg)

[Detailed network and Kubernetes topology](diagrams/network-topology.svg) · [Engineering workflow](diagrams/engineering-workflow.svg) · [Backup and recovery architecture](diagrams/recovery-architecture.svg) · [Roadmap diagram](diagrams/future-architecture.svg)

GitHub Actions validates repository changes; it does not deploy to the live lab. The diagrams describe documented architecture and intended workflows, not current machine availability.

## What a successful rollout missed

Kubernetes reported a successful rolling restart, but an HTTP request timed out during the test. I added an HTTP readiness probe, set `maxUnavailable: 0` to preserve available replicas, and added a 10-second shutdown delay to give Traefik time to stop routing new requests to terminating pods. In the protected rollout test, **148 requests succeeded with zero observed failures**, and all three replicas were Ready.

[Read the investigation and test results](kubernetes/k8s-learning/README.md)

## Recent work and evidence

I tested two separate recovery paths. On November 26, I restored an etcd snapshot on an isolated VM and verified that the node reached Ready. On December 10, I restored application files into a fresh Kubernetes volume and checked their SHA-256 hashes, owner, group and permissions.

| Project | What the test showed | Evidence |
|---|---|---|
| Application rollout | 148 successful requests and no observed failures during a protected rollout; a separate check recorded 120 successful requests and no failures. | [Kubernetes learning project](kubernetes/k8s-learning/README.md) |
| Kubernetes API failover | The API address moved from server 02 to server 03 after its owner pod was removed; no failed probes were recorded and all nodes returned Ready. | [API failover test](ansible/docs/k3s-api-vip-validation.md) |
| etcd recovery | An isolated G2 restore-validation drill passed in VM 404 on 2026-11-26. This validates the recovery procedure in that test environment, not production failover. | [G2 evidence](docs/etcd-restore-g2-evidence-2026-11-26.md) |
| Application data backup | Daily full-volume backups of the `storage-demo` NFS export run from VM401. A restored archive passed file-hash, ownership, and permission checks in a fresh PVC. The first unattended scheduled backup completed successfully on December 11, 2026; its checksum and independent artifact verification passed. | [Storage demo](kubernetes/storage-demo/README.md) · [v0.10.0 release](https://github.com/Capasiter/homelab-portfolio/releases/tag/v0.10.0) |
| Local AI operations | VM405 has run Ollama with a local Qwen model; the Omarchy laptop verified direct inference and short Hermes/OpenCode tasks with paid fallback disabled. This demonstrates local connectivity and bounded coding trials, not reliable autonomous operations. | [Local AI workflow](docs/local-ai-workflow.md) · [Connection notes](docs/local-ai-connection.md) |
| Omarchy workstation | Desktop local-model integration and repository reconciliation; archive extraction and Git integrity checks reported locally, with full workstation recovery still pending. | [Workstation integration](docs/ai/OMARCHY-WORKSTATION.md) |
| GitOps drift | Argo CD detected replica-count drift; manual reconciliation returned the app to Synced, Healthy, and 3/3 available replicas. | [Argo CD validation](kubernetes/argocd/README.md) |
| Monitoring | The Prometheus, Grafana and Alertmanager stack supported a controlled test. An alert was observed firing and recovering, with external ntfy delivery confirmed. | [Monitoring validation](kubernetes/observability/README.md#alert-delivery-ntfy) |

## Limits and current recovery gaps

- The three production K3s VMs share one physical Proxmox host; this lab does not demonstrate physical-host resilience.
- VM 404 is a disposable validation environment, not a production cluster member.
- The etcd G2 restore-validation drill passed in isolation. Production failover and full disaster recovery are not claimed.
- Application data and its backups are on the same Unraid system. They do not protect against losing that system.
- A fresh-PVC restore passed with pod-level checksum, ownership, and permission verification. Recovery after loss of the Unraid system and cross-node application rescheduling with retained data remain untested.
- Full workstation reconstruction on a separate target has not been validated; AWS offsite protection remains planned.
- Argo CD reconciliation is manual; automatic self-heal and pruning are disabled.

## Explore the project

| Topic | Start here |
|---|---|
| Virtual machines and private network | [OpenTofu](proxmox/opentofu/) |
| Linux and Kubernetes configuration | [Ansible](ansible/) |
| Application deployment and rollout testing | [Kubernetes learning project](kubernetes/k8s-learning/README.md) |
| Persistent application data and backups | [Storage demo](kubernetes/storage-demo/README.md) |
| Monitoring and alerts | [Observability](kubernetes/observability/README.md) |
| Git-based application delivery | [Argo CD](kubernetes/argocd/README.md) |
| Offline AI triage | [Replay eight rules against 928 synthetic Kubernetes cases](labs/diagnostics/README.md) |
| Repository validation | [GitHub Actions workflow](.github/workflows/infrastructure-validation.yml) |
| Evidence flow and AI boundaries | [Portfolio operating model](docs/operating-model.md) |
| Linux workstation and local AI review | [Omarchy integration](docs/ai/OMARCHY-WORKSTATION.md) |
| Milestone history | [Changelog](CHANGELOG.md) |
| Proposed future work | [Project roadmap](docs/roadmap.md) |

## How I work

I validate changes, review the evidence, and use pull requests and CI before merging. Agents can help gather evidence and prepare suggestions; infrastructure changes remain human-reviewed. Credentials and private access files stay out of Git.

## About Lee

I’m moving into Linux systems, infrastructure support, and cloud operations after working in manufacturing, field service, and paid computer repair. I learn by building systems, testing them, troubleshooting failures, and documenting the results.

**Roles I’m pursuing:** Linux / Infrastructure Support · Systems Administration · Cloud Operations · Junior DevOps

[Résumé](resume/Lee_Austin_Infrastructure_Support_Resume_2026.pdf) · [LinkedIn](https://www.linkedin.com/in/leeaustinmn/) · [GitHub](https://github.com/Capasiter)
