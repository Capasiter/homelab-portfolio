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

**Plan:** inspect supported installation/version, deploy into an isolated namespace, expose it only through a local/private access path, and use a read-only service account first.

**Boundary:** no public exposure; no cluster-admin token; no write permissions for the first evaluation.

**Validate:** dashboard loads, namespaces/nodes/pods are visible, read-only permissions are enforced, and uninstall/rollback removes only Headlamp resources.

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

## Current next step

Choose Headlamp as the first read-only dashboard evaluation. Do not install it until its target namespace, service-account permissions, access path, and rollback command are reviewed.
