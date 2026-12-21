#!/usr/bin/env bash
set -euo pipefail

fixture=$(mktemp -d)
# ONE-WAY-DOOR: cleanup removes only the temporary fixture created by this test.
trap 'rm -r -- "$fixture"' EXIT
source_dir="$fixture/k3s-app-data"
backup="$fixture/backup"
restored="$fixture/restored"
mkdir -p "$source_dir/nested" "$backup" "$restored"
escaped_name=$'nested/back\\slash\nnewline.txt'
printf 'original restore evidence\n' > "$source_dir/proof.txt"
cp -- "$source_dir/proof.txt" "$source_dir/$escaped_name"
chmod 0644 -- "$source_dir/proof.txt" "$source_dir/$escaped_name"
cp -R -p -- "$source_dir/." "$restored/"

tar --format=ustar -cf "$backup/storage-demo-data.tar" -C "$fixture" k3s-app-data
(cd "$backup" && sha256sum storage-demo-data.tar) > "$backup/artifact.sha256"
(cd "$fixture" && sha256sum "k3s-app-data/proof.txt" "k3s-app-data/$escaped_name") > "$backup/manifest.sha256"

check() {
  local label=$1 expected_status=$2 expected_message=$3 output status=0
  output=$(python3 scripts/verify-app-restore.py --backup-dir "$backup" --restored-dir "$restored" 2>&1) || status=$?
  if [[ "$status" != "$expected_status" || "$output" != *"$expected_message"* ]]; then
    printf '%s: unexpected verifier exit %s\n%s\n' "$label" "$status" "$output" >&2
    return 1
  fi
  printf '%s: passed (verifier exit %s)\n' "$label" "$status"
}

proof="$restored/proof.txt"
check "Matching restore" 0 "SHA-256, UID, GID and mode match"
printf 'changed content\n' > "$proof"
check "Changed content" 1 "SHA-256 mismatch"
cp -p -- "$source_dir/proof.txt" "$proof"
chmod 0600 -- "$proof"
check "Wrong permissions" 1 "mode=0600"
rm -- "$proof"
check "Missing file" 1 "No such file or directory"
cp -p -- "$source_dir/proof.txt" "$proof"
printf "unexpected restored data\n" > "$restored/unexpected.txt"
check "Unexpected file" 1 "unexpected restored entry"
rm -- "$restored/unexpected.txt"
rm -- "$proof"
ln -s -- "$source_dir/proof.txt" "$proof"
check "Symlinked file" 1 "path traverses a symbolic link"
rm -- "$proof"
cp -p -- "$source_dir/proof.txt" "$proof"
ln -s -- /etc "$restored/unexpected-directory"
check "Unexpected directory symlink" 1 "unexpected restored entry"
rm -- "$restored/unexpected-directory"
cp -- "$backup/artifact.sha256" "$backup/artifact.sha256.good"
printf "%064d  storage-demo-data.tar\n" 0 > "$backup/artifact.sha256"
check "Tampered artifact checksum" 1 "Archive SHA-256 does not match"
mv -- "$backup/artifact.sha256.good" "$backup/artifact.sha256"
