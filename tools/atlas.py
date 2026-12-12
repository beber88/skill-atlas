#!/usr/bin/env python3
"""Search, inspect, verify and install local Skill Atlas packages. No network calls."""
from pathlib import Path,PurePosixPath
import argparse,hashlib,json,re,shutil,tempfile,os,sys
ROOT=Path(__file__).resolve().parents[1]
def catalog(root=ROOT):return json.loads((root/'catalog.json').read_text())['packages']
def select(name,root=ROOT):
    if not re.fullmatch(r'atlas-[a-z0-9-]+',name):raise ValueError('Invalid package name')
    matches=[p for p in catalog(root) if p['name']==name]
    if len(matches)!=1:raise ValueError('Unknown or duplicate package name')
    expected=PurePosixPath('skills')/name
    if matches[0]['path']!=str(expected):raise ValueError('Invalid catalog package path')
    return root/str(expected)
def verify(folder):
    folder=Path(folder)
    if folder.is_symlink():raise ValueError('Package directory cannot be a symlink')
    meta=json.loads((folder/'package.json').read_text())
    manifest=meta.get('files',{})
    if not manifest or 'SKILL.md' not in manifest:raise ValueError('Missing file manifest or skill entrypoint')
    for rel,digest in manifest.items():
        posix=PurePosixPath(rel)
        if posix.is_absolute() or '..' in posix.parts or '\\' in rel or str(posix)!=rel:raise ValueError('Unsafe manifest path')
        path=folder/rel
        relative_parts=PurePosixPath(rel).parts
        if any((folder/Path(*relative_parts[:i])).is_symlink() for i in range(1,len(relative_parts)+1)):raise ValueError('Symlinks are not allowed in packages')
        if not path.is_file() or not path.resolve().is_relative_to(folder.resolve()):raise ValueError('Missing or escaped file')
        if hashlib.sha256(path.read_bytes()).hexdigest()!=digest:raise ValueError('File integrity mismatch: '+rel)
    allfiles=set()
    for p in folder.rglob('*'):
        if p.is_symlink():raise ValueError('Symlinks are not allowed in packages')
        if p.is_file():allfiles.add(str(p.relative_to(folder)))
    if allfiles!=set(manifest)|{'package.json'}:raise ValueError('Unmanifested or missing files')
    return meta

def install(name,dest,root=ROOT):
    source=select(name,root);verify(source);dest=Path(dest).expanduser().resolve();target=dest/name
    if os.path.lexists(target):raise ValueError('Destination already exists; nothing overwritten')
    dest.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.atlas-stage-',dir=dest) as staging:
        staged=Path(staging)/name;shutil.copytree(source,staged);verify(staged)
        # Reserve the target to prevent replacing a concurrently created package.
        target.mkdir(exist_ok=False)
        try:
            for p in staged.iterdir():shutil.move(str(p),str(target/p.name))
            verify(target)
        except Exception:
            # This target was created exclusively by this invocation.
            shutil.rmtree(target);raise
    return target

def terms(value):
    words=set(re.findall(r'[^\W_]+',value.casefold()))
    for word in list(words):
        if re.fullmatch(r'[א-ת]+',word) and len(word)>3 and word[0] in 'הבכלומש':words.add(word[1:])
    return words

def search(query,root=ROOT,limit=10):
    words=terms(query)
    if not words:return []
    found=[]
    for p in catalog(root):
        title=p['name']+' '+p['title'];body=' '.join(p[k] for k in ['description','trigger','example','category'])+' '+' '.join(p.get('aliases',[]))
        ts=terms(title);bs=terms(body)
        score=3*len(words&ts)+len(words&bs)
        if query.casefold() in title.casefold():score+=6
        if score:found.append((score,p))
    return [p for _,p in sorted(found,key=lambda x:(-x[0],x[1]['name']))[:limit]]

def main():
    parser=argparse.ArgumentParser(description=__doc__);sub=parser.add_subparsers(dest='command',required=True)
    sub.add_parser('list');s=sub.add_parser('search');s.add_argument('query');s.add_argument('--limit',type=int,default=10)
    for n in ['show','verify']:
        q=sub.add_parser(n);q.add_argument('name')
    i=sub.add_parser('install');i.add_argument('name');i.add_argument('--dest',required=True,help='Explicit destination; no implicit global activation')
    args=parser.parse_args()
    try:
        if args.command in ['list','search']:
            packages=catalog() if args.command=='list' else search(args.query,limit=max(1,args.limit))
            for p in packages:print(p['name']+' — '+p['description'])
            if not packages:print('No catalog match. Try a specific task or inspect catalog.json.')
        elif args.command=='show':print((select(args.name)/'README.md').read_text())
        elif args.command=='verify':print(json.dumps(verify(select(args.name)),indent=2))
        else:print('Installed and byte-verified: '+str(install(args.name,args.dest)))
    except (ValueError,OSError,KeyError,json.JSONDecodeError) as exc:
        print('Atlas: '+str(exc),file=sys.stderr);return 1
    return 0
if __name__=='__main__':raise SystemExit(main())
