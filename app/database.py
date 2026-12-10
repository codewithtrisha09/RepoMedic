import sqlite3
from contextlib import contextmanager
from pathlib import Path

@contextmanager
def connect(path: Path):
    path.parent.mkdir(parents=True,exist_ok=True)
    db=sqlite3.connect(path,timeout=10); db.row_factory=sqlite3.Row
    try:
        db.execute('PRAGMA foreign_keys=ON')
        db.executescript('''CREATE TABLE IF NOT EXISTS repositories(id TEXT PRIMARY KEY, file_count INTEGER NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
        CREATE TABLE IF NOT EXISTS chunks(repo_id TEXT REFERENCES repositories(id) ON DELETE CASCADE,path TEXT,name TEXT,kind TEXT,start INTEGER,end INTEGER,source TEXT);
        CREATE INDEX IF NOT EXISTS chunks_repo ON chunks(repo_id);
        CREATE TABLE IF NOT EXISTS plans(id TEXT PRIMARY KEY,repo_id TEXT REFERENCES repositories(id),issue TEXT,status TEXT,result TEXT,created_at TEXT DEFAULT CURRENT_TIMESTAMP);''')
        yield db; db.commit()
    except Exception: db.rollback(); raise
    finally: db.close()

def search(db, repo_id, query, limit=8):
    import re
    terms=set(re.findall(r'[a-zA-Z_][a-zA-Z_0-9]*',query.lower()))-{'the','a','an','is','in','when','to','and','of','it'}
    ranked=[]
    for row in db.execute('SELECT path,name,kind,start,end,source FROM chunks WHERE repo_id=?',(repo_id,)):
        d=dict(row); path=d['path'].lower(); name=d['name'].lower(); source=d['source'].lower()
        score=sum(5*(t in name)+3*(t in path)+(t in source) for t in terms)
        if score: ranked.append((score,d))
    ranked.sort(key=lambda x:(-x[0],x[1]['kind']=='file',x[1]['path'],x[1]['start']))
    return [{**d,'source':d['source'][:4000],'score':score} for score,d in ranked[:limit]]
