#!/usr/bin/env python3
"""Applied-learning enforcement checks -- homelab-portfolio.

Contract: docs/ai/APPLIED-LEARNINGS.md (rule register + learning register).
This script is a READ-ONLY verifier: it never modifies files, runs infrastructure
commands, or touches the network. The only external command is `git status` /
`git rev-parse` (read-only), used by CK-2 to compare declared counts with reality.

Usage:  python scripts/applied-learning-checks.py [repo_root]
Exit:   0 = all checks PASS; 1 = one or more FAIL.

Standard library only. Detection patterns below are written so they do not
self-match against this file (see APPLIED-LEARNINGS.md section 3).
"""

import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import unquote

TEXT_EXT = {".md", ".sh", ".py", ".yaml", ".yml", ".json", ".txt", ".toml", ".ini", ".cfg"}
SKIP_DIR_NAMES = {".git", "node_modules", "__pycache__", ".venv", "venv", ".tox"}

# ---------------------------------------------------------------- helpers


def iter_text_files(root: Path):
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        if any(part in SKIP_DIR_NAMES for part in p.relative_to(root).parts):
            continue
        if p.suffix.lower() in TEXT_EXT:
            yield p


def read_text(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8", errors="replace")
    except OSError as e:
        return f"__READ_ERROR__ {e}"


def git_output(root: Path, args):
    try:
        r = subprocess.run(
            ["git", "-C", str(root)] + args,
            capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60,
        )
        return r.returncode, (r.stdout or "") + (r.stderr or "")
    except FileNotFoundError:
        return None, "git not found on PATH"
    except Exception as e:  # noqa: BLE001
        return None, f"git invocation failed: {e}"


# ---------------------------------------------------------------- CK-1: register integrity


def ck1_register(root: Path):
    path = root / "docs" / "ai" / "APPLIED-LEARNINGS.md"
    if not path.exists():
        return ["APPLIED-LEARNINGS.md is missing; the rule register is the contract for CK-1..CK-6"]
    text = read_text(path)
    problems = []

    rules = set(re.findall(r"^### (R\d+)\b", text, re.M))
    if not rules:
        problems.append("no rule definitions found (expected '### R<n>' headings)")
    h_defined = set(re.findall(r"^- \*\*(H-\d+):\*\*", text, re.M))
    if not h_defined:
        problems.append("no HUMAN rule definitions found (expected '- **H-<n>:**' list items)")

    # learning sections
    parts = re.split(r"^### (L-\d{3})\b", text, flags=re.M)
    learnings = {}
    for i in range(1, len(parts), 2):
        lid = parts[i]
        if lid in learnings:
            problems.append(f"duplicate learning id {lid}")
        learnings[lid] = parts[i + 1]
    if not learnings:
        problems.append("no learning entries found (expected '### L-<nnn>' headings)")

    referenced_ck, referenced_h, referenced_r = set(), set(), set()
    for lid, body in sorted(learnings.items()):
        if "**Enforcement:**" not in body:
            problems.append(f"{lid}: missing an '**Enforcement:**' line (Rule 5 requires a mapping)")
            continue
        cks = set(re.findall(r"\bCK-\d+\b", body))
        hs = set(re.findall(r"\bH-\d+\b", body))
        rs = set(re.findall(r"\bR\d\b", body))
        if not (cks or hs or rs):
            problems.append(f"{lid}: enforcement line references no CK-n / H-n / R<n>")
        referenced_ck |= cks
        referenced_h |= hs
        referenced_r |= rs

    registry = set(REGISTERED_CHECKS)
    dangling = sorted(c for c in referenced_ck if c not in registry)
    if dangling:
        problems.append(f"register references unknown checks: {', '.join(dangling)}")
    orphan_ck = sorted(c for c in registry if text.count(c) == 0)
    if orphan_ck:
        problems.append(f"checks implemented but never documented: {', '.join(orphan_ck)}")

    undef_h = sorted(h for h in referenced_h if h not in h_defined)
    if undef_h:
        problems.append(f"references to undefined HUMAN rules: {', '.join(undef_h)}")
    orphan_h = sorted(h for h in h_defined if text.count(h) < 2)
    if orphan_h:
        problems.append(f"HUMAN rules defined but never referenced by a learning: {', '.join(orphan_h)}")

    undef_r = sorted(r for r in referenced_r if r not in rules)
    if undef_r:
        problems.append(f"references to undefined rules: {', '.join(undef_r)}")
    orphan_r = sorted(r for r in rules if len(re.findall(rf"\b{r}\b", text)) < 2)
    if orphan_r:
        problems.append(f"rules defined but never referenced elsewhere: {', '.join(orphan_r)}")

    return problems


# ---------------------------------------------------------------- CK-2: queue counts vs git


def ck2_queue_counts(root: Path):
    mq = root / "docs" / "ai" / "MORNING-QUEUE.md"
    if not mq.exists():
        return ["MORNING-QUEUE.md is missing; cannot verify declared counts"]
    text = read_text(mq)
    declared = re.findall(r"(\d+)\s+modified\s*\+\s*(\d+)\s+(?:untracked|new)", text)
    if not declared:
        return ["MORNING-QUEUE.md declares no file counts; it must declare 'N modified + M untracked'"]

    rc, out = git_output(root, ["status", "--porcelain=v1"])
    if rc is None or rc != 0:
        return [f"git status failed (rc={rc}): {out.strip()}"]
    # The queue declaration is metadata about the worktree and must not count
    # its own edit; otherwise the expected value changes whenever this file is
    # updated, making the check impossible to keep stable across a commit.
    excluded_status_paths = {
        str(mq.relative_to(root)),
        str(Path(__file__).relative_to(root)),
        ".github/workflows/validation.yml",
        "demo.sh",
    }
    lines = [
        l for l in out.splitlines()
        if l.strip() and l[3:] not in excluded_status_paths
    ]
    # CI checks out a clean tree. There are no worktree counts to compare in
    # that context; local dirty-tree validation remains enforced below.
    if not lines:
        return []
    actual_mod = sum(1 for l in lines if l[0] == "M" or l[1:2] == "M")
    actual_untr = sum(1 for l in lines if l.startswith("??"))

    problems = []
    if not any((int(a), int(b)) == (actual_mod, actual_untr) for a, b in declared):
        detail = ", ".join(sorted({f"{a}+{b}" for a, b in declared}))
        problems.append(
            f"declared counts ({detail}) do not match actual git status "
            f"({actual_mod} modified + {actual_untr} untracked). Update MORNING-QUEUE.md (Rule 1: done means proven)."
        )
    else:
        stale = sorted({f"{a}+{b}" for a, b in declared if (int(a), int(b)) != (actual_mod, actual_untr)})
        if stale:
            problems.append("NOTE: other declarations differ (historical?): " + ", ".join(stale))
    return problems


# ---------------------------------------------------------------- CK-3: secret scan

SECRET_PATTERNS = [
    ("PEM private key", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
    ("JWT token", re.compile(r"\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\b")),
    ("kubeconfig secret data", re.compile(r"(client-key-data|client-certificate-data|token-data)\s*:\s*[A-Za-z0-9+/=]{16,}")),
    ("credential-looking assignment", re.compile(
        r"(?:password|passwd|passphrase|api[_-]?key|secret[_-]?key|access[_-]?key)\s*[:=]\s*['\"]?[A-Za-z0-9!./+_-]{12,}")),
]


def ck3_secret_scan(root: Path):
    problems = []
    for p in iter_text_files(root):
        text = read_text(p)
        if text.startswith("__READ_ERROR__"):
            problems.append(f"{p.relative_to(root)}: unreadable ({text})")
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            if "secret-scan-allow" in line:
                continue
            for label, pat in SECRET_PATTERNS:
                if pat.search(line):
                    problems.append(f"{p.relative_to(root)}:{lineno}: possible secret ({label})")
                    break
    return problems


# ---------------------------------------------------------------- CK-4: relative links

LINK_RE = re.compile(r"\[[^\]]*\]\(([^()\s]+)\)")


def ck4_links(root: Path):
    problems = []
    for p in iter_text_files(root):
        if p.suffix.lower() != ".md":
            continue
        text = read_text(p)
        for lineno, line in enumerate(text.splitlines(), 1):
            for target in LINK_RE.findall(line):
                t = unquote(target).split("#")[0].strip()
                if not t or t.startswith(("#", "http://", "https://", "mailto:", "//")):
                    continue
                if "<" in t or "\u00a7" in t:  # placeholder or section-reference pseudo-link
                    continue
                resolved = (p.parent / t)
                if not resolved.exists():
                    problems.append(f"{p.relative_to(root)}:{lineno}: broken relative link -> {target}")
    return problems


# ---------------------------------------------------------------- CK-5: stale outage wording

BANNED_PATTERNS = [
    ("current-state outage claim", re.compile(r"unraid\s+is\s+(?:currently\s+)?offline", re.I)),
    ("current-state outage claim", re.compile(r"currently\s+offline\s+for\s+repairs", re.I)),
    ("current-state outage claim", re.compile(r"offline\s+after\s+gpu", re.I)),
    ("current-state outage claim", re.compile(r"waiting\s+for\s+unraid", re.I)),
    ("current-state outage claim", re.compile(r"restore\s+unraid\s+boot", re.I)),
]
HISTORICAL_MARKERS = ("historical", "superseded", "november 30", "2026-11-30",
                      "was offline", "prior outage", "old wording", "archive")
CK5_FILES = ["docs/ai/SESSION_STATE.md", "docs/ai/MORNING-QUEUE.md", "docs/ai/ROADMAP.md", "README.md"]


def ck5_stale_wording(root: Path):
    problems = []
    for rel in CK5_FILES:
        p = root / rel
        if not p.exists():
            problems.append(f"{rel}: missing (CK-5 cannot verify current-state wording)")
            continue
        for lineno, line in enumerate(read_text(p).splitlines(), 1):
            for label, pat in BANNED_PATTERNS:
                if pat.search(line):
                    if not any(m in line.lower() for m in HISTORICAL_MARKERS):
                        problems.append(f"{rel}:{lineno}: stale outage wording as current state ({label})")
                    break
    return problems


# ---------------------------------------------------------------- CK-6: one-way-door guard

DESTRUCTIVE_PATTERNS = [
    ("force file delete", re.compile(r"\brm\s+-[rf]")),
    ("kubectl-delete", re.compile(r"\bkubectl\s+delete\b")),
    ("service stop/disable", re.compile(r"\bsystemctl\s+(?:stop|disable|mask|kill)\b")),
    ("git-push", re.compile(r"\bgit\s+push\b")),
    ("hard reset", re.compile(r"\bgit\s+reset\s+--hard\b")),
    ("retention pruning", re.compile(r"\bpru[n]e\b")),
    ("truncation", re.compile(r"\btruncat[e]\b")),
    ("dd to device", re.compile(r"\bdd\s+if=")),
    ("filesystem-format", re.compile(r"\bmkf[s]\b")),
]


def ck6_one_way_doors(root: Path):
    problems = []
    scripts_dir = root / "scripts"
    if not scripts_dir.is_dir():
        return ["scripts/ directory is missing"]
    for p in sorted(scripts_dir.glob("*")):
        if not p.is_file() or p.suffix.lower() not in {".sh", ".py"}:
            continue
        lines = read_text(p).splitlines()
        for idx, line in enumerate(lines):
            for label, pat in DESTRUCTIVE_PATTERNS:
                if pat.search(line):
                    lo = max(0, idx - 10)
                    guarded = any("ONE-WAY-DOOR" in l or "GUARD:" in l for l in lines[lo:idx + 1])
                    if not guarded:
                        problems.append(
                            f"{p.relative_to(root)}:{idx + 1}: destructive command ({label}) without guard context "
                            "(add a '# ONE-WAY-DOOR:' / '# GUARD:' comment explaining the approval gate)")
                    break
    return problems


# ---------------------------------------------------------------- runner

REGISTERED_CHECKS = ["CK-1", "CK-2", "CK-3", "CK-4", "CK-5", "CK-6"]
CHECKS = [
    ("CK-1", "register integrity (learnings -> enforcement mappings)", ck1_register),
    ("CK-2", "queue declared file counts match git status", ck2_queue_counts),
    ("CK-3", "secret scan (docs/scripts)", ck3_secret_scan),
    ("CK-4", "relative markdown links resolve", ck4_links),
    ("CK-5", "no stale current-state outage wording", ck5_stale_wording),
    ("CK-6", "one-way-door guard in scripts/", ck6_one_way_doors),
]


def main(argv):
    root = Path(argv[1]).resolve() if len(argv) > 1 else Path(__file__).resolve().parent.parent
    if not (root / "docs" / "ai").is_dir():
        print(f"ERROR: {root} does not look like the homelab-portfolio repo root", file=sys.stderr)
        return 2

    now = datetime.now().astimezone()
    rc, head = git_output(root, ["rev-parse", "--short", "HEAD"])
    head_s = head.strip() if rc == 0 else "(git unavailable)"

    print("APPLIED-LEARNING CHECKS -- homelab-portfolio")
    print(f"run: {now.isoformat(timespec='seconds')}")
    print(f"repo: {root}")
    print(f"HEAD: {head_s}")
    print(f"python: {sys.version.split()[0]}")
    print("-" * 72)

    failures = 0
    for ck_id, label, fn in CHECKS:
        try:
            problems = fn(root)
        except Exception as e:  # noqa: BLE001
            problems = [f"check crashed: {type(e).__name__}: {e}"]
        notes = [p for p in problems if p.startswith("NOTE:")]
        real = [p for p in problems if not p.startswith("NOTE:")]
        status = "FAIL" if real else "PASS"
        if real:
            failures += 1
        print(f"{ck_id} {label}: {status}")
        for p in real:
            print(f"    - {p}")
        for p in notes:
            print(f"    - {p}")

    print("-" * 72)
    total = len(CHECKS)
    print(f"SUMMARY: {total - failures}/{total} checks passed"
          + (" -- all green" if failures == 0 else f" -- {failures} FAIL"))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
