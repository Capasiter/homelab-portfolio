#!/usr/bin/env python3
"""Verify restored regular files against a storage-demo backup."""

import argparse
import hashlib
import os
from pathlib import Path, PurePosixPath
import stat
import sys
import tarfile


ARCHIVE_NAME = "storage-demo-data.tar"


def file_digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def manifest_entry(name, digest):
    encoded = os.fsencode(name)
    escaped = encoded.replace(b"\\", b"\\\\").replace(b"\n", b"\\n")
    prefix = b"\\" if escaped != encoded else b""
    return prefix + digest.encode("ascii") + b"  " + escaped


def archive_files(backup_dir):
    archive_path = backup_dir / ARCHIVE_NAME
    expected_sidecar = f"{file_digest(archive_path)}  {ARCHIVE_NAME}".encode("ascii")
    if (backup_dir / "artifact.sha256").read_bytes().rstrip(b"\n") != expected_sidecar:
        raise ValueError("Archive SHA-256 does not match artifact.sha256")

    files = {}
    expected_manifest = []
    with tarfile.open(archive_path, "r:") as archive:
        export = archive.next()
        if export is None or not export.isdir():
            raise ValueError("Expected the archive to start with the export directory")
        export_path = PurePosixPath(export.name)
        if export_path.is_absolute() or len(export_path.parts) != 1:
            raise ValueError(f"Invalid export directory: {export.name!r}")

        for member in iter(archive.next, None):
            if not member.isreg():
                continue
            path = PurePosixPath(member.name)
            relative = path.relative_to(export_path)
            if not relative.parts or ".." in relative.parts or relative in files:
                raise ValueError(f"Invalid or duplicate archive path: {member.name!r}")
            with archive.extractfile(member) as stream:
                digest = hashlib.file_digest(stream, "sha256").hexdigest()
            files[relative] = (digest, member.uid, member.gid, member.mode & 0o7777)
            expected_manifest.append(manifest_entry(member.name, digest))

    manifest = (backup_dir / "manifest.sha256").read_bytes().rstrip(b"\n").split(b"\n")
    if not files or sorted(manifest) != sorted(expected_manifest):
        raise ValueError("Per-file manifest does not match the archive")
    return files


def verify_restored_files(root, files):
    failures = 0
    expected_paths = set(files)
    for path in root.rglob("*"):
        try:
            metadata = path.lstat()
        except OSError as error:
            print(f"FAIL {str(path.relative_to(root))!r}: {error}", file=sys.stderr)
            failures += 1
            continue
        if stat.S_ISDIR(metadata.st_mode):
            continue
        relative = PurePosixPath(path.relative_to(root).as_posix())
        if relative not in expected_paths:
            print(f"FAIL {str(relative)!r}: unexpected restored entry", file=sys.stderr)
            failures += 1
    for relative, expected in sorted(files.items()):
        path = root / relative
        try:
            if path.resolve(strict=True) != path:
                raise ValueError("path traverses a symbolic link")
            metadata = path.lstat()
            if not stat.S_ISREG(metadata.st_mode):
                raise ValueError("expected a regular file")
            actual = (
                file_digest(path),
                metadata.st_uid,
                metadata.st_gid,
                stat.S_IMODE(metadata.st_mode),
            )
            if actual[0] != expected[0]:
                raise ValueError("SHA-256 mismatch")
            if actual[1:] != expected[1:]:
                raise ValueError(
                    f"expected uid={expected[1]} gid={expected[2]} mode={expected[3]:04o}, "
                    f"got uid={actual[1]} gid={actual[2]} mode={actual[3]:04o}"
                )
        except (OSError, RuntimeError, ValueError) as error:
            print(f"FAIL {str(relative)!r}: {error}", file=sys.stderr)
            failures += 1
        else:
            print(f"OK {str(relative)!r}: SHA-256, UID, GID and mode match")
    return failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--backup-dir", type=Path, required=True)
    parser.add_argument("--restored-dir", type=Path, required=True)
    args = parser.parse_args()

    try:
        root = args.restored_dir.resolve(strict=True)
        if not root.is_dir():
            raise ValueError("Restored path must be a directory")
        files = archive_files(args.backup_dir)
    except (OSError, RuntimeError, tarfile.TarError, ValueError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1
    return int(verify_restored_files(root, files) != 0)


if __name__ == "__main__":
    sys.exit(main())
