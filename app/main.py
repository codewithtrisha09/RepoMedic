import os
import shutil
import subprocess
from pathlib import Path
from uuid import uuid4, UUID
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Query
from .database import connect, search
from .repository import ingest, scan
from .schemas import RepositoryInput, PlanInput
from . import llm
load_dotenv()

def create_app(data=None):
    root=Path(data or os.getenv('REPOMEDIC_DATA','.runtime')).resolve(); database=root/'repomedic.sqlite3'
    app=FastAPI(title='RepoMedic Phase 4.1 preview',version='0.4.1')
    def require(db,rid):
        row=db.execute('SELECT * FROM repositories WHERE id=?',(str(rid),)).fetchone()
        if not row: raise HTTPException(404,'Repository not found')
        return dict(row)
    @app.get('/health')
    def health(): return {'status':'ok'}
    @app.get('/repositories')
    def list_repositories():
        with connect(database) as db:
            return [dict(r) for r in db.execute('SELECT * FROM repositories ORDER BY created_at DESC')]
    @app.post('/repositories',status_code=201)
    def create(body:RepositoryInput):
        rid=str(uuid4()); target=root/'snapshots'/rid
        try:
            count=ingest(body.source,target,body.kind=='github')
            with connect(database) as db: db.execute('INSERT INTO repositories(id,file_count) VALUES (?,?)',(rid,count))
        except (ValueError,OSError,subprocess.SubprocessError) as exc:
            shutil.rmtree(target,ignore_errors=True); raise HTTPException(400,'Repository import failed: '+(str(exc) if isinstance(exc,ValueError) else type(exc).__name__)) from None
        return {'id':rid,'file_count':count}
    @app.get('/repositories/{rid}')
    def get(rid:UUID):
        with connect(database) as db: return require(db,rid)
    @app.post('/repositories/{rid}/index')
    def index(rid:UUID):
        with connect(database) as db:
            require(db,rid); rows=scan(root/'snapshots'/str(rid)); db.execute('DELETE FROM chunks WHERE repo_id=?',(str(rid),)); db.executemany('INSERT INTO chunks VALUES (?,?,?,?,?,?,?)',[(str(rid),*r) for r in rows]); return {'chunks':len(rows)}
    @app.get('/repositories/{rid}/files')
    def files(rid:UUID):
        with connect(database) as db:
            require(db,rid); return [dict(r) for r in db.execute("SELECT path,start,end FROM chunks WHERE repo_id=? AND kind='file' ORDER BY path",(str(rid),))]
    @app.get('/repositories/{rid}/search')
    def find(rid:UUID,q:str=Query(min_length=1,max_length=500)):
        with connect(database) as db: require(db,rid); return search(db,str(rid),q)
    @app.post('/repositories/{rid}/plans')
    def create_plan(rid:UUID,body:PlanInput):
        if not body.consent_to_send_public_or_synthetic_code: raise HTTPException(400,'Explicit consent required: free-tier Gemini may use submitted data under its data policy. Public or synthetic code only.')
        with connect(database) as db: require(db,rid); context=search(db,str(rid),body.issue)
        if not context: raise HTTPException(400,'No matching indexed context; index first or refine issue')
        pid=str(uuid4())
        try: result=llm.plan(body.issue,context)
        except llm.ProviderError as exc:
            with connect(database) as db: db.execute('INSERT INTO plans(id,repo_id,issue,status,result) VALUES (?,?,?,?,?)',(pid,str(rid),body.issue,'paused' if exc.status==429 else 'failed',str(exc)))
            raise HTTPException(exc.status,{'plan_id':pid,'message':str(exc)}) from None
        with connect(database) as db: db.execute('INSERT INTO plans(id,repo_id,issue,status,result) VALUES (?,?,?,?,?)',(pid,str(rid),body.issue,'complete',result.model_dump_json()))
        return {'id':pid,'plan':result}
    from .repair import register
    register(app, root, database)
    return app
app=create_app()
