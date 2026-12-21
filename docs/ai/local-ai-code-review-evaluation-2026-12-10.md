# Local AI code-review evaluation — 2026-12-10

## Task

- `DOC` Hermes reviewed the staged application restore verifier that became PR #91.
- `DOC` The review was advisory and read-only. Lee and the primary assistant adjudicated every finding before changing the test suite.

## Recorded run

| Field | Value |
|---|---|
| Model | `qwen3.5-9b` through LM Studio |
| Interface | Hermes Agent CLI |
| Review duration | 1 minute 5 seconds |
| Files read | 3 |
| Commands run | 1 (`git diff --staged`) |
| Findings labeled definite bugs | 4 |
| Confirmed bugs | 0 |

## Human adjudication

| AI finding | Result | Evidence |
|---|---|---|
| `rglob("*")` could miss a directory symlink | Not confirmed | An unexpected-directory-symlink fixture was added under the restored target. The verifier rejected it with exit code 1. |
| GNU SHA-256 escaping was incorrect for a backslash followed by a newline | Not confirmed | The existing fixture creates a filename containing both characters. GNU `sha256sum` generates the manifest, and the matching-restore case passes. |
| Missing and extra directories were untested | Outside the declared scope | The verifier documentation limits validation to regular-file content and metadata. Directory metadata remains an explicit limitation. |
| UID and GID values needed arbitrary range checks | Not confirmed | The declared contract requires exact equality with the archive metadata. A separate acceptable-range policy was not part of the verifier. |

## Outcome

- `CI` PR #91 passed GitHub Actions and merged on 2026-12-10 CST.
- `CI` The merged fixture suite covers eight outcomes, including the new unexpected-directory-symlink regression case.
- `INFER` The review improved regression coverage even though none of its four claimed bugs was confirmed.

## Limits

- `DOC` This is one model on one bounded code-review task. It is not a general benchmark.
- `DOC` The model produced useful questions but overstated their severity.
- `DOC` No AI tool changed live infrastructure or merged code autonomously.
- `INFER` Human review remains required before acting on local-model findings.
