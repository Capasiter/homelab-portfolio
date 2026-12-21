"""Offline fixtures for the portfolio link checker."""
import runpy
import tempfile
import unittest
from pathlib import Path

check = runpy.run_path(str(Path(__file__).with_name('check-doc-links.py')))['check']


class DocLinks(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.page = self.root / 'docs' / 'quick start.md'
        self.page.parent.mkdir()
        self.page.write_text('## Alert Delivery (ntfy)\n## Alert Delivery (ntfy)\n')
        self.main = self.root / 'README.md'

    def issues(self, text):
        self.main.write_text(text)
        return check(self.root, {self.main, self.page})

    def test_paths_and_fragments(self):
        self.page.write_text(self.page.read_text() + '[Home](../README.md)\n')
        self.assertEqual([], self.issues(
            '# Intro\n[Here](#intro) [Folder](/docs/) '
            '[One](docs/quick%20start.md#alert-delivery-ntfy) '
            '[Two](<docs/quick start.md#alert-delivery-ntfy-1>)'))

    def test_diagnostics(self):
        (self.root / 'local.md').touch()
        self.assertEqual([
            'README.md:1: missing or untracked path: local.md',
            'README.md:2: missing heading: docs/quick%20start.md#gone',
            'README.md:3: missing or untracked path: ../private.svg',
        ], self.issues('[Private](local.md)\n[X](docs/quick%20start.md#gone)\n![X](../private.svg)'))

    def test_code_and_external_urls(self):
        self.assertEqual([], self.issues(
            '```md\n[bad](example.md)\n```\n`[x](missing)` [site](https://example.com/)'))


if __name__ == '__main__':
    unittest.main()
