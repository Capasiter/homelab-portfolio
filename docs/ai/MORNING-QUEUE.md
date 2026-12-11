# Morning Queue — the single live working queue

> **Purpose:** one place for what is done, what is next, and what Lee needs to decide. This is a queue, not a historical log.

**Last updated:** 2026-12-11 — scheduled backup evidence merged; system organization is next.

## Done this stretch

- `CI` PR #90 recorded the successful fresh-PVC application restore.
- `CI` PR #91 added the restore verifier, eight fixture outcomes, CI integration, and documentation.
- `CI` PR #92 recorded the bounded Hermes and K8sGPT evaluations with explicit limits.
- `CI` PR #93 recorded the first unattended VM401 application backup: automatic timer execution, service exit 0, valid artifact checksum, verifier exit 0, and three retained rolling backups.
- `DOC` K8sGPT produced unsafe advice on its initial run. A repeat read-only scan exited 0 with no findings; controlled diagnostic evidence remains incomplete.
- `DOC` Hermes completed a bounded code review. Human adjudication confirmed 0 of 4 claimed bugs, while one claim prompted an additional passing regression fixture.
- `DOC` A corrected overnight Hermes audit ran 12 read-only tasks against pinned commit `7405c7b`. Human review rejected its stale, contradictory, or unsupported findings; nothing from the report was applied.

## Current next steps

1. Finish and merge the repository operating model and current-state cleanup.
2. Prepare a plan-only AWS S3 offsite-backup milestone with OpenTofu, least privilege, blocked public access, encryption, lifecycle controls, restore validation, and a budget alert.
3. Implement the reviewed AWS design later as a separate milestone with an explicit no-apply gate.

## Needed from Lee

1. Before any AWS apply, confirm the AWS region and budget-notification email.
2. Review the proposed AWS plan and estimated cost before authorizing cloud resource creation.

## Open work

- Current branch: `docs/refresh-current-state`.
- Complete one controlled K8sGPT diagnostic finding with command, output, and exit code. Do not create a failure in the live cluster solely for this test.
- Cross-node application rescheduling remains untested.
- Live application data and backup copies remain on one Unraid system until offsite backup is implemented.

## Big picture

The portfolio now proves automated provisioning, configuration management, CI validation, a three-server K3s control plane, protected application rollouts, monitoring and alert delivery, GitOps drift detection, API VIP failover, isolated etcd recovery, unattended application backups, and fresh-PVC recovery. The most important remaining production-style gap is an off-system backup destination with a tested restore. Organization and AWS offsite protection come before new platforms or tools.
