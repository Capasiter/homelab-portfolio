# Homelab Infrastructure Portfolio

### I build, operate, and improve real infrastructure—and document what the evidence proves.

I’m **Lee Austin**, transitioning from manufacturing, field service, and paid computer repair into Linux systems, infrastructure support, and cloud operations. This portfolio is a hands-on lab where I practice provisioning servers, automating configuration, running Kubernetes, monitoring services, and investigating failures.

**In plain language:** I use code to create and configure three Linux servers, connect them on a private network, run applications on them, and test how the system responds when something goes wrong.

[Résumé (PDF)](resume/Lee_Austin_Infrastructure_Support_Resume_2026.pdf) · [GitHub profile](https://github.com/Capasiter) · [LinkedIn](https://www.linkedin.com/in/leeaustinmn/) · [Latest release: v0.10.0](https://github.com/Capasiter/homelab-portfolio/releases/tag/v0.10.0)

[![Infrastructure validation](https://github.com/Capasiter/homelab-portfolio/actions/workflows/infrastructure-validation.yml/badge.svg)](https://github.com/Capasiter/homelab-portfolio/actions/workflows/infrastructure-validation.yml)

## The project at a glance

| What I built | What I tested |
|---|---|
| Three production Linux virtual machines running a Kubernetes cluster, plus a separate disposable restore-test VM | Application updates while sending live web requests; an isolated etcd restore test |
| Repeatable server creation and setup using OpenTofu and Ansible | Configuration can be rerun without making unnecessary changes |
| A private lab network and a stable address for the Kubernetes API | Kubernetes API access during a controlled failover exercise |
| Monitoring, alerts, and off-server backup workflows | Whether alerts recover and whether backup files pass integrity checks |
| Argo CD for deploying a sample application from Git | Whether it notices a changed setting and can restore the intended version |

**Latest delivered milestone:** Argo CD detected that a sample application had been changed from three copies to four, then a manual sync restored the intended three. [See the configuration and evidence](kubernetes/argocd/README.md).

> **Important scope:** All three Kubernetes servers run as virtual machines on **one physical Proxmox host**. The project tests recovery from selected software and process failures; it does not claim protection from physical host failure. The isolated G2 etcd restore-validation drill passed on 2026-11-26; production failover remains out of scope.

## Start here

If you have a minute, these are the best places to begin:

1. [See how the system is connected](#how-the-system-fits-together).
2. [Review the strongest test results](#what-the-tests-show).
3. [Read how I investigated and fixed a restore failure](#a-backup-copy-is-only-useful-if-it-can-be-trusted-and-restored).
4. [Browse the implementation](#explore-the-project).
5. [Download my résumé](resume/Lee_Austin_Infrastructure_Support_Resume_2026.pdf).

## How the system fits together

The diagram uses plain-language labels to show how the pieces connect. All three virtual machines run on one physical computer; the recovery storage sits outside that host.

![Architecture diagram showing GitHub and CI, three production K3s servers on Proxmox, the separate disposable VM 404 restore lab, monitoring, and Unraid backup storage.](diagrams/portfolio-architecture.svg)

**How to read the diagram:** the three green server boxes are the production K3s cluster. VM 404 is a separate disposable recovery test environment; it is not a fourth production member. Both environments share one physical Proxmox host.

**What those names mean:**

- **Proxmox** runs the virtual machines, like a computer running several separate computers.
- **OpenTofu** describes the virtual machines and network settings in files, so they can be recreated consistently.
- **Ansible** configures Linux and installs the software on those machines.
- **Kubernetes (K3s)** runs and manages the sample application across the three virtual machines.
- **Argo CD** watches application configuration in Git and helps apply it to Kubernetes.
- **Prometheus and Grafana** collect and display system health information.
- **etcd** stores Kubernetes’ configuration data. Its snapshots are saved to separate Unraid storage.

GitHub Actions checks formatting and configuration. It does **not** deploy changes to my live lab. Administrators reach the lab through a restricted SSH bastion, and the Kubernetes API is not public.

## What the tests show

These are results from specific documented exercises, not uptime guarantees.

| Exercise | Observed result | Details |
|---|---|---|
| Update an application while it receives requests | 148 successful requests and 0 observed failures in one protected rollout; a separate check recorded 120 successful requests and 0 failures | [Rolling-update test](kubernetes/k8s-learning/README.md) |
| Rerun server and cluster configuration | Ansible reported `changed=0` on the documented full rerun, meaning it found the machines already matched the requested settings | [Node validation](ansible/docs/k3s-node-validation.md) · [Cluster validation](ansible/docs/k3s-cluster-validation.md) |
| Move the Kubernetes API address after deleting its current owner pod | The address moved from server 02 to server 03; no failed API probes were recorded; all three nodes were Ready afterward | [API failover test](ansible/docs/k3s-api-vip-validation.md) |
| Exercise an alert and deliver it externally | Observed the system move from healthy, to a controlled failure and firing alert, then back to healthy; the alert path to an external push (ntfy) was confirmed end-to-end on a phone | [Monitoring validation](kubernetes/observability/README.md#alert-delivery-ntfy) |
| Check infrastructure for unexpected differences | Documented full OpenTofu checks reported no changes | [Provisioning validation](proxmox/opentofu/docs/k3s-live-validation.md) |
| Verify backup files and investigate restore | Snapshot integrity was verified and the isolated G2 etcd restore-validation drill completed successfully on 2026-11-26; a local PVC status validator also runs in the K3s health check | [G2 evidence](docs/etcd-restore-g2-evidence-2026-11-26.md) · [PVC status validator](scripts/pvc-status-validator.sh) |
| Test GitOps drift detection | Argo CD detected replica-count drift; manual reconciliation returned the application to Synced, Healthy, and 3/3 available replicas | [GitOps validation](kubernetes/argocd/README.md) |

The Actions badge above reports repository checks. It does not represent live cluster health.

## Engineering stories

### A deployment was green, but users still saw a timeout

The first rolling restart completed successfully according to Kubernetes, but a web request still timed out during the update. I added readiness checks and a graceful drain period, then configured the update to keep existing copies available while replacements became ready.

**Evidence:** 148 successful requests and no observed failures during the protected rollout test. [Read the test and implementation](kubernetes/k8s-learning/README.md)

### A backup copy is only useful if it can be trusted and restored

Live testing uncovered file ownership and checksum-file problems in the network storage workflow. I adjusted the export and made checksum files update safely. The backup process now verifies snapshot integrity and keeps a baseline plus three rolling backups.

The isolated restore path was subsequently completed and documented as G2 using K3s v1.36.5+k3s1. The result is a validation-cluster recovery proof, not a claim of production failover. [Read the evidence and limits](docs/etcd-restore-g2-evidence-2026-11-26.md).

### The Kubernetes API address moved when its owner pod was removed

I deleted the pod currently managing the API’s virtual IP while repeatedly checking the Kubernetes API through that address. Ownership moved from server 02 to server 03, the deleted pod was replaced, and all three nodes returned Ready.

This was a controlled pod-level test. It did not simulate a powered-off server, a failed network, or loss of the physical Proxmox host. [Read the method and evidence](ansible/docs/k3s-api-vip-validation.md)

## Explore the project

| If you want to learn about… | Start here |
|---|---|
| Creating the virtual machines and private lab network | [OpenTofu project](proxmox/opentofu/) |
| Linux setup and Kubernetes installation | [Ansible roles and playbooks](ansible/) |
| Application deployment and update testing | [Kubernetes learning project](kubernetes/k8s-learning/README.md) |
| Application data persistence + full-volume backup | [Storage demo](kubernetes/storage-demo/README.md) |
| Monitoring, dashboards, and alerts | [Observability project](kubernetes/observability/README.md) |
| Git-based application delivery | [Argo CD configuration](kubernetes/argocd/README.md) |
| Automated repository checks | [GitHub Actions workflow](.github/workflows/infrastructure-validation.yml) |
| Detailed milestone history | [Portfolio history](docs/portfolio-history-through-v0.7.md) · [Changelog](CHANGELOG.md) |

## What is still in progress

A useful portfolio should make the limits clear as well as the successes.

- **One physical host:** Three virtual machines provide multiple Kubernetes control-plane members, but they all depend on the same physical server.
- **Full disaster recovery:** Snapshot integrity and decompression have been checked; a complete etcd restore has not succeeded yet.
- **Application storage:** The Unraid-backed storage demo has documented persistence, single-file recovery, and a **full-volume backup + non-destructive restore proof** (2026-11-06), and PVC status is now validated in the K3s health check. Application rescheduling across nodes still needs testing.
- **Failover scope:** The recorded API exercise removed a Kubernetes pod. It did not test a whole server or host failure.
- **GitOps operation:** Argo CD sync is manual. Automatic correction and pruning are disabled.
- **Monitoring:** External alert delivery to a single ntfy topic is working (tiered by severity); redundant delivery, acknowledgement, and on-call escalation remain future work.

## Future layout (proposed, not deployed)

This diagram shows the direction I want to explore. **Dashed boxes and proposed labels are future work, not a description of the running lab.** The currently deployed foundation is shown for context.

![Proposed future homelab layout showing current infrastructure alongside planned local AI, a dedicated agent VM, Kubernetes capabilities, and human-reviewed changes. Dashed boxes are proposed, not deployed.](diagrams/future-architecture.svg)

### Local assistance, kept under human control

- **Desktop model server:** Use LM Studio on the desktop with two RTX 3060 GPUs (12 GB VRAM each) and 48 GB system RAM. Start with one active model and queue jobs; measure model fit, speed, context, and tool use before adding concurrency.
- **Dedicated Linux agent VM:** Keep general-purpose agents outside Kubernetes so they can help investigate it when the cluster is unhealthy. This VM would still share the existing physical Proxmox host, so it would not provide host-level redundancy.
- **Hermes:** Evaluate recurring health and capacity reports, backup-freshness checks, and incident triage using scoped read-only tools.
- **Continue or OpenCode:** Evaluate help preparing Ansible, OpenTofu, and Kubernetes changes on a separate Git branch.
- **K8sGPT:** Evaluate Kubernetes diagnosis from the agent VM; confirm a supported local model connection before relying on it.
- **Prime Agent:** Optional comparison for longer investigations, not a required always-on service.

Agents should gather evidence and prepare suggestions. Lee reviews the findings and code diff; changes go through a pull request and repository checks. No agent should make autonomous live infrastructure changes.

### Kubernetes capabilities to evaluate

- **Headlamp** for a browser-based Kubernetes dashboard.
- **Loki** for searching application and platform logs.
- **cert-manager** for automating certificate requests and renewals.
- **NetworkPolicies** to restrict pod-to-pod traffic, after testing how they affect each service.

These additions need a deployment plan, access boundaries, and validation before being described as operational.

### Recovery and storage goals

- Keep etcd snapshots and the protected restore token on separate Unraid storage.
- Expand the Unraid NFS application-storage demo with a tested full-volume backup and restore, not just individual-file recovery.
- Test whether applications can reschedule across Kubernetes nodes while keeping their data available.
- Run an isolated, on-demand restore drill to rebuild the cluster and recover application data. Record the steps, failures, and time to recovery.
- Store agent reports and handoffs durably so investigations leave a reviewable trail.

Etcd backups and application-volume backups protect different data and need separate recovery tests. The isolated G2 restore is complete; application-volume recovery remains a separate exercise.

### Completion status

| Goal | Status | Notes |
|---|---|---|
| **G1 (alert delivery)** | ✅ Done | ntfy spam fixed, Watchdog routed to `"null"` receiver (PR #70) |
| **CI checks for `k3s_app_backup`** | ✅ Done | Syntax-check, role-lint, template-render added (PR #78) |
| **G3 (PVC full-volume backup)** | ✅ Done | Phase A non-destructive restore proof (LIVE 2026-11-06) |
| **Hermes↔LM Studio connection** | ✅ Resolved | Reverse SSH tunnel working; `qwen/qwen3.5-9b` or `glm-4.7-flash` |
| **G2 (etcd restore drill)** | ✅ Done (2026-11-26, LIVE) | Isolated VM 404 restore-validation drill passed; see `docs/etcd-restore-g2-evidence-2026-11-26.md` |

## Completion checks

1. Restore an etcd snapshot in an isolated environment and document a successful recovery.
2. Back up and restore a full application volume, then verify permissions and cross-node rescheduling.
3. Extend alert delivery (acknowledgement, on-call escalation, redundant probes) and test network rules during controlled failures.
4. Compare the local tools on the same diagnosis, backup-check, and small code-change tasks; record evidence quality, tool use, speed, and human intervention.

**Limits remain:** the proposed agent VM and the three K3s servers share one physical host, and local model inference depends on the desktop being available. This design adds capabilities to explore, not physical-host redundancy.

## Security and working practices

- Keep the lab network private and use restricted SSH access.
- Keep credentials, private keys, Kubernetes access files, state files, and saved plans out of Git.
- Pin installation artifacts and verify their SHA-256 checksums.
- Use read-only permissions for repository CI; do not expose infrastructure credentials to public checks.
- Validate configuration before restarting services and document the outcome.
- Use pull requests and change review for infrastructure updates.

[More security details and documented tradeoffs](docs/portfolio-history-through-v0.7.md#security)

## About Lee

I’m moving into Linux systems, infrastructure support, and cloud operations after working in manufacturing, field service, and paid computer repair. I learn by building working systems, testing them, troubleshooting what fails, and writing down what the results do—and do not—show.

**Roles I’m pursuing:** Linux / Infrastructure Support · Systems Administration · Cloud Operations · Junior DevOps

[Résumé (PDF)](resume/Lee_Austin_Infrastructure_Support_Resume_2026.pdf) · [LinkedIn](https://www.linkedin.com/in/leeaustinmn/) · [GitHub](https://github.com/Capasiter)

---

