#!/usr/bin/env bash
#
# G3 — full-volume backup of the Unraid-backed application data.
#
# Produces, under $BACKUP_ROOT/applications/$APP_NAME/rolling/<ts>/:
#   <APP_NAME>-data.tar        the volume archive
#   manifest.sha256            per-file:  <sha256>  <relative/path>
#   artifact.sha256            single digest of the .tar
#   meta.json                  ts, host, source, file count, uid/gid note
#
# Conventions mirror ansible/roles/k3s_backup/files/k3s-backup.sh:
#   set -Eeuo pipefail, atomic write-then-rename, SHA-256 verify, flock, retention prune.
#
# This script is BACKUP ONLY (non-destructive). Restore is a separate,
# approval-gated procedure (see docs/g3-pvc-full-volume-design.md §4.3).

set -Eeuo pipefail

readonly BACKUP_ROOT="${BACKUP_ROOT:-/mnt/k3s-backups}"
readonly APP_NAME="${APP_NAME:-storage-demo}"
readonly SOURCE_DIR="${SOURCE_DIR:-/mnt/user/k3s-app-data}"
readonly ROLLING_RETENTION="${ROLLING_RETENTION:-3}"
readonly LOCK_FILE="${LOCK_FILE:-/run/lock/k3s-app-backup.lock}"

HOST_NAME="$(hostname -s)"
readonly HOST_NAME
readonly APP_ROOT="${BACKUP_ROOT}/applications/${APP_NAME}"
readonly ROLLING_DIR="${APP_ROOT}/rolling"
readonly BASELINE_DIR="${APP_ROOT}/baseline"

partial_path=""
stage_dir=""
baseline_stage=""
manifest_tmp=""
manifest_helper=""
retention_scan=""
retention_list=""
ts=""
archive_path=""
manifest_path=""

log() {
  printf '%s %s\n' "$(date -u +'%Y-%m-%dT%H:%M:%SZ')" "$*"
}

fail() {
  log "ERROR: $*" >&2
  exit 1
}

# Writes $content to $final_path atomically: .partial sibling, fsync, rename.
# Ensures the visible file is always either the old complete version or the new
# complete version, and always gets fresh ownership from the current NFS mapping.
atomic_write() {
  local final_path="$1"
  local content="$2"
  local mode="$3"

  local write_partial="${final_path}.partial"
  partial_path="$write_partial"

  printf '%s' "$content" >"$write_partial"
  chmod "$mode" "$write_partial"
  sync "$write_partial"
  mv "$write_partial" "$final_path"
  partial_path=""
}

cleanup() {
  if [[ -n "$partial_path" && -e "$partial_path" ]]; then
    rm -f "$partial_path"
  fi
  [[ -z "$manifest_tmp" ]] || rm -f -- "$manifest_tmp"
  [[ -z "$manifest_helper" ]] || rm -f -- "$manifest_helper"
  [[ -z "$retention_scan" ]] || rm -f -- "$retention_scan"
  [[ -z "$retention_list" ]] || rm -f -- "$retention_list"
  [[ -z "$stage_dir" ]] || rm -rf -- "$stage_dir"
  [[ -z "$baseline_stage" ]] || rm -rf -- "$baseline_stage"
  return 0
}

trap cleanup EXIT

if ((EUID != 0)); then
  fail "Run this script as root."
fi

if [[ ! "$ROLLING_RETENTION" =~ ^[1-9][0-9]*$ ]]; then
  fail "ROLLING_RETENTION must be a positive integer."
fi

[[ "$APP_NAME" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*$ ]] || fail "Invalid APP_NAME."

for command_name in tar findmnt mountpoint sha256sum flock timeout find sort awk sed; do
  command -v "$command_name" >/dev/null 2>&1 ||
    fail "Required command not found: ${command_name}"
done

exec 9>"$LOCK_FILE"
flock -n 9 || fail "Another app-data backup is already running."

# The source must be a live NFS mount of the application data export.
mountpoint -q "$SOURCE_DIR" ||
  fail "Source path is not mounted: ${SOURCE_DIR}"

timeout 10 stat "$SOURCE_DIR" >/dev/null ||
  fail "Source path is not responding: ${SOURCE_DIR}"

findmnt -rn -t nfs,nfs4 "$SOURCE_DIR" >/dev/null ||
  fail "Source path is not backed by NFS: ${SOURCE_DIR}"

# The backup root must be a live mount (same guard as the etcd backup).
mountpoint -q "$BACKUP_ROOT" ||
  fail "Backup root is not mounted: ${BACKUP_ROOT}"
timeout 10 stat "$BACKUP_ROOT" >/dev/null ||
  fail "Backup root is not responding: ${BACKUP_ROOT}"
findmnt -rn -t nfs,nfs4 "$BACKUP_ROOT" >/dev/null ||
  fail "Backup root is not backed by NFS: ${BACKUP_ROOT}"

# Fail fast if the source is empty (do not publish an empty archive).
if [[ -z "$(find "$SOURCE_DIR" -mindepth 1 -maxdepth 1 -print -quit 2>/dev/null)" ]]; then
  fail "Source directory is empty: ${SOURCE_DIR} (refusing to create an empty backup)."
fi

install -d -m 0750 "$ROLLING_DIR"

ts="$(date -u +'%Y%m%dT%H%M%SZ')"
readonly ts
readonly FINAL_DIR="${ROLLING_DIR}/${ts}"
[[ ! -e "$FINAL_DIR" ]] || fail "Backup timestamp already exists: ${ts}"
stage_dir="$(mktemp -d "${ROLLING_DIR}/.partial-${ts}-XXXXXX")"
chmod 0750 "$stage_dir"
DEST_DIR="$stage_dir"
archive_path="${DEST_DIR}/${APP_NAME}-data.tar"
manifest_path="${DEST_DIR}/manifest.sha256"
partial_path="${archive_path}.partial"

# DEST_DIR must exist before the tar writes its .partial into it.
install -d -m 0750 "$DEST_DIR"

log "Creating a full-volume archive of ${SOURCE_DIR}."
# Archive members are relative to the export root (the basename of
# SOURCE_DIR), preserving the tree the PVC exposes, regardless of where
# the export is mounted (Unraid: /mnt/user/k3s-app-data; node: /mnt/k3s-app-data).
source_parent="$(dirname "$SOURCE_DIR")"
source_base="$(basename "$SOURCE_DIR")"
tar --create \
  --file="$partial_path" \
  --numeric-owner \
  --format=ustar \
  --directory="$source_parent" \
  "$source_base"

chmod 0640 "$partial_path"
sync "$partial_path"

# Hash regular-file payloads directly from the archive, without extracting data
# onto the node. Links and other metadata remain protected by the TAR checksum.
# GNU tar invokes --to-command only for regular-file payloads:
# https://www.gnu.org/software/tar/manual/html_node/Writing-to-an-External-Program.html
log "Generating the per-file manifest from the archive."
manifest_tmp="$(mktemp)"
hash_archive_member() {
  local digest escaped
  digest="$(sha256sum)" || return
  digest="${digest%% *}"
  escaped="${TAR_FILENAME//\\/\\\\}"
  escaped="${escaped//$'\n'/\\n}"
  if [[ "$escaped" != "$TAR_FILENAME" ]]; then
    printf '\\%s  %s\n' "$digest" "$escaped"
  else
    printf '%s  %s\n' "$digest" "$TAR_FILENAME"
  fi
}
# An intermediate /bin/sh may discard exported Bash functions. Invoke a private
# helper file explicitly so this also works when /bin/sh is dash.
manifest_helper="$(mktemp)"
declare -f hash_archive_member >"$manifest_helper"
printf 'hash_archive_member\n' >>"$manifest_helper"
export K3S_APP_MANIFEST_HELPER="$manifest_helper"
tar --extract --file="$partial_path" --to-command='bash "$K3S_APP_MANIFEST_HELPER"' >"$manifest_tmp"

# Count files in the manifest and in the archive; they must agree.
manifest_count="$(wc -l <"$manifest_tmp")"
archive_file_count="$(tar --extract --file="$partial_path" --to-command='printf "1\n"' | wc -l)"
if [[ "$manifest_count" -ne "$archive_file_count" ]]; then
  fail "Manifest file count (${manifest_count}) != archive file count (${archive_file_count})."
fi

# Artifact-level digest.
artifact_digest="$(sha256sum "$partial_path" | awk '{print $1}')"

# Atomically publish the set into DEST_DIR.
install -d -m 0750 "$DEST_DIR"
mv "$partial_path" "$archive_path"
partial_path=""

atomic_write "$manifest_path" "$(cat "$manifest_tmp")" 0640
atomic_write "${DEST_DIR}/artifact.sha256" "${artifact_digest}  ${APP_NAME}-data.tar
" 0640

meta_json="$(printf '{
  "ts": "%s",
  "host": "%s",
  "app": "%s",
  "source": "%s",
  "file_count": %s,
  "artifact_sha256": "%s",
  "note": "uid/gid preserved via --numeric-owner; demo Pod runs UID 99 / GID 100"
}' "$ts" "$HOST_NAME" "$APP_NAME" "$SOURCE_DIR" "$manifest_count" "$artifact_digest")"
atomic_write "${DEST_DIR}/meta.json" "$meta_json" 0640

# Verify the stored archive before publishing the directory or pruning anything.
(cd "$DEST_DIR" && sha256sum --check --strict --status artifact.sha256) ||
  fail "Stored artifact checksum verification failed."
tar --list --file="$archive_path" >/dev/null || fail "Stored archive cannot be read."
sync "$DEST_DIR"
mv -T -- "$stage_dir" "$FINAL_DIR"
stage_dir=""
DEST_DIR="$FINAL_DIR"
archive_path="${DEST_DIR}/${APP_NAME}-data.tar"
manifest_path="${DEST_DIR}/manifest.sha256"

# Baseline: first verified backup becomes the permanent baseline (never overwritten).
if [[ ! -e "$BASELINE_DIR" ]]; then
  baseline_stage="$(mktemp -d "${APP_ROOT}/.baseline-${ts}-XXXXXX")"
  chmod 0750 "$baseline_stage"
  log "No baseline found. Preserving this backup as the permanent baseline."
  cp --preserve=timestamps "$archive_path" "$manifest_path" \
    "${DEST_DIR}/artifact.sha256" "${DEST_DIR}/meta.json" "$baseline_stage/"
  sync "${baseline_stage}/${APP_NAME}-data.tar"
  (cd "$baseline_stage" && sha256sum --check --strict --status artifact.sha256) ||
    fail "Baseline checksum verification failed."
  sync "$baseline_stage"
  mv -T -- "$baseline_stage" "$BASELINE_DIR"
  baseline_stage=""
  log "Baseline saved: ${BASELINE_DIR}/${APP_NAME}-data.tar"
fi

# Only complete, checksum-verified dated directories count toward retention.
# Preserve incomplete/corrupt historical directories for separate review.
retention_scan="$(mktemp)"
retention_list="$(mktemp)"
find "$ROLLING_DIR" -mindepth 1 -maxdepth 1 -type d -print0 >"$retention_scan"
while IFS= read -r -d '' candidate; do
  candidate_name="${candidate##*/}"
  [[ "$candidate_name" =~ ^[0-9]{8}T[0-9]{6}Z$ ]] || continue
  complete=true
  for required in "${APP_NAME}-data.tar" manifest.sha256 artifact.sha256 meta.json; do
    if [[ ! -f "${candidate}/${required}" || -L "${candidate}/${required}" ]]; then
      complete=false
    fi
  done
  if [[ "$complete" != true ]] ||
    ! (cd "$candidate" && sha256sum --check --strict --status artifact.sha256); then
    log "Preserving incomplete or unverifiable rolling directory: ${candidate_name}"
    continue
  fi
  printf '%s\n' "$candidate_name" >>"$retention_list"
done <"$retention_scan"
LC_ALL=C sort -r -o "$retention_list" "$retention_list"
retained=0
while IFS= read -r candidate_name; do
  retained=$((retained + 1))
  if ((retained > ROLLING_RETENTION)); then
    rm -rf -- "${ROLLING_DIR:?}/${candidate_name:?}"
    log "Pruned expired rolling backup: ${candidate_name}"
  fi
done <"$retention_list"

log "Backup completed: ${archive_path} (${manifest_count} files, artifact ${artifact_digest})"
