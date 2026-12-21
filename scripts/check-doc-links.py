"""Check single-line Markdown links, images and ATX heading targets without network access."""
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


def prose(text):
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        line = line.lstrip()
        if fence:
            if re.fullmatch(fence[0] + '{' + str(len(fence)) + ',} *', line):
                fence = None
        elif start := re.match(r'~~~+|```+', line):
            fence = start.group()
        else:
            yield number, re.sub(r'`([^`]+)`', r'\1', line) if line.startswith('#') else re.sub(r'`[^`]*`', '', line)


def check(root, files):
    headings, links = {}, []
    directories = {p for f in files for p in f.parents}
    for source in sorted(files):
        if source.is_symlink() or source.suffix.lower() != '.md':
            continue
        ids = headings[source] = set()
        for line, content in prose(source.read_text(encoding='utf8')):
            if heading := re.match(r'#{1,6}\s+(.+)', content):
                base = re.sub(r'[^\w -]', '', heading[1].strip().lower()).replace(' ', '-')
                slug = base
                i = 0
                while slug in ids:
                    i += 1
                    slug = f'{base}-{i}'
                ids.add(slug)
            for match in re.finditer(r'\]\((<[^>]+>|[^\s)]+)(?:\s+"[^"]*")?\)', content):
                links.append((source, line, match[1].strip('<>')))

    errors = []
    for source, line, href in links:
        url = urlsplit(href)
        if url.scheme or url.netloc:
            continue
        path = unquote(url.path)
        target = source
        if path:
            parent = root if path.startswith('/') else source.parent
            target = (parent / path.lstrip('/')).resolve()
        reason = None
        if target not in files and target not in directories:
            reason = 'missing or untracked path'
        elif url.fragment and target in headings and unquote(url.fragment) not in headings[target]:
            reason = 'missing heading'
        if reason:
            errors.append(f'{source.relative_to(root)}:{line}: {reason}: {href}')
    return errors


if __name__ == '__main__':
    root = Path(__file__).resolve().parents[1]
    tracked = subprocess.check_output(['git', 'ls-files', '-z'], cwd=root)
    files = {root / p for p in tracked.decode().split('\0') if p and (root / p).is_file()}
    issues = check(root, files)
    if issues:
        sys.exit('\n'.join(issues))
    print('Local Markdown links passed in', sum(p.suffix.lower() == '.md' for p in files), 'tracked files')
