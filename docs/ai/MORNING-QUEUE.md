# Morning Queue — the single live working queue

> **Purpose:** one place for *what's done, what's blocked, and the 2–3 things Lee must answer*. Replaces ad-hoc phone summaries (D-026-6). The agent updates this at the end of every work block; Lee answers the decisions; the agent executes. Keep it short — if it's long, split the work.

> **Rule:** this is a *queue*, not a log. `SESSION_STATE.md` is the full history; this file is only the live "next" and "needed." Mirror the "Needed from Lee" section to the phone when a work block finishes.

**Last updated:** 2026-12-06 (Bionic, Agent 30) — close-out diffs applied under Lee's approval (2026-12-06). **P-6 resolved: Route B** (Lee runs Unraid checks himself; no key installation). Unraid-side §8 checks executed 2026-12-05: **Unraid-side backup artifact validation complete** (etcd freshness/retention/integrity PASS; app artifact existence/integrity PASS; array/SMART user-observed UI evidence). **VM401 A7–A11 node-side checks executed 2026-12-06 (Lee via Proxmox console, `qm guest exec 401`): Host A COMPLETE for the checked backup scope** — etcd scheduled-backup operation PASS; application/PVC recurring backup **NOT DEPLOYED on VM401** (FAIL for recurring-backup readiness; scoped to VM401 + checked locations); Host C/VM-PBS remains BLOCKED pending access. K8sGPT report preserved in-repo (`docs/ai/evidence/k8sgpt-analysis-reviewed-20261203.json`, byte-identical + provenance). File counts re-derived via `git status`: **15 modified + 10 untracked = 25**, HEAD `1d12dd4`, stash intact. Token-handling approval remains deferred; no backup jobs started; no commits/pushes.

---

## Done (this stretch)
- **P-3/P-6/P-7 cleanup DONE**: gitignore already in place; storage-demo Explore row added to README; stale duplicate `docs/diagrams/future-architecture.svg` removed.
- **G1 (alert delivery) DONE (CI/LIVE)**: ntfy spam fixed, Watchdog routed to `"null"` receiver (PR #70).
- **G3 (PVC full-volume) DONE (CI/LIVE)**: build (`k3s_app_backup` role, PR #75) + first backup + Phase A non-destructive restore proof (LIVE 2026-11-06).
- **CI checks for `k3s_app_backup` DONE**: added syntax-check, role-lint, template-render steps (PR #78 merged).
- **Hermes↔LM Studio connection RESOLVED**: reverse SSH tunnel working; Hermes using `qwen/qwen3.5-9b` (non-reasoning model) for fast responses.
- **G2 execution complete (LIVE)**: VM 404 restored the selected snapshot, returned a Ready control-plane/etcd node, and loaded the required air-gapped images. See `docs/etcd-restore-g2-evidence-2026-11-26.md`.
- **K8sGPT basic analysis complete (DOC — Lee's handoff)**: 40 resource findings, 52 problem instances, no execution errors. Explain mode interrupted (exit 130), incomplete.
- **K8sGPT report preserved (LIVE — Agent 5, 2026-12-03; repo copy added 2026-12-06)**: SHA-256 verified, 4 copies (VM405, workstation, Windows local, byte-identical repo copy + provenance). All 40 findings reviewed — consistent with expected isolated-restore state.
- **K8sGPT config recovered (LIVE — Agent 5, 2026-12-03)**: v0.4.41, backend `localai`, model `qwen/qwen3.5-9b`, baseurl `http://127.0.0.1:1235/v1`, kubeconfig user `k8sgpt-reader` targeting VM404.
- **Task 0 prep corrected (Agent 5, 2026-12-03)**: 7 script-analysis corrections applied to `TASK0-STORAGE-RECOVERY-PREP.md` (retention, token conflict, artifact layout, service discovery).
- **Work queue Tasks 1–12 complete (2026-12-04, Agents 12–16)**: reconciliation verified, roadmap contradictions flagged, `EVIDENCE-LEDGER.md`, `K8SGPT-REPORT-ANALYSIS.md`, `EVIDENCE-CAPTURE-RUNBOOK.md`, `MODEL-EVALUATION-PACK.md` (12 cases + rubric), RBAC review in `ACCESS.md` §7, cleanup inventory in `K8SGPT-EVALUATION.md`, Headlamp design in `KUBERNETES-CAPABILITIES-EVALUATION.md`, `K8SGPT-CASE-STUDY.md` + README link.
- **Task 12 validation (Agent 16, 2026-12-04)**: secret scan clean; 49 relative links resolve; diff review found no historical rewrites or contradictions; one cross-doc inconsistency fixed (`local-ai-connection.md` base URL). 19 changed files (13 modified + 6 new), working tree left uncommitted for Lee's review.
- **Unraid-side backup artifact validation COMPLETE (2026-12-05, Route B):** etcd — 3 rolling pairs Dec 3/4/5 (~03:17–03:21 CST), daily cadence, retention-3, `sha256sum -c` 3/3 OK, newest 19.3 h < 26-h threshold: PASS. App — single Nov 6 artifact verifies clean; tar digest `30b7698b…` == recorded G3 digest: existence/integrity PASS; freshness/cadence resolved node-side 2026-12-06 → **NOT DEPLOYED on VM401** (next bullet). NFS service live (processes); exports match repo docs (`.162` ACL); capacity verbatim (`shfs 11T 4.0T 7.0T 36%` backups; `shfs 7.3T 6.1T 1.3T 84%` app-data). Array/SMART: user-observed UI evidence (array started, 8 disks, no SMART errors). Fresh artifacts prove delivery to Unraid, not the node's current mount configuration or timer health — resolved node-side 2026-12-06 (next bullet).
- **VM401 node-side checks A7–A11 COMPLETE (2026-12-06, Lee via Proxmox console `qm guest exec 401`):** identity confirmed (`k3s-server-01`, 10.20.0.101; VIP 10.20.0.110 hosted on VM401). etcd: timer loaded/enabled/active, last trigger Sun 2026-12-06 03:17:23 CST, service exit 0/SUCCESS, live NFSv3 mount from 192.168.0.102, persistent /etc/fstab systemd-automount, Dec 6 snapshot 1796548644 checksum OK, exactly 3 rolling ZIPs (retention verified) → **etcd category PASS; Host A complete for the checked backup scope**. App/PVC recurring: service/timer/executable/scheduler/mount/fstab all absent on VM401; `/mnt/k3s-app-data` resolves to VM401 root ext4 → **NOT DEPLOYED / FAIL** for recurring-backup readiness (VM401 scope; historical Nov 6 artifact still PASS). Unknown-config-flag warnings recorded without treating them as backup failure. Host C/VM-PBS remains BLOCKED (no verified route). Details: `TASK0-STORAGE-RECOVERY-PREP.md` §8.7.

## Current next step
- ✅ **K8sGPT basic analysis complete** — documentation reconciliation done (12 files).
- ✅ **K8sGPT report preserved** — LIVE, SHA-256 verified, 4 copies (incl. byte-identical repo copy), all findings reviewed.
- ✅ **Work queue Tasks 0–12 (offline)** — complete and recorded in `SESSION_STATE.md` (Task 12 section).
- ▶️ **Task 0 live checks: storage recovery and backup verification** — **P-6 resolved: Route B; Host A COMPLETE (2026-12-06).** Unraid-side checks executed 2026-12-05; VM401 node-side A7–A11 executed 2026-12-06: etcd category PASS; app/PVC recurring NOT DEPLOYED on VM401. **Remaining: VM/PBS verification (Host C — no verified route), Lee's review/commit decision, app-backup role deployment decision (separate approved task).**

## Needed from Lee (decisions)
1. ~~**P-6: Unraid access route for Task 0 live checks**~~ — **RESOLVED 2026-12-05: Route B** (D-026-8). Lee SSHes to Unraid himself; agent records output as LIVE evidence; no key installation. Unraid-side checks executed and recorded (§8.6).
2. ~~**Approve the close-out documentation diffs**~~ — **APPLIED 2026-12-06** under Lee's approval ("yes update please and sync everything please"): SESSION_STATE, MORNING-QUEUE, DECISIONS, ROADMAP, TASK0-STORAGE-RECOVERY-PREP, INDEX, plus CHANGELOG fix + [Unreleased] population, validator Windows-symlink portability, README milestone row/practices bullet.
3. ~~**VM401 console check (A7–A11)**~~ — **DONE 2026-12-06** (Lee via Proxmox console): etcd category PASS; app/PVC recurring NOT DEPLOYED on VM401 (recorded as FAIL for recurring-backup readiness, VM401 scope).
4. **Token-scope decision — DEFERRED, not requested now** (per Lee 2026-12-05): the etcd script's `backup_token()` copies + hashes `/var/lib/rancher/k3s/server/token`; the script also prunes local snapshots and deletes rolling artifacts beyond 3. This is recorded as a scope conflict (`TASK0-STORAGE-RECOVERY-PREP.md` §8.4) but **no approval is being asked for at this step.** Lee will decide (run as-is vs. exclude the token step) after reviewing the read-only results.
5. **Optional explain run**: authorize or defer. If authorized, confirm the runtime budget and output filename.
6. **Review the 24 changed files and decide on commit** — working tree is left uncommitted and reviewable; no commits or pushes made.
7. **Rule 4 — ✅ RESOLVED 2026-12-06 (Lee):** R4a "Re-derive, don't recall" adopted; "Scope claims to evidence" preserved as separate operating principle H-7 (`APPLIED-LEARNINGS.md` R4/H-7; DECISIONS D-027-1).

## What's ready to run on the go (no further input needed)
- **Task 0 preparation**: recovery checklist, backup coverage matrix, scoped execution proposal, and script-analysis corrections (offline, complete).
- **Work queue Tasks 1–12**: documentation, evidence ledger, report analysis, capture runbook, model evaluation pack, RBAC review, cleanup inventory, Headlamp design, portfolio case study (offline, complete).
- **Evidence preservation**: **DONE** — report in 3 locations, SHA-256 verified.
- **Headlamp plan**: ready in `docs/ai/KUBERNETES-CAPABILITIES-EVALUATION.md`; starts after K8sGPT closure.

## Open PRs
- None. G2 documentation repair merged as PR #82; current main is the source of truth.

## Big picture
- **G1:** DONE ✅ · **G2:** DONE ✅ · **G3:** DONE ✅ · **CI for k3s_app_backup:** DONE ✅ · **Hermes↔LM Studio:** RESOLVED ✅ · **K8sGPT basic:** DONE ✅ (explain pending) · **K8sGPT report:** PRESERVED ✅ (LIVE, 4 copies incl. byte-identical repo copy) · **Work queue 0–12 (offline):** DONE ✅ (2026-12-04) · **Unraid:** RUNNING (DOC, Dec 3) · **P-6:** RESOLVED — Route B (2026-12-05) · **Unraid-side backup artifact validation:** COMPLETE ✅ (2026-12-05) · **Node-side checks (A7–A11):** COMPLETE ✅ (2026-12-06; Host A complete for checked scope — etcd PASS, app NOT DEPLOYED/FAIL) · **VM/PBS:** BLOCKED pending access · **Token decision:** DEFERRED (not requested) · **Capabilities:** PLAN READY · **Publish:** last.
## Recovery priority added 2026-12-18

Identify the reported failed restore target. Prove [full recovery](WORKSTATION-RECOVERY.md) on an isolated target before claiming success. Preserve the original data and existing schedule.

Next workstation task — prove the first backup check with corrupt, missing and stale synthetic archives. Confirm alert thresholds before enabling.

Start with the [read-only Hermes assignment](LOCAL-AI-HANDOFF.md) before implementing the backup check.
