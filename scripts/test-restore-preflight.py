"""Exercise the disposable reset preflight with synthetic files, never the reset."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
PLAY = yaml.safe_load((ROOT / 'ansible/playbooks/k3s_restore_lab_fresh_start_v1365.yml').read_text())[0]


class Preflight(unittest.TestCase):
    def test_reset_disabled(self):
        self.assertIs(PLAY['vars']['confirm_disposable_reset'], False)
        self.assertEqual(PLAY['vars']['restore_snapshot'], '')
        checks = PLAY['pre_tasks']
        self.assertIn('confirm_disposable_reset | bool', checks[1]['ansible.builtin.assert']['that'])
        metadata = checks[2]['ansible.builtin.stat']
        for flag in ('get_checksum', 'get_mime', 'get_attributes', 'follow'):
            self.assertIs(metadata[flag], False)

    def test_checksum(self):
        script = PLAY['pre_tasks'][-1]['ansible.builtin.shell']
        with tempfile.TemporaryDirectory() as directory:
            data = Path(directory) / 'k3s-etcd-k3s-server-01-123.zip'
            side = data.with_suffix('.zip.sha256')

            def check():
                return subprocess.run(['bash', '-c', script], cwd=directory,
                                      env=dict(PATH=os.defpath, SNAPSHOT=data.name)).returncode

            self.assertNotEqual(check(), 0)
            data.write_bytes(b'synthetic')
            self.assertNotEqual(check(), 0)
            digest = subprocess.check_output(['sha256sum', data.name], cwd=directory)
            side.write_bytes(digest)
            self.assertEqual(check(), 0)
            side.write_bytes(digest.replace(data.name.encode(), b'different.zip'))
            self.assertNotEqual(check(), 0)
            side.write_bytes(digest)
            data.write_bytes(b'changed')
            self.assertNotEqual(check(), 0)
            data.rename(data.with_suffix('.other'))
            data.symlink_to(data.with_suffix('.other'))
            self.assertNotEqual(check(), 0)


if __name__ == '__main__':
    unittest.main()
