"""Validate the collection's simple SKILL.md format and package one skill at a time."""
import argparse
import re
import zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parent/'skills'
NAME=re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*\Z')


def validate(path):
    path=Path(path)
    if path.is_symlink() or not path.is_dir() or len(path.name)>64 or not NAME.fullmatch(path.name): raise ValueError('Invalid skill directory.')
    file=path/'SKILL.md'
    if file.is_symlink() or not file.is_file(): raise ValueError('Missing regular SKILL.md.')
    raw=file.read_text(encoding='utf-8')
    m=re.fullmatch(r'---\nname: ([^\n]+)\ndescription: ([^\n]+)\n---\n(.*)',raw,re.S)
    if not m or m[1]!=path.name or not 1<=len(m[2].strip())<=1024 or not m[3].strip(): raise ValueError('Invalid name, description or body. This validator supports the collection\'s exact two-field frontmatter only.')
    for item in path.rglob('*'):
        if item.is_symlink(): raise ValueError('Symlink not allowed in skill.')
        if not item.is_dir() and not item.is_file(): raise ValueError('Nonregular file.')
        if item.is_file() and item.stat().st_size>1_000_000: raise ValueError('Unexpected large file.')
    return m[2]


def pack(path, dest):
    validate(path); path=Path(path); dest=Path(dest)
    if dest.resolve().is_relative_to(path.resolve()): raise ValueError('Output must be outside the source skill.')
    dest.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(dest,'x',compression=zipfile.ZIP_DEFLATED) as z:
        for file in sorted(path.rglob('*')):
            rel=file.relative_to(path)
            if file.is_file() and '__pycache__' not in rel.parts and file.suffix not in {'.pyc','.pyo'}:
                z.write(file,str(Path(path.name)/rel))
    return dest


def main(argv=None):
    a=argparse.ArgumentParser(description=__doc__); a.add_argument('name',nargs='?'); a.add_argument('--out',type=Path); args=a.parse_args(argv)
    if args.name is None:
        for p in sorted(ROOT.iterdir()): print(p.name+': '+validate(p))
        return 0
    if not NAME.fullmatch(args.name): a.error('Use a skill directory name.')
    path=ROOT/args.name
    if args.out is None: print(validate(path)); return 0
    print(pack(path,args.out)); return 0
if __name__=='__main__': raise SystemExit(main())
