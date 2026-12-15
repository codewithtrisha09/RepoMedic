import json
from uuid import uuid4
from fastapi.testclient import TestClient
from app.main import create_app
from app.database import connect
from app.repair import event

def test_timestamp():
    assert event('lifecycle',{'status':'resumed'})['timestamp'].endswith('+00:00')

def test_interrupted_execution(tmp_path):
    create_app(tmp_path)
    tid=str(uuid4())
    with connect(tmp_path/'repomedic.sqlite3') as db:
        db.execute('INSERT INTO repair_tasks VALUES (?,?)',(tid,json.dumps({'id':tid,'status':'running','history':[],'attempts':0})))
    c=TestClient(create_app(tmp_path))
    t=c.get('/tasks/'+tid).json()
    assert t['status']=='failed' and t['history'][-1]['lifecycle']['status']=='interrupted'
    assert c.post('/tasks/'+tid+'/resume').status_code==409
