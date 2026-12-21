"""Replay fixed, normalized Kubernetes observations using only the standard library."""

import ast
import json
from itertools import product
from pathlib import Path


# Resource kind, signal field, alert values, and a nonmatching value.
POLICIES = {
    "image": ("Pod", "waiting", ["ErrImagePull", "ImagePullBackOff"], "CrashLoopBackOff"),
    "crash": ("Pod", "waiting", ["CrashLoopBackOff"], "ErrImagePull"),
    "volume": ("PersistentVolumeClaim", "phase", ["Pending", "Lost"], "Available"),
    "node": ("Node", "ready", ["False", "Unknown"], "Ready"),
    "memory": ("Node", "memoryPressure", ["True"], "Unknown"),
    "schedule": ("Pod", "reason", ["Unschedulable"], "FailedMount"),
    "job": ("Job", "terminalCondition", ["Failed"], "Complete"),
    "mount": ("Pod", "event", ["FailedMount", "FailedAttachVolume"], "Unschedulable"),
}


def samples(policy):
    kind, field, signals, benign = policy
    ages = [0, 1, 298, 301, 359, 3600, 86400, 604800]
    values = signals + [benign, "Unrecognized"]
    for age, signal, deleting, resource in product(ages, values, [False, True], [kind, "ReplicaSet"]):
        row = {"kind": resource, field: signal, "age_seconds": age, "deleting": deleting}
        expected = age > 299 and resource == kind and not deleting and signal in signals
        yield row, expected

    for missing in ["kind", field, "age_seconds", "deleting"]:
        row = {"kind": kind, field: signals[0], "age_seconds": 615, "deleting": False}
        if missing == "age_seconds":
            # Keep this distinct from the original missing-age development case.
            row["deleting"] = True
        del row[missing]
        yield row, False


def parse_rule(text, field):
    """Translate a small set of comparisons into predicates. Never execute the source."""
    if not isinstance(text, str) or len(text) > 800:
        raise ValueError("Expected a short rule")
    root = ast.parse(text, mode="eval").body
    if not isinstance(root, ast.BoolOp) or not isinstance(root.op, ast.And):
        raise ValueError("Expected a conjunction")
    tests = []
    pending = list(reversed(root.values))
    while pending:
        term = pending.pop()
        if isinstance(term, ast.BoolOp) and isinstance(term.op, ast.And):
            pending.extend(reversed(term.values))
            continue
        if not isinstance(term, ast.Compare) or len(term.ops) != 1:
            raise ValueError("Expected a single comparison")
        lhs = term.left
        if not isinstance(lhs, ast.Name) or lhs.id not in {"kind", field, "age_seconds", "deleting"}:
            raise ValueError("Unexpected field")
        op = term.ops[0]
        rhs = ast.literal_eval(term.comparators[0])
        if isinstance(op, ast.Eq) and type(rhs) is str:
            predicate = lambda x, value=rhs: x == value
        elif isinstance(op, ast.In) and type(rhs) is list and all(type(v) is str for v in rhs):
            predicate = lambda x, values=rhs: x in values
        elif isinstance(op, ast.Is) and rhs is False:
            predicate = lambda x: x is False
        elif isinstance(op, ast.IsNot) and rhs is None:
            predicate = lambda x: x is not None
        elif isinstance(op, ast.GtE) and type(rhs) is int and lhs.id == "age_seconds":
            predicate = lambda x, minimum=rhs: type(x) is int and x >= minimum
        else:
            raise ValueError("Unsupported comparison")
        tests.append((lhs.id, predicate))
    return lambda row: all(test(row.get(key)) for key, test in tests)


def main():
    rules = json.loads(Path(__file__).with_name("rules.json").read_text())
    if rules.keys() != POLICIES.keys():
        raise SystemExit("Unexpected or missing rule")
    total = positives = 0
    for name, policy in POLICIES.items():
        matches = parse_rule(rules[name], policy[1])
        # Regression checks outside the frozen second set.
        kind, field, signals, _ = policy
        active = {"kind": kind, field: signals[0], "deleting": False}
        for age, expected in [(299, False), (300, True), (None, False)]:
            row = active if age is None else dict(active, age_seconds=age)
            if matches(row) is not expected:
                raise SystemExit(f"Age boundary mismatch for {name}: {age}")
        for row, expected in samples(policy):
            if matches(row) is not expected:
                raise SystemExit(f"Mismatch for {name}: {row}, expected {expected}")
            total += 1
            positives += expected
    if (total, positives) != (928, 60):
        raise SystemExit("Fixture coverage changed")
    print(f"PASS: {3 * len(POLICIES)} age regression checks")
    print(f"PASS: {total} synthetic cases ({positives} alerts, {total - positives} controls)")


if __name__ == "__main__":
    main()
