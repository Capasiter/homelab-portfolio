# Kubernetes capabilities evaluation plan

**Status:** Planned evaluation only. Nothing in this document is deployed or operational.

## Common rules

- Start in the isolated VM 404 cluster or a disposable namespace; do not begin on the production cluster.
- Read-only inspection first. Any install, manifest apply, network-policy change, certificate request, or log retention change requires Lee's explicit approval.
- Record the exact command, output, exit code, version, access boundary, and rollback step.
- Keep credentials, private keys, kubeconfigs, and generated certificates out of Git.
- A capability is not marked operational until its validation evidence is merged into the repository.

## Evaluation order

### 1. Headlamp — dashboard

**Planning readiness: READY. Deployment authorization: NOT granted. Operational completion: NOT achieved.** K8sGPT closure (explain decision + RBAC review) comes before this evaluation starts.

**Deployment approach (planned; unverified against current docs):**
- GitOps-managed: Headlamp manifest/Helm chart in the repo's Argo CD pattern, deployed **only to VM404** (isolated restore lab) or a disposable namespace — never to production first.
- Product version, chart version, and current compatibility: **UNVERIFIED** — check official Headlamp docs and the chart at evaluation time; do not pin a version from memory.
- Access route: local/private path only (existing ingress or the bastion port-forward pattern); no public exposure.
- Read-only identity: dedicated ServiceAccount + Role/ClusterRole with get/list/watch only; no cluster-admin token; no write verbs. Apply the same RBAC review discipline as K8sGPT (see `ACCESS.md` §7).
- Bounded resources: CPU/memory requests+limits sized for the small cluster; record actual usage.
- Proof of target identity: before enabling, verify the dashboard's service-account identity and that it targets the intended cluster (VM404), not production.

**Acceptance checks (each must pass with captured evidence):**
1. Dashboard loads in a browser over the private access path.
2. Namespaces, nodes, and pods are visible and match `kubectl` output.
3. Read-only permissions enforced: no write verbs in the bindings (or an authorized write attempt is denied).
4. Target identity proof: ServiceAccount and its bindings recorded; no cluster-admin.
5. Resource usage recorded (CPU/memory) and within the bounded limits.
6. Rollback: uninstall removes only Headlamp resources; unrelated workloads unchanged (before/after `kubectl get pods -A`).

**Evidence capture:** exact commands + exit codes, version, target environment, before/after workload health, resource impact, rollback result, and a merged evidence note before calling it operational (see “Evidence required per capability”).

**Boundary:** no public exposure; no cluster-admin token; no write permissions for the first evaluation. **No install, manifest apply, or image pull until Lee explicitly authorizes this specific evaluation.**

### 2. Loki — logs

**Plan:** document storage and retention first, deploy the smallest lab footprint, and send only selected application/platform logs.

**Boundary:** no external log export; redact secrets; define retention and disk limits before enabling collection.

**Validate:** query a known test log, verify timestamps/labels, confirm retention behavior, measure resource use, and remove the stack cleanly.

### 3. cert-manager — certificates

**Plan:** install CRDs/controller in the isolated cluster, use a staging or self-signed issuer first, and test one internal service.

**Boundary:** no production CA credentials; no public ACME account; no certificate automation for existing production services during evaluation.

**Validate:** certificate request reaches Ready, renewal behavior is observable, issuer failures are diagnosable, and uninstall leaves unrelated workloads unchanged.

### 4. NetworkPolicies — traffic controls

**Plan:** inventory current pod communication, add policies in a disposable namespace, begin with default-deny plus explicitly required DNS/application paths.

**Boundary:** never apply cluster-wide policies first; keep an emergency rollback manifest; protect the Kubernetes API and management path.

**Validate:** intended traffic succeeds, forbidden traffic fails, DNS remains functional, health checks remain green, and rollback restores the original behavior.

## Evidence required per capability

1. Version and target environment.
2. Deployment plan and access boundary.
3. Exact commands and exit codes.
4. Before/after workload health.
5. Resource/storage impact.
6. Rollback result.
7. A merged evidence note before calling the capability operational.

## K8sGPT status (2026-12-02)

K8sGPT basic analysis is complete (DOC — Lee's handoff): 40 findings / 52 problem instances found on the isolated VM404 restore lab, no execution errors; the report is preserved byte-identical in-repo (`docs/ai/evidence/`). Explain mode was interrupted and is incomplete. See `K8SGPT-EVALUATION.md` for details. This does not change the evaluation order below; Headlamp remains the next capability to evaluate.

## Current next step

Choose Headlamp as the first read-only dashboard evaluation. Do not install it until its target namespace, service-account permissions, access path, and rollback command are reviewed.
