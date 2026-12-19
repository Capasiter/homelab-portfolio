# AI Roadmap — homelab-portfolio

> **Updated 2026-12-19.** The original planning steps below retain their historical context. See [session state](SESSION_STATE.md) for recorded results and [the working queue](MORNING-QUEUE.md) for next actions.

> **Original publication target:** after 2027-01-01. Mark a step complete only with recorded results or a merged PR and passing checks. A successful offline test establishes only what that test covers.

## Phase 0 — Original checkout plan (historical)
*Unblocks speed; no live-infra changes.*

| # | Step | Done = evidence |
|---|---|---|
| 0.1 | Reconcile the 5 `docs/ai/` docs with the existing Linux `INDEX/HANDOFF/PROJECT_GUIDE/STORAGE-RECOVERY-PLAN` (one brain) | ✅ **DONE 2026-10-25** — merged set staged at `Z:\AI-Assistant\handoffs\ai-brain-final\`; awaiting install + Lee's approval |
| 0.2 | Choose canonical checkout; bring it to `origin/main` `83818c1`; import Linux-only untracked files | `git status` clean-ish; `docs/ai/` + `.continue/agents/` present in the working copy |
| 0.3 | Add Continue agents + one-line rule; verify Continue loads the brain | A Continue session reads `SESSION_STATE.md` before acting (Lee confirms) |
| 0.4 | Decide junk file `scripts/def add_numbers(a, b):.py` + `scripts/__pycache__/` (delete / gitignore) | `git status` shows no junk; Lee approved each removal |

## Phase 1 — Original documentation checklist (historical)
*Lowest risk, highest credibility gain. No live-infra changes.*

| # | Step | Done = evidence |
|---|---|---|
| 1.1 | Update the article draft: etcd set **now proven** (A1), timer **now confirmed** (E1) | Article no longer says "I have not seen it live"; cites A1/E1 dates + evidence |
| 1.2 | Confirm the README/CHANGELOG labels are accurate to main `83818c1` | README "done/in-progress" lines match the evidence table in `SESSION_STATE.md` §3–4 |
| 1.3 | Retire the stale `kb/argocd-inspection` (pre-install) into the new brain or archive it | No doc still says Argo CD is "pre-install" while it is deployed |
| 1.4 | Commit narrative fixes to a branch → PR → (Lee's OK) merge | Merged PR with green CI; `origin/main` advances |

## Phase 2 — Alert delivery: "monitoring with teeth" (G1)
The [alert delivery test](../../kubernetes/observability/README.md#alert-delivery-ntfy) confirmed external ntfy delivery. This was a single delivery path. Any repeat notification needs separate approval.

## Phase 3 — Isolated single-node etcd restore drill (G2) — ✅ Complete 2026-11-26
*Completed in isolated Proxmox VM 404 with K3s v1.36.5+k3s1.*

| # | Step | Done = evidence |
|---|---|---|
| 3.1 | Root-cause the `v1.36.2+k3s1` reset-path panic (read-only diagnosis first) | ✅ Diagnosis and fixed K3s version identified |
| 3.2 | Build a repeatable restore drill in an **isolated** environment (not the live cluster) | ✅ VM 404 runbook and staging path |
| 3.3 | Run the drill end-to-end; capture before/after `get nodes` + `sha256sum -c` | ✅ Snapshot integrity OK; restored node Ready |
| 3.4 | Document the drill as a portfolio artifact | ✅ docs/etcd-restore-g2-evidence-2026-11-26.md |

## Phase 4 — PVC full-volume backup + restore (G3)
The [December 10 restore drill](../../kubernetes/storage-demo/README.md#full-volume-restore-to-a-fresh-pvc-2026-12-10-cst) recovered both files into a fresh PVC. The verification pod checked SHA-256, UID, GID and mode. The [restore verifier](../application-restore-verifier.md) also has synthetic regression tests.

The first unattended backup completed December 11. The source and archive share one physical Unraid system. These results establish recovery from an available archive. Unraid host loss and cross-node rescheduling remain untested.

| Step | Status |
|---|---|
| 4.1 Storage design | Implemented for the storage-demo NFS export |
| 4.2 Backup and restore | Documented in the [storage demo](../../kubernetes/storage-demo/README.md) |
| 4.3 Content validation | Hash and metadata comparisons passed. No separate bytewise cmp result claimed. |
| 4.4 Publication | Repository evidence available. External publication remains subject to review. |

## Phase 5 — Polish + publish (after Phases 1–4 are reflected)
| # | Step | Done = evidence |
|---|---|---|
| 5.1 | Consistency audit: every public claim maps to an evidence label | An audit table with no "unverified" claims left |
| 5.2 | Finalize the article + LinkedIn + Medium posts (when Lee is ready) | Lee approves the text; published |

---

## Phase 6 — Local assistance under human control (the agents roadmap)
*Source: `README.md` on main — “Local assistance, kept under human control” + “Kubernetes capabilities to evaluate” (Lee’s own roadmap text, 2026-10-26). This is an **evaluation** lane: nothing in it is “done” until its evidence bar is met.*

**Hard rule (Lee, verbatim from README):** Agents should gather evidence and prepare suggestions. Lee reviews the findings and code diff; changes go through a pull request and repository checks. No agent should make autonomous live infrastructure changes.

| # | Step | Done = evidence |
|---|---|---|
| 6.1 | Desktop model server: start with **one active model** (LM Studio; 2× RTX 3060 12 GB, 64 GB installed RAM, approximately 62 GiB usable on 2026-12-19); queue jobs; measure fit/speed/context/tool use before adding concurrency | Baseline recorded: model, task, tokens/sec, context used, pass/fail |
| 6.2 | Dedicated Linux agent VM **outside** K3s (same Proxmox host — documented, not host-level redundancy) | VM provisioned via the repo’s OpenTofu; the shared-host limit stated in its docs |
| 6.3 | Evaluate **Hermes**: recurring health/capacity reports, backup-freshness checks, incident triage — scoped read-only tools | A sample report generated from read-only data; Lee reviews it |
| 6.4 | Evaluate **Continue/OpenCode**: preparing Ansible/OpenTofu/K8s changes on a separate branch | A prepared change exists on a branch; Lee reviews the diff; no autonomous merge |
| 6.5 | Evaluate **K8sGPT** with a supported local-model connection under read-only controls | ⚠ [December 10 evaluation](k8sgpt-local-model-evaluation-2026-12-10.md) used Ollama on VM405. Initial diagnosis produced unsafe advice without a captured exit code; repeat scan exited 0 with no findings. A controlled diagnostic finding is still needed to meet the evidence bar |
| 6.6 | **Prime Agent** — optional comparison on one longer investigation | A side-by-side note recorded |
| 6.7 | Kubernetes capabilities: **Headlamp, Loki, cert-manager, NetworkPolicies** — each needs a deployment plan, access boundaries, and validation before being described as operational | ✅ Evaluation plan in `docs/ai/KUBERNETES-CAPABILITIES-EVALUATION.md`; per-capability validation remains pending |
| 6.8 | Evaluate local-model code review on one bounded staged diff under human control | ✅ PR #91 review recorded in `docs/ai/local-ai-code-review-evaluation-2026-12-10.md`; 0/4 claimed bugs confirmed, one additional regression fixture added |

## Original sequencing rationale (historical)
1. **Brain + clean checkout first** — it makes every later step faster and stops the context-loss that caused the mess.
2. **Narrative next** — it's the cheapest credibility win and is safe (no infra changes).
3. **Alert delivery before the restore drills** — it's small, high-signal ("monitoring with teeth"), and unblocks the teaching layer.
4. **etcd restore before PVC full-volume** — restore is the #1 SRE question and the smaller build; PVC full-volume is the largest and benefits from the restore discipline.
5. **Publish last** — so the public story is fully backed by evidence.
6. **Agents are an evaluation lane (Phase 6)**, not a build commitment — Lee’s local-assistance roadmap (README) is tracked with per-step evidence bars, runs in parallel, and must never be described as operational until validated; it never outranks G1–G3.

## Explicitly out of scope (until Lee says otherwise)
- Argo CD auto-sync + pruning (G4) — parked; do it after the above if time allows.
- PVC cross-node rescheduling test — parked (it is Check 3 in `STORAGE-RECOVERY-PLAN.md`).
- Any ntfy/Alertmanager change before Lee's URL + one-test approval.
- Any live-infra write without explicit authorization.
