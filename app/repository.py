"""Read-only source ingestion into a filtered, managed snapshot."""
import ast
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import urlsplit

ALLOWED = {'.py', '.md', '.txt', '.toml', '.cfg', '.ini'}
SKIP = {'.git', '.venv', 'venv', '__pycache__', 'node_modules', 'build', 'dist'}
SECRET = re.compile(r'(?i)(secret|credential|password|private[_-]?key|token|\.env)')
CONTENT_SECRET = re.compile(r'(?i)(-----BEGIN [A-Z ]*PRIVATE KEY-----|AIza[\w-]{30,}|gh[pousr]_[\w]{20,}|github_pat_[\w_]{20,}|AQ[\w-]{35,}|AKIA[A-Z0-9]{16}|(?:api[_-]?key|password|secret|token)\s*[:=]\s*[\"\'][^\"\'\n]{4,})')

def linked(p: Path) -> bool:
    return p.is_symlink() or bool(getattr(p.lstat(), 'st_file_attributes', 0) & 1024)

def safe_chain(p: Path) -> bool:
    return not any(linked(x) for x in (p, *p.parents) if x.exists() or x.is_symlink())

def snapshot(source: Path, target: Path):
    if not source.is_dir() or not safe_chain(source.absolute()):
        raise ValueError('Source must be a real directory')
    if target.resolve().is_relative_to(source.resolve()):
        raise ValueError('Workspace cannot be inside source')
    target.mkdir(parents=True, exist_ok=False)
    total = 0
    count = 0
    for root, dirs, files in os.walk(source, followlinks=False):
        base = Path(root)
        dirs[:] = sorted(d for d in dirs if d.lower() not in SKIP and not d.startswith('.') and not SECRET.search(d) and not linked(base / d))
        for name in sorted(files):
            p = base / name
            if name.startswith('.') or SECRET.search(name) or p.suffix.lower() not in ALLOWED or linked(p) or not p.is_file():
                continue
            if p.stat().st_size > 256_000:
                continue
            with p.open('rb') as f:
                raw = f.read(256_001)
            if len(raw) > 256_000 or b'\x00' in raw:
                continue
            try: text = raw.decode('utf-8')
            except UnicodeError: continue
            if CONTENT_SECRET.search(text): continue
            total += len(raw); count += 1
            if total > 10_000_000 or count > 1000:
                raise ValueError('Repository exceeds snapshot limits')
            out = target / p.relative_to(source)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(raw)
    if not any(target.rglob('*.py')):
        raise ValueError('No eligible Python source found')
    return count

def ingest(source: str, target: Path, remote: bool):
    if not remote:
        return snapshot(Path(source).expanduser(), target)
    u = urlsplit(source)
    if u.scheme != 'https' or u.netloc != 'github.com' or u.query or u.fragment or not re.fullmatch(r'/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/?', u.path):
        raise ValueError('Use a public HTTPS GitHub repository URL')
    with tempfile.TemporaryDirectory() as tmp:
        env = {**os.environ, 'GIT_TERMINAL_PROMPT':'0', 'GIT_CONFIG_NOSYSTEM':'1', 'GIT_CONFIG_GLOBAL':os.devnull}
        subprocess.run(['git','-c','core.hooksPath='+os.devnull,'-c','credential.helper=','clone','--depth','1','--no-recurse-submodules','--',source,str(Path(tmp)/'repo')], check=True, timeout=90, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return snapshot(Path(tmp)/'repo', target)

class Symbols(ast.NodeVisitor):
    def __init__(self): self.scope=[]; self.items=[]
    def visit_symbol(self,node):
        name='.'.join(self.scope+[node.name]); self.items.append((name,type(node).__name__,min([node.lineno]+[d.lineno for d in node.decorator_list]),node.end_lineno))
        self.scope.append(node.name); self.generic_visit(node); self.scope.pop()
    visit_FunctionDef=visit_AsyncFunctionDef=visit_ClassDef=visit_symbol

def scan(root: Path):
    rows=[]
    for p in sorted(root.rglob('*')):
        if not p.is_file() or not safe_chain(p) or any(part.startswith('.') or SECRET.search(part) or part.lower() in SKIP for part in p.relative_to(root).parts) or p.suffix.lower() not in ALLOWED or p.stat().st_size > 256_000: continue
        try: text=p.read_text(encoding='utf-8')
        except (UnicodeError, OSError): continue
        if CONTENT_SECRET.search(text): continue
        path=p.relative_to(root).as_posix(); lines=text.splitlines()
        rows.append((path,'','file',1,len(lines),text))
        if p.suffix=='.py':
            try: tree=ast.parse(text)
            except SyntaxError: continue
            visitor=Symbols(); visitor.visit(tree)
            for name,kind,start,end in visitor.items:
                rows.append((path,name,kind,start,end,'\n'.join(lines[start-1:end])))
    return rows
