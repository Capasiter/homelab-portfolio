# Engineering notes and model evaluations

Start with the [portfolio](../../README.md) for the systems under test or the [operating model](../operating-model.md) for how changes are reviewed.

## Experiments

| Question | Evidence |
| --- | --- |
| Can model-generated rules distinguish incidents from healthy controls? | [Replay eight frozen rules](../../labs/diagnostics/README.md) |
| Did the reviewer find real bugs? | [Four proposed defects checked against the code](local-ai-code-review-evaluation-2026-12-10.md) |
| What happened when a model interpreted cluster output? | [K8sGPT findings and operator review](k8sgpt-local-model-evaluation-2026-12-10.md) |
| Can an unattended audit stay grounded in the right revision? | [Twelve tasks and their adjudication](local-ai-overnight-audit-evaluation-2026-12-11.md) |
| What did a workstation backup recover? | [Encrypted archive check](OMARCHY-WORKSTATION.md#encrypted-backup-check) |

## Working records

Read [session state](SESSION_STATE.md), [open work](MORNING-QUEUE.md) and [access boundaries](ACCESS.md) before a task. The [project guide](PROJECT_GUIDE.md), [decision log](DECISIONS.md), [design notes](WHY.md) and [storage recovery plan](STORAGE-RECOVERY-PLAN.md) explain earlier choices. The [handoff](HANDOFF.md) and [original AI roadmap](ROADMAP.md) preserve historical plans. Use the [current roadmap](../roadmap.md) to identify unfinished tests.

## Evidence labels

| Label | Meaning |
|---|---|
| `LIVE` | A command was run against the live system. Must include the exact command, its output, and its exit code. |
| `CI` | A merged green PR on `origin/main` (cite the PR number). |
| `DOC` | Stated in a repository file; not re-run this session. |
| `INFER` | Derived from other evidence; state the basis of the inference. |

A "pass" without a command + output + exit code is not a pass. Code review or editor lint alone does not
prove a test or parser passed.

## Working routine

1. **Read the notes.** This index → `SESSION_STATE.md` → `MORNING-QUEUE.md` (what’s next / blocked / needed) → the task-specific document above.
2. **Verify claims against source.** Treat README claims as historical evidence (`DOC`). Confirm anything
   you rely on by reading the cited file or evidence artifact in this session. Never infer live system
   state from documentation or fixtures.
3. **Do one bounded task.** Make the smallest change that accomplishes the stated task. Do not run
   live-infrastructure commands, commit, or push without explicit permission.
4. **Verify.** Re-read changed files; confirm the result is grounded in repository content, not assumed.
5. **Update `SESSION_STATE.md` + `MORNING-QUEUE.md`.** Record what changed, what was verified, what’s
   blocked, and the decisions needed. Keep the queue to the 2–3 things Lee must answer (D-026-6).

## Operational safeguards

- Read-only on live infrastructure unless Lee explicitly authorizes the specific change.
- Credentials never leave the keyboard: Lee types passwords/passphrases at the prompt; the agent stops
  and names the prompt that is waiting.
- The real K3s token is never read, printed, hashed, or copied — checked for presence + regular-file + 0600 only.
- No commit / push / merge / reset / delete of unrelated work without Lee's explicit go.
- Keep notification URLs private. Live routing changes and a single test notification require explicit approval.
