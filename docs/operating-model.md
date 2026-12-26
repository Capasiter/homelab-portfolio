# Homelab portfolio operating model

## Purpose

This document defines how live infrastructure, repository evidence, AI tools, temporary reports, and human-readable summaries fit together. Its goal is to keep the portfolio accurate, reviewable, and finishable as the system grows.

## Sources of truth

| Priority | Source | Role |
|---|---|---|
| 1 | Directly observed live evidence | Current operational state. Record the command, output, exit code, date, and limits before making a public claim. |
| 2 | `origin/main` | Authoritative current repository state. AI reviews must pin the exact commit being reviewed. |
| 3 | Merged evidence documents | Durable records of completed validations and their boundaries. |
| 4 | GitHub releases | Point-in-time published milestones. Later work belongs under `Unreleased` until another release is published. |
| 5 | `docs/ai/SESSION_STATE.md` | Current project and infrastructure summary for humans and AI tools. |
| 6 | `docs/ai/MORNING-QUEUE.md` | Short active queue containing only current decisions and next work. |
| 7 | Historical handoffs and archived documents | Context only. They must not override newer evidence or `origin/main`. |
| 8 | AI-generated reports | Untrusted proposals. They become evidence only after human verification against authoritative sources. |

When sources conflict, stop and identify whether the difference is current live drift, a newer repository change, or stale documentation. Never silently choose the most convenient claim.

## System roles

| Component | Intended role | Boundary |
|---|---|---|
| GitHub repository | Public technical record, automation, evidence, and employer-facing project | No credentials, private infrastructure state, or unsupported claims |
| DevOps workstation | Human-controlled administration, Git worktrees, validation, and PR preparation | Lee runs commands and approves changes |
| Herdr and SSH terminals | Human control surface for guided work | Not a source of truth by themselves |
| Omarchy desktop, Hermes and LM Studio | GPU-backed local inference, bounded reviews, and approved changes in isolated Git worktrees | Read-only by default; findings require human adjudication; private local configuration stays outside Git |
| Omarchy laptop | Lightweight terminal and remote operations console | Persistent remote sessions and current connectivity require validation |
| VM405 Ollama | Isolated local inference for bounded tools such as K8sGPT | No autonomous remediation or infrastructure writes |
| Google Drive | Readable master plan, interview preparation, and handoff summaries | Must not become a competing technical state database |
| Temporary audit directories | Quarantine area for raw AI output | Retain only until reviewed and summarized; never publish automatically |
| Private control center and job-search automation | Separate local projects | No personal records, operational configuration, or job-search data in the public portfolio |

## Evidence-to-publication workflow

1. Observe a bounded live or local result without exposing secrets.
2. Preserve the exact command, relevant output, exit code, date, and limitation.
3. Fetch and pin the current upstream commit; preserve dirty work before creating an isolated feature worktree for one outcome. Never reset or overwrite an older checkout to reconcile it.
4. Update the smallest set of current documents and tests.
5. Run applicable deterministic tests, inspect rendered diagrams and links, and inspect the complete diff for sensitive data, stale claims, and tests that only return success.
6. Open a pull request that separates evidence, conclusions, and limitations.
7. Merge only after green checks and human review.
8. Update the release or Drive summary only when it helps an employer or interviewer understand the result.

## AI operating rules

- Pin every repository-wide review to an exact commit from `origin/main`.
- Give each run one bounded question, declared scope, output format, and time limit.
- Prefer the smallest tool set required. Repository review does not need Kubernetes, SSH, AWS, browser, computer-control, cron, or write access.
- Require path-and-line evidence for repository findings and command evidence for live findings.
- Treat current evidence as stronger than historical handoffs.
- Require a contradiction check before labeling a defect.
- Do not infer physical topology, deployment status, or failure domains from filenames alone.
- A second model may challenge a finding, but agreement between models is not verification.
- Lee or a human reviewer decides whether a finding is confirmed, rejected, outside scope, or still uncertain.
- AI must never merge, apply cloud resources, remediate Kubernetes, or change live infrastructure autonomously.

## Definition of done

A capability is complete only when all applicable items are true:

- implementation exists in the repository;
- automated checks pass;
- the intended live or isolated validation was observed;
- commands, results, exit codes, dates, and limitations are recorded;
- README, roadmap, current-state notes, and changelog agree;
- the pull request is merged to `main`; and
- employer-facing claims remain narrower than the evidence.

Exploration, installation, connectivity, and an AI-generated suggestion are not completion by themselves.

## Cleanup and retention

- Keep active technical truth in the repository, not scattered handoff files.
- Keep only one current session-state document and one current queue.
- Mark historical records as archives instead of repeatedly rewriting their past claims.
- Summarize useful AI results into a reviewed evidence note, then remove disposable snapshots and duplicate reports.
- Keep Google Drive concise: one master plan, current interview material, and selected readable evidence.
- Do not reorganize large folder trees merely for appearance. Move files only when ownership or discoverability is genuinely unclear.

## Employer-focused finish order

1. Keep current evidence and navigation consistent.
2. Package the strongest troubleshooting and recovery stories for interviews.
3. Apply and interview while maintaining the project.
4. Treat private control-center development, new platforms, and broader AI autonomy as separate later work.

The Unraid boundary is explicit: do not back up Unraid or its stored data. Unraid may receive approved backups of other systems, but no Unraid-to-desktop or other copy plan is part of this roadmap.
