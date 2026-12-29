"""Offline checks for api-vip-probe.sh. Run with python3 scripts/test_api_vip_probe.py."""

import os
from pathlib import Path
import subprocess
import tempfile
import unittest


PROBE = Path(__file__).resolve().with_name("api-vip-probe.sh")


class ProbeTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.output = self.root / "probe log"
        self.calls = self.root / "calls"
        ssh = self.root / "ssh"
        ssh.write_text("""#!/bin/sh
echo "$*" >> "$CALLS"
if [ "$FAIL_FIRST" = 1 ] && [ "$(wc -l < "$CALLS")" -eq 1 ]; then
    exit 255
fi
""")
        ssh.chmod(0o700)

    def test_help_does_not_require_arguments_or_call_ssh(self):
        env = dict(os.environ, PATH=f"{self.root}:/usr/bin:/bin",
                   CALLS=str(self.calls), FAIL_FIRST="0")
        result = subprocess.run(
            ["bash", str(PROBE), "--help"],
            env=env, capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Usage:", result.stdout)
        self.assertFalse(self.calls.exists(), "help unexpectedly invoked SSH")

    def probe(self, expected, *, endpoint="lab", port=6443, iterations=1,
              interval="0.01", fail_first=False):
        env = dict(os.environ, PATH=f"{self.root}:/usr/bin:/bin",
                   CALLS=str(self.calls), FAIL_FIRST=str(int(fail_first)))
        result = subprocess.run(
            ["bash", str(PROBE), "--endpoint", endpoint,
             "--vip", f"https://vip.invalid:{port}", "--output", str(self.output),
             "--iterations", str(iterations), "--interval", str(interval)],
            env=env, capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, expected, result.stderr)
        if expected == 2:
            self.assertFalse(self.calls.exists(), "unexpected SSH invocation")

    def test_invalid_arguments_stop_before_ssh(self):
        for args in (dict(endpoint="-bad"), dict(endpoint="bad host"),
                     dict(port=0), dict(port=65536), dict(port="abc"),
                     dict(iterations=0), dict(interval=0)):
            with self.subTest(args=args):
                self.probe(2, **args)
                self.assertFalse(self.output.exists())

    def test_preserves_existing_evidence(self):
        self.output.write_bytes(b"original")
        self.probe(2)
        self.assertEqual(self.output.read_bytes(), b"original")

    def test_valid_ports(self):
        for port in (1, 6443, 65535):
            with self.subTest(port=port):
                self.output = self.root / f"result {port}"
                self.probe(0, port=port)
                self.assertIn("iteration=1 status=OK", self.output.read_text())
                command = self.calls.read_text().splitlines()[-1]
                self.assertIn(
                    f"--server=https://vip.invalid:{port} "
                    "--request-timeout=3s get --raw=/readyz",
                    command,
                )

    def test_later_success_does_not_hide_failure(self):
        self.probe(1, iterations=2, fail_first=True)
        first, second = self.output.read_text().splitlines()
        self.assertIn("iteration=1 status=FAILED", first)
        self.assertIn("iteration=2 status=OK", second)


if __name__ == "__main__":
    unittest.main()
