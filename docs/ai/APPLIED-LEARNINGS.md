# Applied Learnings — rule register + enforcement map

> **Purpose.** Lee, 2026-12-06: *"can we add an applied learning file… turn this into an actual check that
> fails if this ever happens again?"* This file is the register of operating rules and every correction this
> project has actually made. Each learning maps to an automated check (`CK-n`, implemented in
> `scripts/applied-learning-checks.py`) or to an explicitly documented HUMAN rule. A rule counts as
> "in place" only when its check exists and has been run — or when it is deliberately a HUMAN rule
> (done means proven, Rule 1, applied to the process itself).
>
> **Run the enforcement:** `python scripts/applied-learning-checks.py` from the repo root. Exit 0 = all
> checks pass. Check output is the evidence; this file is the contract.
>
> **Format contract (enforced by CK-1):** rules are `### R<n>` headings; HUMAN rules are list items of the
> form `- **H-<n>:** …`; learnings are `### L-<nnn>` headings, each containing a line with
> `**Enforcement:**`. Do not restructure these sections without updating CK-1 expectations.

---

## 1. Rules (Lee, 2026-12-06)

Lee's own numbering is preserved: he stated rules 1, 2, 3, and 5, and supplied Rule 4 on 2026-12-06
(R4a "Re-derive, don't recall"; recorded as `### R4` below). The alternative candidate R4b "Scope claims
to evidence" is preserved as a separate operating principle (H-7), not discarded.

### R1 — Done means proven
Nothing is complete without captured evidence: the exact command, its output, and its exit code (or, for
UI observations, an explicit "user-observed" label). An active timer, an online server, a running pod, or a
successful service exit is not proof of a backup, a mount, or health. Related repo principles: `WHY.md` A1,
evidence labels per `DECISIONS.md` D-025-2 and `INDEX.md` §2.

### R2 — Use it like a real person
Verify systems through the workflow a real operator would use: restore the artifact and read the data back,
consume the backup, exercise the access path — not just inspect configuration or list files. A backup that
has never been restored is a hope, not a capability (`WHY.md` B2).

### R3 — Guard one-way doors
Irreversible actions — deletes, retention pruning, token copy/hash, `git push`, restores-to-original,
storage reconfiguration, access-policy changes — require explicit, scoped human approval. Never automated,
never bundled into a broader authorization ("Unraid is back" does not authorize pruning or token handling).
Related: `WHY.md` A2, `DECISIONS.md` D-024-2 / D-026-6.

### R4 — Re-derive, don't recall
Repository state is re-derived from source at the start of every session — `git status`/`git diff`/`git log`,
greps, and check runs — never recalled from a handoff, an earlier report, or memory. Counts, statuses, and
completion claims are measured, not inherited. (Origin: L-001, "THIS WAS A WASTE OF TIME"; adopted by Lee
2026-12-06. Enforcement: CK-2. Related preserved principle: H-7 "Scope claims to evidence".)

### R5 — Every correction becomes a check
Every correction recorded in this register maps to an automated check (`CK-n`) or to a documented HUMAN
rule. Unenforced lessons decay: a learning with no enforcement mapping is a gap, and CK-1 fails if the
register and the check script drift apart (dangling or orphaned mappings).

---

## 2. HUMAN rules (documented, deliberately not automated)

- **H-1:** Behavior/layout claims about scripts must cite the script file and function before the claim is written down (origin: L-002).
- **H-2:** Track blockers per host and per backup category; one route never unlocks everything (origin: L-006).
- **H-3:** Evidence must match the claim — proxies are not substitutes (timer≠success, pod-running≠no hung I/O, export entry≠working mount) (origin: L-012).
- **H-4:** Verify host/VM identity (name + IP) before any cluster-facing work; discrepancies are resolved, not assumed away (origin: L-011).
- **H-5:** Mark unknowns as "unknown / verify first"; never guess a path, context, address, or unit name (origin: L-005).
- **H-6:** Native Google Docs/Sheets/Slides cannot be edited in place via the Drive connector (`replace_file_content` rejects native Google documents); sync them via dated companion uploads or Lee's manual paste (origin: L-014).
- **H-7:** Scope claims to evidence — every current-state claim names its evidence source and stays inside its demonstrated scope; a broader conclusion never rides on narrower proof (origin: L-015; the R4b candidate text, preserved as a separate operating principle by Lee 2026-12-06).
- **H-8:** Treat model review findings as hypotheses. Verify each alleged defect against the exact diff, current source, and test behavior; separate a false rationale from any useful suggestion before accepting or rejecting it (origin: L-019).
- **H-9:** Never back up Unraid or data stored on it. Unraid may be a destination for approved backups of other systems; do not plan Unraid-to-desktop or other copies of Unraid-hosted data (origin: L-020; D-026-8).
- **H-10:** A baseline that records expected state (audit manifest, expected porcelain set) is a derived snapshot, not a remembered constant. Re-derive it from the live state it baselines after any intentional change to that state; never compare a post-change working tree against a pre-change baseline (origin: L-021).

---

## 3. Enforcement map (what each automated check guards)

| Check | What it enforces | Origin |
|---|---|---|
| CK-1 | Register integrity: every learning has an enforcement mapping; every `CK-n`/`H-n`/`R<n>` reference resolves; no orphan checks or rules | R5 |
| CK-2 | `MORNING-QUEUE.md` directs operators to derive current worktree state with `git status --short --branch` and rejects stored transient counts | L-001, L-018, R1, R4 |
| CK-3 | Secret scan of docs/scripts: no private keys, JWTs, kubeconfig secret data, or credential-looking assignments | L-004, R3 |
| CK-4 | Relative markdown links across the repo resolve to real files | L-013 |
| CK-5 | No stale current-state outage wording ("Unraid is offline" etc.) in current-state files; historical notes exempt only with a dated/historical marker on the line | L-007 |
| CK-6 | One-way-door guard: destructive commands in `scripts/` require guard context (`ONE-WAY-DOOR` / `GUARD:` marker within 10 lines) | L-003, R3 |

Note: CK-6 scans `scripts/` only. Infrastructure scripts under `ansible/` (e.g. the retention-pruning
`k3s-backup.sh`) are governed by the live-change approval rules (D-024-2), not by comment guards.
`scripts/applied-learning-checks.py` is itself scanned by CK-3/CK-6; its detection patterns are written so
they do not self-match (see L-005: verify, don't assume — this is checked by running the script).

---

## 4. Learning register

### L-001 — Handoff numbers reused instead of repository state checked
- **Date:** 2026-12-05.
- **What happened:** A session reported "all offline work validated" and carried file counts from the handoff (13 modified + 3 new in one section, 13 + 6 in another) without re-running `git status`. Lee: "THIS WAS A WASTE OF TIME."
- **Correction:** Re-derive repository state from Git every session; never reuse counts or completion claims from a handoff. The declared counts in `MORNING-QUEUE.md` must always match reality.
- **Enforcement:** CK-2, R1.

### L-002 — Script behavior described from memory, not source
- **Date:** 2026-12-03.
- **What happened:** Task 0 preparation described an etcd artifact layout (timestamp directories with `.db` + `meta.json`) that `k3s-backup.sh` does not produce; the real script writes flat `.zip` + `.sha256` files into a `rolling/` directory.
- **Correction:** Behavior and layout claims cite the script file and function before being written down; the prep document was corrected against the actual scripts.
- **Enforcement:** H-1, R1.

### L-003 — "Execution does not delete/prune" was false
- **Date:** 2026-12-03.
- **What happened:** The preparation claimed backup execution would not delete anything. Both scripts implement rolling retention (default 3), and the etcd script also prunes local K3s snapshots.
- **Correction:** Retention deletion is a one-way door. Its effects were surfaced for explicit approval before any run (TASK0 §8.4); no job was run under a false premise.
- **Enforcement:** CK-6, R3.

### L-004 — Token-handling scope conflict found late
- **Date:** 2026-12-03.
- **What happened:** The etcd script's `backup_token()` copies and hashes the real K3s token, conflicting with the standing prohibition on agent-initiated token reading. The conflict was only found when the scripts were finally read.
- **Correction:** Scope conflicts are surfaced before execution, never discovered mid-run; the token decision stays deferred until Lee decides (recorded in TASK0 §8.4, not requested). Secret hygiene is machine-checked so no artifact accumulates credential material.
- **Enforcement:** CK-3, R3.

### L-005 — Guessed facts instead of marking unknowns
- **Date:** 2026-12-05.
- **What happened:** Draft checklists guessed a kubeconfig context name, assumed one `findmnt` invocation would verify two mounts, carried a wrong Proxmox address (192.202), and assumed Unraid uses an `nfs-kernel-server` unit.
- **Correction:** Unknowns are written as "unknown / verify first" and resolved from source or from Lee, never assumed. (This file's own format claims are verified by running CK-1..CK-6, not by inspection.)
- **Enforcement:** H-5, R1.

### L-006 — "The only blocker" overclaim
- **Date:** 2026-12-05.
- **What happened:** A single access route was described as "the only blocker" for the whole milestone. In fact one route unlocks only some hosts and some backup categories (a K3s node route would not verify Unraid array health or Proxmox/PBS).
- **Correction:** Blockers are tracked per host and per category; each category closes only on its own evidence.
- **Enforcement:** H-2.

### L-007 — Stale outage wording survived recovery
- **Date:** 2026-12-05.
- **What happened:** After Unraid came back (DOC — Lee, Dec 3), "Unraid is offline"-style wording persisted in pasted handoff copies as current state.
- **Correction:** Current-state files are kept free of stale outage wording; historical outage notes remain only as dated incident history. Machine-checked so the drift cannot recur silently.
- **Enforcement:** CK-5.

### L-008 — Artifact verification conflated with content verification
- **Date:** 2026-12-03.
- **What happened:** `manifest.sha256` describes paths *inside* the app archive; checking it against an arbitrary working directory or the changing live source would be meaningless.
- **Correction:** `artifact.sha256` is verified against the archive; `manifest.sha256` is verified only against an isolated extraction. Recovery claims require an actual restore/consumption step.
- **Enforcement:** R2.

### L-009 — "Timer active / server online" treated as backup success
- **Date:** 2026-12-05 (recurring theme across the outage period).
- **What happened:** An active timer and an online server were repeatedly offered as evidence that backups work.
- **Correction:** Only artifact existence, timestamps against the approved 26-hour freshness threshold, and integrity checks count. An active timer is not a backup pass.
- **Enforcement:** R1.

### L-010 — Shared failure domain recorded honestly
- **Date:** 2026-12-05.
- **What happened:** Backup artifacts and primary data live on the same physical Unraid host; loss of that host loses both.
- **Correction:** Recorded as a standing risk, not hidden by backup success; off-site backup remains a roadmap item and is never claimed as done.
- **Enforcement:** H-3 (risk labeled as such), R3 (off-site work requires its own authorization).

### L-011 — VM identity discrepancy (VM404 vs VM405)
- **Date:** 2026-12-05.
- **What happened:** G2's isolated restore drill used VM404 (192.168.0.182) while handoff text also references VM405 (192.168.0.199) for K8sGPT. Both are real, distinct hosts; conflating them would misattribute evidence.
- **Correction:** Host identity (name + IP) is verified before cluster-facing work; neither VM is changed to resolve the confusion.
- **Enforcement:** H-4.

### L-012 — Proxy observations treated as the claim
- **Date:** 2026-12-05.
- **What happened:** A running pod was offered as proof of no hung I/O; listing `/mnt/disk*` as proof of array health; export entries as proof of working mounts.
- **Correction:** Each claim gets the evidence that actually proves it; proxies are labeled as proxies.
- **Enforcement:** H-3, R1.

### L-013 — Cross-document inconsistency (base URL)
- **Date:** 2026-12-04 (found by Agent 16 Task-12 validation).
- **What happened:** `docs/local-ai-connection.md` carried a base URL inconsistent with the rest of the docs; found only during a dedicated validation pass.
- **Correction:** Relative-link and reference integrity is machine-checked so broken cross-references fail loudly at authoring time, not at review time.
- **Enforcement:** CK-4.

### L-014 — Drive sync assumed native Google Docs could be edited in place
- **Date:** 2026-12-06.
- **What happened:** A "sync everything" instruction included three Drive handoff documents that are native Google Docs. The Drive connector rejects content replacement for native Google documents, so in-place sync is impossible; discovering this costs a session several calls if it is not already known.
- **Correction:** Sync via dated companion `.md` uploads (pattern established 2026-12-05) or Lee's manual paste into the native Doc; never assume native Docs are editable in place, and never trash/rename Lee's native Docs without his explicit request.
- **Enforcement:** H-6.

### L-015 — Blocker-status vocabulary conflated BLOCKED with PENDING USER EXECUTION
- **Date:** 2026-12-06.
- **What happened:** The frozen-tree review stated "no contradictions found" while also reporting Host A as
  PENDING; the repository wording said "Host A (K3s nodes) and Host C (Proxmox/PBS) remain BLOCKED." Lee
  identified the contradiction: the two hosts are in different states. Host A (k3s-server-01) has a console
  route identified (VM401) — it is PENDING USER EXECUTION. Host C (Proxmox/PBS) has no verified route — it is
  BLOCKED / PENDING ACCESS.
- **Correction:** Per-host blocker status uses distinct vocabulary — BLOCKED (no route exists), PENDING ACCESS
  (route proposed but unverified), PENDING USER EXECUTION (route identified; awaiting the human's action).
  TASK0 status line and §8.5 key implication, and SESSION_STATE, are reconciled to this vocabulary.
- **Enforcement:** H-2, H-7, R1, R4 (HUMAN; per-host tracking extended by an explicit status vocabulary).

### L-016 — Evidence naming implied a transformation that was not performed
- **Date:** 2026-12-06.
- **What happened:** The planned preserved-report filename `...-sanitized-...` implied redaction work, but the copy was going to be byte-identical to the source. The name would have overstated what was done. Lee approved the "reviewed" naming instead (D-027-4).
- **Correction:** A filename is a claim: name artifacts for what actually happened ("reviewed", not "sanitized"). The provenance record states that raw and artifact hashes are necessarily equal because no transformation was applied. If a future report is actually transformed, the sanitized/raw distinction becomes real and must be recorded with both hashes.
- **Enforcement:** H-7, R1 (naming is scoped to evidence).

### L-017 — A worktree count check counted its own declaration file
- **Date:** 2026-12-20.
- **What happened:** CK-2 compared the declared modified-file count with `git status`, including
  `MORNING-QUEUE.md` itself. Editing the declaration changed the count, so the check could not remain
  stable across a commit and agents alternated between 15 and 16 modified files.
- **Correction:** CK-2 excludes its own declaration file before comparing counts. The queue declaration
  now describes the other worktree changes and remains stable while the queue is edited or committed.
- **Enforcement:** CK-2, R1, R4, R5. This count-based correction was superseded on 2026-12-24 by L-018.

### L-018 — A durable handoff stored transient worktree counts
- **Date:** 2026-12-24.
- **What happened:** `MORNING-QUEUE.md` recorded a modified/untracked count. That result became stale as the worktree changed and was not suitable as durable queue guidance.
- **Correction:** Store the command that derives current state, not its changing output. `MORNING-QUEUE.md` directs operators to `git status --short --branch`.
- **Enforcement:** CK-2, R1, R4.

### L-019 — Local model reviewers misread exact diff evidence
- **Date:** 2026-12-25.
- **What happened:** Two local models made confident claims that did not match the supplied diff and source. One treated a new test description as if it claimed prior existence and read “workflow configured” as “workflow run passed.” Another said a substring assertion would fail even though the expected trailing space was present, and missed that the helper's default interval already exercised a valid fractional value. One review still prompted a useful improvement: explicitly assert the Kubernetes request timeout.
- **Correction:** Reconstruct every review claim against the exact diff, current source and final test output. Distinguish configuration from observed execution. Reject a false diagnosis without discarding a separately verified suggestion.
- **Enforcement:** H-8, R1.

### L-020 — Backup destination was confused with a backup source
- **Date:** 2026-12-25.
- **What happened:** Older future-work notes proposed an off-system copy of Unraid-hosted data, despite Lee's explicit boundary that Unraid itself must never be backed up.
- **Correction:** Keep the direction explicit: approved other systems may write backups to Unraid, but Unraid and its stored data are never backup sources. Remove or mark superseded any plan that proposes an Unraid-to-desktop or other Unraid backup.
- **Enforcement:** H-9, R1, D-026-8.

### L-021 — A stale audit baseline made intact backups look lost
- **Date:** 2026-12-28.
- **What happened:** The recovery pipeline's porcelain-set comparison failed because the RECON-002 audit baseline (homelab-portfolio HEAD + expected dirty set) was stale relative to the intended working tree: new commits and intentional doc edits had landed since the baseline, and this register itself became a sixth dirty file during the session. This is the second occurrence of the failure mode (the first was December 25, recorded in `SESSION_STATE.md`), which is why it is promoted to a HUMAN rule. The backups were never at fault: the root cause was confirmed as the stale baseline, not corruption.
- **Correction:** The baseline is a derived snapshot, not a remembered constant. After any intentional change to homelab-portfolio's HEAD or dirty set, re-capture the baseline (the reusable updater at the session tmp path, or the procedure in `OPERATIONS.md`) before the next 00:40 CST drill, so the comparison reflects the intended state. Keep the rollback copy (`manifest.json.bak-<date>`) so the pre-change baseline stays available for comparison.
- **Enforcement:** H-10, R1, R4.

---

## 5. How to extend this register

1. When a correction happens, add an `### L-<nnn>` entry the same day: what happened, correction, and an
   `**Enforcement:**` line mapping to a `CK-n` check or an `H-n` HUMAN rule (and the rule `R<n>` it serves).
2. If no existing check covers it, either add a check to `scripts/applied-learning-checks.py` (register it
   in §3 and reference it from the learning) or document why it stays HUMAN.
3. Run `python scripts/applied-learning-checks.py`; CK-1 fails on dangling or orphaned mappings, so the
   register and the script cannot drift silently. Record the run result in `MORNING-QUEUE.md` per R1.
