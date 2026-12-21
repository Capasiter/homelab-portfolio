# Morning Queue — the single live working queue

> **Purpose:** one place for *what's done, what's blocked, and the 2–3 things Lee must answer*. Replaces ad-hoc phone summaries (D-026-6). The agent updates this at the end of every work block; Lee answers the decisions; the agent executes. Keep it short — if it's long, split the work.

> **Rule:** this is a *queue*, not a log. `SESSION_STATE.md` is the full history; this file is only the live "next" and "needed." Mirror the "Needed from Lee" section to the phone when a work block finishes.

**Last updated:** 2026-11-27 (Bionic) — isolated G2 restore drill passed; K8sGPT evaluation is next.

File counts re-derived via `git status`: **15 modified + 15 untracked = 30**, HEAD `1d12dd4`, stash intact. Token-handling approval remains deferred; no backup jobs started; no commits/pushes.

---

## Done (this stretch)
- **P-3/P-6/P-7 cleanup DONE**: gitignore already in place; storage-demo Explore row added to README; stale duplicate `docs/diagrams/future-architecture.svg` removed.
- **G1 (alert delivery) DONE (CI/LIVE)**: ntfy spam fixed, Watchdog routed to `"null"` receiver (PR #70).
- **G3 (PVC full-volume) DONE (CI/LIVE)**: build (`k3s_app_backup` role, PR #75) + first backup + Phase A non-destructive restore proof (LIVE 2026-11-06).
- **CI checks for `k3s_app_backup` DONE**: added syntax-check, role-lint, template-render steps (PR #78 merged).
- **Hermes↔LM Studio connection RESOLVED**: reverse SSH tunnel working; Hermes using `qwen/qwen3.5-9b` (non-reasoning model) for fast responses.

## Current next step
- ✅ **G2 execution complete (LIVE)**: VM 404 restored the selected snapshot, returned a Ready control-plane/etcd node, and loaded the required air-gapped images. See `docs/etcd-restore-g2-evidence-2026-11-26.md`.
- ▶️ **K8sGPT (NEXT)**: one read-only diagnosis against isolated VM 404.

## Needed from Lee (the 2–3 things)
1. **Capabilities target**: begin with a read-only Headlamp evaluation in isolated VM 404; no production-cluster writes.
2. **Review G3 evidence** in `kubernetes/storage-demo/README.md` — confirm it reads as portfolio-ready.
3. **Publish**: last, after capability evaluation evidence is captured.

## What's ready to run on the go (no further input needed)
- **G2 drill**: complete; evidence is in `docs/etcd-restore-g2-evidence-2026-11-26.md`.
- **K8sGPT**: ready — one read-only diagnosis against isolated VM 404.
- **Capabilities**: plan ready — start with Headlamp in the isolated cluster.

## Open PRs
- None. G2 documentation repair merged as PR #82; current main is the source of truth.

## Big picture
- **G1:** DONE ✅ · **G2:** DONE ✅ · **G3:** DONE ✅ · **CI for k3s_app_backup:** DONE ✅ · **Hermes↔LM Studio:** RESOLVED ✅ · **K8sGPT:** READY · **Capabilities:** PLAN READY · **Publish:** last.
