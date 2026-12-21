# Local AI overnight-audit evaluation — 2026-12-11

## Purpose

This note evaluates an overnight repository audit performed by Hermes with a local model. The audit was advisory and read-only. Its output was quarantined outside the repository and reviewed by a human before any change was considered.

## Recorded setup

| Field | Value |
|---|---|
| Interface | Hermes Agent CLI |
| Model | `qwen/qwen3.5-9b` through LM Studio |
| Tool scope | Repository file access only |
| Corrected snapshot | Commit `7405c7b` from `origin/main` |
| Tasks | 12 bounded review and synthesis tasks |
| Task execution | All 12 returned exit code 0 |
| Live infrastructure access | None |
| Autonomous repository changes | None |

The tasks covered documentation consistency, navigation, automation and CI, infrastructure code, recovery risks, security, recruiter presentation, interview stories, a plan-only AWS concept, maintenance backlog, adversarial claim review, and final synthesis.

## Snapshot-control failure and correction

The first run unintentionally audited local commit `422ce13` instead of the intended `origin/main`. A local clone caused the new clone to treat the source worktree branch as its remote main reference. The runner was corrected to resolve `refs/remotes/origin/main` in the source repository and then check out that exact commit in the snapshot.

The corrected run recorded snapshot `7405c7b`, matching `origin/main` at the start of that audit. This demonstrated that naming a branch is weaker evidence than recording and verifying the exact commit hash.

## Human adjudication

| AI claim | Decision | Reason |
|---|---|---|
| The isolated G2 recovery only verified decompression and remained incomplete | Rejected | Current evidence records a successful isolated VM404 restore. Production failover remains explicitly outside that result. |
| K3s VMs and Unraid shared one physical host | Rejected | The K3s VMs share the Proxmox host; Unraid is a separate physical system. Application data and its current backup copies share Unraid. |
| The K3s OpenTofu environment lacked its configuration files | Rejected | `origin/main` contains `main.tf`, `variables.tf`, `outputs.tf`, provider and version files, a lock file, an example variables file, and documentation. |
| Application backup automation was not implemented | Rejected | The repository contains the role, playbook, systemd units, backup script, CI checks, and merged validation evidence. |
| A deliberately missing fixture file was a repository defect | Rejected | The path was part of a negative test intended to prove failure behavior. |
| The repository overclaimed autonomous AI operation | Rejected | Current documents explicitly require read-only operation, human review, and no autonomous remediation or merge. |
| K8sGPT still needed complete controlled diagnostic evidence | Confirmed | The clean repeat exited 0 without a finding, while the earlier unsafe finding lacked a captured exit code. |

## Result

- `DOC` The corrected audit completed all scheduled tasks without gaining write, SSH, Kubernetes, AWS, browser, or computer-control access.
- `DOC` No audit finding was applied directly to the repository or live infrastructure.
- `INFER` Exit code 0 proved task execution, not analytical accuracy.
- `INFER` The model was useful for generating review questions and interview-story candidates, but unreliable as an autonomous repository auditor.
- `INFER` Human adjudication prevented stale evidence, invented topology, negative-test misunderstandings, and contradictory conclusions from becoming public claims.

## Required controls for future long-running reviews

1. Resolve and record the exact `origin/main` commit before creating the snapshot.
2. Provide an explicit authority order: current commit, current evidence, current state, roadmap, then historical archives.
3. Require every defect claim to cite a current path and line and to check for contradictory evidence.
4. Label topology or deployment conclusions as uncertain unless directly documented.
5. Keep write, network, infrastructure, cloud, browser, delegation, cron, and computer-control tools disabled.
6. Treat reports as quarantined hypotheses until a human classifies each retained finding.
7. Use a larger local model for cross-document synthesis and compare it on the same bounded benchmark before expanding its authority.

## Limits

- One small local model and one repository snapshot were evaluated.
- The audit did not test live infrastructure, current cloud pricing, or external links.
- The final synthesis inherited errors from earlier tasks despite being instructed to reconcile them.
- This evaluation does not establish that a larger model will be accurate; it defines controls and a benchmark for testing one.
