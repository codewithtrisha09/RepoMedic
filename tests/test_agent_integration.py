import pytest
pytest.importorskip('langgraph')
pytest.importorskip('langgraph.checkpoint.sqlite')
from fastapi.testclient import TestClient
from app.main import create_app
from app import repair, llm
from pathlib import Path

def test_retry_and_restart(tmp_path, monkeypatch):
    responses=iter(["data.get('password', 'default')", "data.get('password')"])
    def propose(issue,context,feedback):
        return repair.Proposal(path='auth.py',original="data['password']",replacement=next(responses),root_cause='missing key',explanation='lookup')
    monkeypatch.setattr(repair,'propose',propose)
    root=tmp_path/'runtime'; client=TestClient(create_app(root))
    rid=client.post('/repositories',json={'kind':'local','source':str(Path('samples/login').resolve())}).json()['id']
    client.post(f'/repositories/{rid}/index')
    task=client.post(f'/repositories/{rid}/tasks',json={'issue':'login password missing','consent_to_send_public_or_synthetic_code':True}).json()
    assert task['status']=='awaiting_approval'
    tid=task['id']; url=f'/tasks/{tid}/approval'
    first=task['patch']['id']
    client=TestClient(create_app(root))
    assert client.get(f'/tasks/{tid}').json()['patch']['id']==first
    task=client.post(url,json={'patch_id':first,'approve':True}).json()
    assert task['status']=='awaiting_approval' and task['attempts']==1
    assert client.post(url,json={'patch_id':first,'approve':True}).status_code==409
    task=client.post(url,json={'patch_id':task['patch']['id'],'approve':True}).json()
    assert task['status']=='complete' and task['attempts']==2
