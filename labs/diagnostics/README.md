# Testing local AI triage rules without cluster access

In a separate baseline run, Qwen3.5 2B wrote an image-pull check that compared a single status string with a list. It missed every positive example in the first run. Counting false alarms alone would have hidden the failure.

I used eight small policies to test whether a second model could correct errors in generated rules. Qwen3 Coder drafted expressions. Qwen4 reviewed them with a failure example when available. I froze the revised expressions before building the second set of cases.

## Reproduce the second test

From the repository root, run the following with Python 3.10 or newer.

```sh
python3 -IB labs/diagnostics/check.py
```

The script reads [eight frozen expressions](rules.json) as data. It accepts a narrow set of comparisons joined by AND. It needs no packages, model server, network connection, credentials or Kubernetes configuration.

| Stage | Cases | Expected alerts | False alarms | Missed alerts | Invalid results |
|---|---:|---:|---:|---:|---:|
| Qwen3 Coder drafts on new cases | 928 | 60 | 3 | 0 | 8 |
| Reviewed rules on new cases | 928 | 60 | 0 | 0 | 0 |

The script also checks each policy at 299 and 300 seconds and with a missing age. These 24 regression checks are separate from the table.

The first row is a recorded local comparison. The included script reproduces the second row. The reviewer received feedback on the original 448 development cases, so the two stages are not a head-to-head model comparison.

## What the test measures

Each input describes one normalized observation. A finding needs the expected resource kind and signal, an observation at least 300 seconds old and an explicit false deletion flag. The five-minute threshold is a lab choice. The cases cover image pulls, crash loops, volume claims, node readiness, memory pressure, scheduling, failed jobs and volume mounts.

For example, a Pod waiting on ImagePullBackOff for 301 seconds qualifies. A deleting Pod with the same signal does not. The negative controls also change the resource kind, vary the signal and omit required fields.

The second set changes ages and signal combinations while keeping the same policies. It tests rule implementation on synthetic inputs. It does not measure live incident accuracy, run K8sGPT or authorize remediation.
