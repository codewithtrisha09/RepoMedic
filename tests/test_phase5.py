import json
from uuid import uuid4
from fastapi.testclient import TestClient
from app.main import create_app
from app.database import connect
from app import repair, llm
import pytest


def test_export(tmp_path):
    client=TestClient(create_app(tmp_path))
    tid,pid=str(uuid4()),str(uuid4())
    diff='--- a/cart.py\n+++ b/cart.py\n@@ -1 +1 @@\n-old\n+new\n'
    client.get('/tasks')
    with connect(tmp_path/'repomedic.sqlite3') as db:
        db.execute('INSERT INTO repair_tasks VALUES (?,?)',(tid,json.dumps({'history':[{'proposal':{'id':pid,'diff':diff}}]})))
    response=client.get(f'/tasks/{tid}/patches/{pid}/diff')
    assert response.status_code==200 and response.text==diff
    assert 'attachment' in response.headers['content-disposition']
    assert client.get(f'/tasks/{tid}/patches/{uuid4()}/diff').status_code==404


def test_pause_resume_and_budget(tmp_path,monkeypatch):
    pytest.importorskip('langgraph.checkpoint.sqlite')
    calls=[]
    def propose(issue,context,feedback):
        calls.append(feedback)
        if len(calls)==1: raise llm.ProviderError(429,'quota')
        return repair.demo_propose('cart.py',0)
    monkeypatch.setattr(repair,'propose',propose)
    c=TestClient(create_app(tmp_path))
    rid=c.post('/repositories',json={'kind':'local','source':'samples/cart'}).json()['id']
    c.post(f'/repositories/{rid}/index')
    t=c.post(f'/repositories/{rid}/tasks',json={'issue':'cart total price quantity','consent_to_send_public_or_synthetic_code':True}).json()
    assert t['status']=='paused' and t['attempts']==0
    c=TestClient(create_app(tmp_path))
    url=f"/tasks/{t['id']}"
    t=c.post(url+'/resume').json()
    for i in range(3):
        assert t['status']=='awaiting_approval'
        t=c.post(url+'/approval',json={'patch_id':t['patch']['id'],'approve':True}).json()
        assert t['attempts']==i+1
    assert t['status']=='failed' and len(calls)==4
    assert c.post(url+'/resume').status_code==409
