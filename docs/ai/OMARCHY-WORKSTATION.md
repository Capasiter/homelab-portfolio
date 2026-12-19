# Omarchy workstation integration

**Record date:** 2026-12-18. This is a documented local assessment, not a live infrastructure certification.

## Roles and boundaries

| Component | Role | Evidence level |
|---|---|---|
| Omarchy desktop | Linux engineering workstation; dual RTX 3060 (12 GB each), 64 GB installed RAM; LM Studio and Hermes for bounded local review and approved implementation | Hardware and model inventory reported by the operator |
| Omarchy laptop | Lightweight terminal for remote operations and review | Intended role; persistent remote connectivity remains unverified |
| VM405 | Separate local inference environment | Prior bounded inference evidence; current availability unverified |
| GitHub | Authoritative published project, CI and human-reviewed change history | Repository evidence |

The [operating model](../operating-model.md) separates private operational tools and personal job-search records from this public portfolio. AI tools do not have authority to deploy infrastructure or merge their own changes.

## Local engineering observations

The operator supplied these local reports. Their original logs were not available for independent review during this documentation update.

| Date | Reported result | Limit |
|---|---|---|
| Dec 16 | 52 offline checks (10 PVC, 18 evidence collection, 24 backup validator), six applied-learning checks and OpenTofu formatting passed | Historical report; not a fresh run against this PR |
| Dec 17 | Automated review stopped after a local inference HTTP 500 response; no fallback was observed | Retry and failure-handling improvements remain unverified |
| Dec 18 | A subsequent team review completed its lead, three topic reviews and ranked decisions | Completion does not establish accuracy |
| Dec 18 | Four archive sets reportedly extracted with 715 files byte-matched per archive; Git integrity checks reportedly passed for both restored repositories | Original logs not independently reviewed; full workstation recovery on another target not demonstrated |

The local AI also reported a separate clean Git worktree based on current upstream. A clean worktree alone does not prove that older uncommitted changes were integrated. Review each intended change against upstream, retain the original checkout, and inspect the proposed diff before publication.

## Recovery acceptance criteria

- Preserve dated archive manifests, integrity results and command exit codes, without publishing sensitive paths or secrets.
- Exercise missing, corrupt and stale artifacts separately; assert expected failures rather than accepting unconditional success.
- Restore to an isolated target; verify essential files, permissions, Git integrity and repeatable tool availability.
- Record elapsed recovery time and unresolved dependencies. Do not claim a full workstation restore before those checks pass.

See the [recovery architecture](../../diagrams/recovery-architecture.svg), [engineering workflow](../../diagrams/engineering-workflow.svg), and the separately verified [application backup and restore evidence](../../kubernetes/storage-demo/README.md).
