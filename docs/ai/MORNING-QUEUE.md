# Morning Queue — the single live working queue

> **Purpose:** one place for what is done, what is next, and what Lee needs to decide. This is a queue, not a historical log.

**Last updated:** 2026-12-10 — fresh-PVC recovery, restore verifier, and bounded local-AI review completed.

## Done this stretch

- `CI` PR #90 recorded the successful fresh-PVC application restore.
- `CI` PR #91 added the restore verifier, eight fixture outcomes, CI integration, and documentation.
- `DOC` K8sGPT produced unsafe advice on its initial run. A repeat read-only scan exited 0 with no findings; controlled diagnostic evidence remains incomplete.
- `DOC` Hermes completed a bounded code review. Human adjudication confirmed 0 of 4 claimed bugs, while one claim prompted an additional passing regression fixture.

## Current next steps

1. Verify the first scheduled VM401 application backup after 2026-12-11 03:49:54 CST.
2. Finish and merge the local-AI evaluation documentation branch.
3. Tomorrow, design the low-cost AWS S3 offsite-backup milestone with OpenTofu, least privilege, public-access blocking, encryption, lifecycle controls, and a budget alert.

## Needed from Lee

1. Run the scheduled-backup evidence command after the timer fires.
2. When rested, confirm the AWS region and budget-notification email before any cloud apply.

## Open work

- Current branch: `docs/local-ai-review-evidence`.
- Complete one controlled K8sGPT diagnostic finding with command, output, and exit code. Do not create a failure in the live cluster solely for this test.
- Cross-node application rescheduling remains untested.
- Live application data and backup copies remain on one Unraid system until offsite backup is implemented.

## Big picture

G1 alerting, G2 isolated etcd recovery, G3 application backup, fresh-PVC recovery, restore verification, a K8sGPT clean scan exited 0 while controlled diagnostic evidence remains incomplete, and one Hermes code-review evaluation is complete. Scheduled-backup evidence and offsite AWS protection are next.
