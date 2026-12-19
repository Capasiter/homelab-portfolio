# AI Decision Log — homelab-portfolio

> **Purpose:** the running record of *decisions and their rationale*, so no AI re-litigates a
> settled point and no future reader wonders *why* we did it this way. Newest first.
>
> **Last updated:** 2026-12-06 (America/Chicago) — P-6 resolved as Route B (D-026-8, Lee); Unraid-side backup artifact validation complete (2026-12-05); **VM401 node-side checks complete (2026-12-06): Host A COMPLETE for the checked backup scope — etcd PASS; app/PVC recurring NOT DEPLOYED on VM401 (FAIL, VM401 scope); Host C/VM-PBS remains BLOCKED** (D-027-2/3). K8sGPT evidence preserved in-repo under "reviewed" naming (D-027-4). Rule 4 adopted as R4a (D-027-1, L-015).
> **Status:** FINAL shared brain; current operational state is in `SESSION_STATE.md` and `MORNING-QUEUE.md`.

**Format per entry:** `Date — Decision — Rationale — Alternatives rejected — Revisit when?`

---

## 2026-12-06

### D-027-1 — Rule 4 adopted: R4a "Re-derive, don't recall" (Lee, 2026-12-06)
- **Decision:** Rule 4 = R4a, "Re-derive, don't recall": repository state (counts, statuses, completion claims) is re-derived from source at the start of every session and never inherited from a handoff or prior report. The alternative candidate R4b "Scope claims to evidence" is preserved as a separate operating principle (APPLIED-LEARNINGS H-7), not discarded. Blocker-status vocabulary reconciled the same day: Host A (k3s-server-01) = PENDING USER EXECUTION (VM401 console route identified); Host C (Proxmox/PBS) = BLOCKED / PENDING ACCESS (recorded as L-015).
- **Rationale:** R4a directly addresses the demonstrated failure (L-001: handoff counts reused — "THIS WAS A WASTE OF TIME"). "Scope claims to evidence" is a distinct discipline; keeping both avoids collapsing two lessons into one rule.
- **Rejected:** R4b as Rule 4 (evidence-scoping discipline is already covered by the D-025-2 evidence labels); leaving the register gap open.
- **Revisit when:** Lee renumbers or adds rules; enforcement via CK-1/CK-2.

### D-027-2 — etcd scheduled-backup category closed: PASS (Lee-executed VM401 checks, 2026-12-06)
- **Decision:** The etcd snapshot backup category is recorded PASS for the checked scope on 2026-12-06: timer loaded/enabled/active; last trigger Sun 2026-12-06 03:17:23 CST; service exit 0/SUCCESS; live NFSv3 mount from 192.168.0.102:/mnt/user/k3s-backups; persistent /etc/fstab systemd-automount; Dec 6 snapshot 1796548644 checksum OK; exactly 3 rolling ZIPs (retention-3 verified). Unknown-config-flag warnings recorded without treating them as backup failure. Host A is complete for the checked backup scope.
- **Rationale:** R1 done-means-proven — each acceptance element has command/output/exit-code evidence or Lee-executed observation (`TASK0-STORAGE-RECOVERY-PREP.md` §8.7). The VM401 route resolves node-side checks only; it does not resolve Unraid array internals or Proxmox/PBS.
- **Rejected:** extending the PASS to the application/PVC or VM/PBS categories (H-2/H-7: one route never unlocks everything).
- **Revisit when:** production failover, multi-node rejoin, or restore-from-snapshot drills are separately scoped.

### D-027-3 — Application/PVC recurring backup labeled NOT DEPLOYED / FAIL (VM401 scope, 2026-12-06)
- **Decision:** Recurring application/PVC backup readiness on VM401 is recorded **NOT DEPLOYED / FAIL** for recurring-backup readiness: no service, timer, executable, scheduler reference, NFS mount, or fstab entry was found in checked locations; `/mnt/k3s-app-data` resolves to VM401 root ext4. Historical Nov 6 artifact existence/integrity remains PASS. The conclusion is scoped to VM401 + checked locations (H-7); no claim that every possible external automation system was disproved.
- **Rationale:** Lee's 2026-12-06 instruction: label it NOT DEPLOYED / FAIL for recurring-backup readiness, not UNKNOWN — the node-side evidence is now definitive for VM401.
- **Rejected:** continuing to label the category UNKNOWN (superseded by the 2026-12-06 node-side checks); silently deploying the role (would be an infrastructure change requiring separate approval).
- **Revisit when:** Lee approves deploying the repository's `k3s_app_backup` role — a separate, explicitly approved implementation task requiring NFS mount decisions for `/mnt/k3s-app-data` first.

### D-027-4 — K8sGPT evidence naming "reviewed" + in-repository preservation (Lee, 2026-12-06)
- **Decision:** The preserved K8sGPT report is named `k8sgpt-analysis-reviewed-20261203.json` (not "sanitized") and stored in `docs/ai/evidence/` with a provenance record. The copy is byte-identical to the source (SHA-256 `452b7e61…` verified equal + `cmp`); no transformation was applied, so raw and artifact hashes are necessarily equal — stated honestly in the provenance rather than implying a redaction that did not occur.
- **Rationale:** "Sanitized" would have implied redaction work that was never performed; "reviewed" describes what actually happened (Lee approved the naming). A content scan found no secret material (0 hits across PEM/JWT/kubeconfig-secret/credential patterns; the 39 Unmasked/Masked pairs are K8sGPT false positives on resource names).
- **Rejected:** keeping the "sanitized" name without disclosure; committing a raw report while claiming a different hash for it.
- **Revisit when:** a future report is actually transformed — then the sanitized/raw distinction becomes real and must be recorded with both hashes.

## 2026-12-05

### D-026-8 — P-6 resolved: Route B for Task 0 Unraid checks (Lee, 2026-12-05)
- **Decision:** Route B — Lee SSHes to Unraid himself (`root@192.168.0.102`, password typed at his keyboard, never in chat) and runs the §8 read-only checks; the agent records each command/output/exit-code as LIVE evidence. No key installation, no access-policy change, no persistent agent access.
- **Rationale:** Route B unblocked the core Task 0 artifact verification immediately with zero access-policy change. Executed 2026-12-05: **Unraid-side backup artifact validation complete** — etcd artifact freshness/retention/integrity PASS; app artifact existence/integrity PASS, freshness/cadence UNKNOWN pending node-side timer evidence (superseded 2026-12-06 by the VM401 node-side checks → D-027-3); VM/PBS BLOCKED pending Proxmox access; array/SMART user-observed UI evidence.
- **Rejected:** Route A (adding the Windows `id_rsa.pub` to Unraid authorized_keys) — grants persistent agent access; not needed for the artifact verification.
- **Revisit when:** node-side checks (A7–A11) or PBS checks require a route that Route B cannot provide; or Lee prefers Route A for unattended sessions.

## 2026-12-02

### D-026-7 — K8sGPT supervised evaluation architecture (confirmed with Lee, 2026-12-02)
- **Decision:** K8sGPT v0.4.41 runs on VM405 (`ai-inference-01`, `192.168.0.199`) targeting only the isolated VM404 restore lab (`192.168.0.182`). Inference uses Windows LM Studio (port 1235) via SSH forwarding. No automated remediation is enabled. The repository is the shared context for all AI tools. Unattended service operation and new deployments remain proposals, not confirmed decisions.
- **Rationale:** Lee's December 2 handoff confirms this architecture and the no-remediation boundary. VM405 is the dedicated agent VM outside K3s (ROADMAP 6.2). VM404 is the isolated restore environment, not production. Local inference keeps cluster diagnostics on the LAN. The basic scan completed successfully (40 problems, no execution errors); explain mode was interrupted and remains incomplete.
- **Rejected:** running K8sGPT against the production cluster (violates the no-autonomous-changes rule); using a cloud LLM (violates the local-only boundary); enabling write-capable or autonomous modes (violates the supervised-evaluation scope); treating the basic scan as a completed model explanation (the explain run was interrupted).
- **Revisit when:** Lee authorizes an explain run, a new capability evaluation, or a production diagnostic (each requires its own authorization and evidence bar).

## 2026-11-05

### D-026-6 — Standing “unattended OK” list + one morning-queue (process, agreed with Lee 2026-11-05)
- **Decision:** Adopt a standing authorization list so the agent can finish more in one pass and Lee reviews a batch, instead of ping-ponging on small confirmations. Default (Lee to confirm/adjust):
  1. **Docs-only PRs:** the agent may prepare a PR without a per-PR “go”; merge only when Lee explicitly authorizes that merge or a current standing authorization is unambiguously confirmed.
  2. **Live infra (K3s / Unraid / Proxmox / Alertmanager / firewall):** NEVER without Lee’s explicit, step-specific go. (Reaffirms D-024-2.)
  3. **Deletes / `git reset --hard` / branch deletion of Lee’s work:** NEVER without Lee’s explicit go.
  4. **Phone summaries:** keep delivering when a work block finishes.
  5. **One `MORNING-QUEUE.md`** (repo + mirrored to the phone) replaces several ad-hoc summaries: what was done, what’s blocked, the 2–3 decisions needed. Lee answers the decisions; the agent executes.
- **Rationale:** Lee (2026-11-05): *“make sure you update all the ai stuff so we can make this better for both of us… see if we can make it as streamlined as possible.”* The repository hard rule remains the safety boundary. The friction this cycle was the agent re-deriving context and Lee waiting on small confirmations. A standing list + one queue file removes both while keeping the hard safety boundary (no autonomous live-infra changes, D-025-1/D-024-2).
- **Rejected:** fully autonomous operation (violates the human-control boundary Lee set in the README); per-task “go” for docs (the ping-pong that slowed things).
- **Revisit when:** Lee tightens or loosens any item, or a tool (Hermes/Continue) needs the same list expressed in its own config.

## 2026-10-26 — 2026-10-27

### D-026-4 — Lee’s local-assistance/agents roadmap is tracked as ROADMAP Phase 6 (agent decision, built on Lee’s own text)
- **Decision:** Lee’s “Local assistance, kept under human control” + “Kubernetes capabilities to evaluate” roadmap (already in `README.md` on main; re-pasted by Lee 2026-10-26) is tracked as **ROADMAP Phase 6** — an *evaluation* lane with per-step evidence bars.
- **Rationale:** Lee: “I want to use agents… AGENTS are the future… 2 or 3 agents and a brain.” The repo already carries his roadmap in the README; the brain sequences it instead of re-inventing it. The hard boundary is kept verbatim: agents gather evidence and prepare suggestions; Lee reviews findings and diffs; changes go through PR + repo checks; **no agent makes autonomous live-infrastructure changes**.
- **Audit note (2026-10-27):** the prior session’s handoff claimed this fold-in was done; the staged `ROADMAP.md` did not contain it. Restored this session, sourced from Lee’s exact README text.
- **Rejected:** treating Phase 6 as a build/commitment phase (it is evaluation until each evidence bar is met).
- **Revisit when:** Lee re-prioritizes, or a Phase 6 step is approved as a real build (it then gets its own phase entry).

### D-026-5 — Reasoning level: MED by default; HIGH/extra-high only for hard work
- **Decision:** Keep sessions at **MED** for routine steps. Use **HIGH/extra-high** only for hard work (e.g., G2 etcd reset-path root-cause, a large reconcile).
- **Rationale:** Lee’s own practice (D-026-3): he moved back to MED after one ~19-hour HIGH session, and chose extra-high only for “do it fully correctly” overnight work. The brain keeps steps small, so HIGH is rarely needed.
- **Rejected:** permanently HIGH (too slow for routine steps); permanently LOW (accuracy risk on hard debugging).
- **Revisit when:** Lee says otherwise.

## 2026-10-25 (evening — Lee's stated preferences)

### D-026-1 — Linux checkout is the canonical working copy
- **Decision:** The **Linux checkout** (`wickedgamingserver@devops-workstation:~/projects/homelab-portfolio`) is the canonical working copy, per Lee's explicit preference (2026-10-25 evening). The agent (Bionic) reads the Windows clone and the `Z:` handoff share directly, so *reading* never needs Lee; *executing* git/SSH on the Linux box is Lee's keyboard.
- **Rationale:** Lee: *"I keep wanting to use the linux… I like Hermes… it's faster, more accurate."* His real workflow is VS Code → Linux terminal → Hermes/Continue. Canonicalizing where he actually works removes the mismatch that caused the mess.
- **Supersedes:** D-025-3 (Windows-clone recommendation).
- **Revisit when:** Lee says otherwise, or a tool truly requires Windows.

### D-026-2 — Hermes is the preferred assistant; Continue is secondary
- **Decision:** Treat **Hermes** as the primary assistant for repo work and **Continue** as secondary (its parameters are not finished). Keep both available; do not force consolidation.
- **Rationale:** Lee: *"I like Hermes more, it's faster, more accurate… better than Continue because the parameters haven't been set all the way up yet."* He is also explicit he wants to *keep* Bionic + Hermes + Continue (D-025-1).
- **Rejected:** dropping Continue (Lee wants to keep learning the tooling).
- **Revisit when:** Continue's parameters are finished and Lee re-ranks them.

### D-026-3 — Optimize for small, fast, accurate steps (not one long session)
- **Decision:** Break work into **small, bounded, verifiable steps** with a quick check-in, rather than one very long autonomous session. Keep reasoning at **MED**. The brain (these docs) is the mechanism: it externalizes state so each step starts fast instead of re-deriving context.
- **Rationale:** Lee: *"I am just looking for efficiency… and accuracy!!… now I have to break this into smaller FASTER parts… [a prompt] took like 19 hours to answer it feels like… but that was on high so putting it back on med."* Accuracy is the top priority, but he does not want needless slowness.
- **Rejected:** bigger context windows as the fix (the fix is externalized state + smaller tasks, not more tokens).
- **Revisit when:** steps are consistently too small (churn) or too large (slow) in practice.

---

## 2026-10-25

### D-025-1 — Build a shared brain in the repo, not per-tool notes
- **Decision:** Put the operational brain in `docs/ai/` inside the repo, plus small Continue agents in `.continue/agents/`, so Bionic, Hermes, and Continue all read the same state.
- **Rationale:** Switching tools kept losing context (the "mess" Lee described). A file the repo owns is the only thing every tool can read. Lee: *"we need a brain and agents."*
- **Rejected:** consolidating onto one tool (Lee explicitly wants to keep Bionic + Hermes + Continue); keeping notes in a tool-specific workspace (doesn't travel, goes stale).
- **Revisit when:** a 4th tool is added, or the brain grows past what a handful of files can hold.

### D-025-2 — Evidence labels are mandatory (LIVE / CI / DOC / INFER)
- **Decision:** Every claim in docs/reports must carry one of these labels, and a "pass" must include command + output + exit code.
- **Rationale:** This project is Lee's job portfolio; a recruiter (or interviewer) may ask for the evidence. Confident-but-unverified claims are the exact failure mode that made the article read as "half-finished."
- **Rejected:** freeform "looks good."
- **Revisit when:** never — this is a hard rule.

### D-025-3 — Windows clone as the canonical working copy (proposed)
- **Decision:** Recommend the Windows clone `C:/Users/Lee/projects/homelab-portfolio` as the working copy, brought to `origin/main` `83818c1` after importing the Linux-only untracked files.
- **Rationale:** The agent can run git there directly, removing the slow "you run / I paste" loop for repo work. Live-infra work still needs Lee either way.
- **Rejected:** keeping the Linux checkout canonical (slower agent loop; its feature branch is redundant with main).
- **Revisit when:** Lee says no, or a tool requires Linux. **Superseded 2026-10-25 (evening) by D-026-1 — Lee prefers the Linux checkout as canonical.**

### D-025-4 — Reconcile the two brain halves by merge, not rewrite (executed 2026-10-25)
- **Decision:** Keep all 4 Linux `docs/ai/` docs; mark `HANDOFF.md` historical; keep `PROJECT_GUIDE.md` and `STORAGE-RECOVERY-PLAN.md` unchanged; finalize the 5 drafted state docs; add the 3 agents alongside the existing `.continue/agents/new-config.yaml` (a Continue Ollama **model** config — not an agent, left untouched); update the rule's read-first line to point at `SESSION_STATE.md`.
- **Rationale:** The two sets overlap only in the "current-state" role. `PROJECT_GUIDE.md` and `STORAGE-RECOVERY-PLAN.md` are genuinely strong, evidence-labeled, approval-gated docs the drafts do not cover. A single current-state doc (`SESSION_STATE.md`) ends the two-brains problem without deleting Lee's untracked work.
- **Rejected:** replacing the Linux docs with the drafts (would destroy the approval-gated recovery plan and the project guide); deleting `HANDOFF.md` (Lee's untracked history); treating `new-config.yaml` as one of the 3 agents (it is a model config).
- **Revisit when:** the brain outgrows ~10 files.

---

## 2026-10-24

### D-024-1 — A1 via Unraid root SSH (not NFS)
- **Decision:** Validate the etcd set over `ssh root@192.168.0.102` instead of the documented NFS path.
- **Rationale:** The NFS export is ACL'd to `.162`, which is unreachable; SSH is the approved, working path.
- **Rejected:** NFS mount from `.159` (blocked by ACL); waiting for `.162`.
- **Revisit when:** `.162` is restored and Lee wants the NFS path re-validated.

### D-024-2 — Read-only on live infra by default
- **Decision:** No writes to K3s / Unraid / Proxmox / firewall / Alertmanager / GitHub without an explicit, specific authorization.
- **Rationale:** It's a personal homelab Lee relies on; an accidental change is far costlier than a slow session.
- **Rejected:** "just try the change."
- **Revisit when:** Lee explicitly authorizes a specific action.

### D-024-3 — ntfy as the alert receiver (chosen, not yet deployed)
- **Decision:** Use ntfy for alert delivery (G1), pending Lee's exact topic URL + approval for exactly one test.
- **Rationale:** Lightweight, no extra infra, phone-native; fits "monitoring with teeth" without a new platform.
- **Rejected:** email/Slack/other (more moving parts, not yet needed).
- **Revisit when:** Lee picks a different channel.

---

## 2026-10-23

### D-023-1 — PVC full-volume build is gated on A1
- **Decision:** Do not start the PVC backup/restore build until the Unraid etcd set is proven complete and valid.
- **Rationale:** A1 is the prerequisite that proves the backup tier we're designing against actually exists. **Gate cleared by A1 PASS (2026-10-23).** Build still awaits Lee's "go."
- **Rejected:** building on the documented-only assumption.
- **Revisit when:** Lee says go.

### D-023-2 — Keep the token out of every artifact
- **Decision:** The real K3s token is checked for *presence + regular-file + 0600* only; never opened, hashed, printed, or copied.
- **Rationale:** A portfolio is public; a leaked token is a real incident and a disqualifying detail.
- **Rejected:** "just hash it to prove it exists" (the sidecar already proves integrity).
- **Revisit when:** never.

---

## Pending (Lee's call — not decided)

| ID | Decision | Blocking |
|---|---|---|
| P-1 | ✅ **Linux is canonical** (Lee's preference, D-026-1, 2026-10-25 evening) — remaining: his go to install the brain there and open the PR | Lee's OK to install |
| P-2 | PR #62 (README refresh, doc-only) — merge or leave open | Lee's OK |
| P-3 | PVC full-volume build — go | Lee's OK |
| P-4 | ntfy topic URL + one-test approval — **parked 2026-10-27: no topic URL has been supplied; no ntfy/Alertmanager change may be made before he does** | Lee's input + approval |
| P-5 | Publish article / LinkedIn / Medium — when | After G1–G3 reflected |
| P-6 | ✅ **RESOLVED 2026-12-05: Route B** (D-026-8) — Lee runs the Unraid checks himself; agent records evidence. Unraid-side backup artifact validation complete. Remaining Task 0 scope: node-side A7–A11 (bastion/console route) and VM/PBS (Proxmox access). | Resolved |
