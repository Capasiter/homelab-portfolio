# Application restore verifier

`scripts/verify-app-restore.py` validates restored application data against a `storage-demo` full-volume backup. It reads the backup and restored target without changing either one.

## Checks

The verifier:

- recomputes the archive SHA-256 and compares it with `artifact.sha256`;
- regenerates the regular-file manifest and compares it with `manifest.sha256`;
- checks each restored file for matching SHA-256, UID, GID, and mode;
- fails for missing or unexpected files;
- rejects restored paths that traverse symbolic links; and
- returns exit code 1 when any check fails.

## Usage

Run it where both directories are locally accessible:

    sudo python3 scripts/verify-app-restore.py --backup-dir /path/to/backup --restored-dir /path/to/restored-volume

## Automated tests

GitHub Actions runs `scripts/test-verify-app-restore.sh`. Eight isolated cases cover a matching restore, changed content, changed permissions, a missing file, an unexpected file, a symlinked file, an unexpected directory symlink, and a tampered artifact checksum. The fixture also exercises GNU SHA-256 escaping with a filename containing a backslash and newline.

## Live validation

On December 10, 2026 CST, the verifier passed against backup `20261210T210431Z` and a metadata-preserving copy from the fresh `restored-app-data` PVC. Both restored files matched their SHA-256, UID 99, GID 100, and mode 0644 expectations.

## Scope

The verifier checks regular-file content and metadata. It does not perform the restore, contact Kubernetes, validate directory metadata, or validate archive links as restored objects. The archive name is currently specific to `storage-demo`.
