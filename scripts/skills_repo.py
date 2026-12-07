"""Portable, dependency-free repository checks and conservative fast-forward sync."""
import argparse
import ast
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

def git(*args):
    return subprocess.check_output(['git', '-C', str(ROOT), *args], text=True).strip()

def check(root=ROOT):
    errors = []
    entries = sorted((root / 'skills').glob('*/SKILL.md'))
    if not entries:
        errors.append('No skills found')
    for entry in entries:
        text = entry.read_text(encoding='utf-8-sig')
        parts = text.split('---', 2)
        if not text.startswith('---\n') or len(parts) != 3:
            errors.append(f'{entry}: missing frontmatter')
            continue
        name = re.search(r'^name:\s*([a-z0-9-]+)\s*$', parts[1], re.M)
        desc = re.search(r'^description:\s*\S.+$', parts[1], re.M)
        if not name or name[1] != entry.parent.name or len(name[1]) > 64 or not desc:
            errors.append(f'{entry}: invalid name/description')
    paths = [p for p in root.rglob('*') if p.is_file() and '.git' not in p.relative_to(root).parts]
    for path in paths:
        if path.suffix not in {'.md', '.py', '.json', '.yml', '.yaml', '.txt'}:
            continue
        text = path.read_text(encoding='utf-8-sig')
        if path.suffix == '.py':
            try:
                ast.parse(text, filename=str(path))
            except SyntaxError as exc:
                errors.append(str(exc))
        if re.search(r'(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|-----BEGIN (?:RSA |OPENSSH )?PRIVATE KEY-----)', text):
            errors.append(f'{path}: possible credential; inspect privately')
        if re.search(r'[A-Za-z]:[/\\]Users[/\\][^<>\s/\\]+[/\\]', text):
            errors.append(f'{path}: personal absolute path')
        if path.suffix == '.md':
            for target in re.findall(r'\]\(([^)]+)\)', text):
                if re.match(r'[a-z]+:', target) or target.startswith('#'):
                    continue
                dest = target.split('#')[0]
                if not (path.parent / dest).exists():
                    errors.append(f'{path}: missing local link {target}')
    for error in errors:
        print(error)
    print(f'{len(entries)} skills; {len(errors)} structural errors. Behavior and privacy still require review.')
    return not errors

def sync():
    if git('status', '--porcelain'):
        raise RuntimeError('Working tree has changes; no sync performed. Preserve and inspect them.')
    if git('branch', '--show-current') != 'main':
        raise RuntimeError('Not on main; no sync performed.')
    subprocess.run(['git', '-C', str(ROOT), 'pull', '--ff-only', 'origin', 'main'], check=True, timeout=60)
    print('Using revision', git('rev-parse', 'HEAD'))

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['check', 'sync'])
    args = parser.parse_args()
    try:
        if args.action == 'check':
            sys.exit(0 if check() else 1)
        sync()
    except (RuntimeError, subprocess.SubprocessError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)
