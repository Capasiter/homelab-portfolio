#!/usr/bin/env bash
set -Eeuo pipefail

repo_root=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
cd "$repo_root"

printf 'Homelab portfolio safe demo\n'
printf '%s\n\n' '============================'

printf '1/2: Applied-learning checks\n'
python3 scripts/applied-learning-checks.py

printf '\n2/2: PVC validator fixtures\n'
./test-pvc-validator/test-runner.sh

printf '\nDemo complete: all local checks passed.\n'
