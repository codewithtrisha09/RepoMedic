from fastapi.testclient import TestClient
from app.main import create_app
from app import llm
from app.schemas import InvestigationPlan

def test_workflow(tmp_path,monkeypatch):
    src=tmp_path/'source'; src.mkdir(); original='def login(data):\n    return data["password"]\n'; (src/'auth.py').write_text(original); (src/'.env').write_text('SECRET=abc'); (src/'credentials.py').write_text('x=1')
    c=TestClient(create_app(tmp_path/'data')); r=c.post('/repositories',json={'kind':'local','source':str(src)}); assert r.status_code==201; rid=r.json()['id']; base=f'/repositories/{rid}'
    assert c.post(base+'/index').json()['chunks']==2
    assert [x['path'] for x in c.get(base+'/files').json()]==['auth.py']
    assert c.get(base+'/search',params={'q':'login'}).json()[0]['name']=='login'
    assert c.post(base+'/plans',json={'issue':'login'}).status_code==400
    monkeypatch.setattr(llm,'plan',lambda issue,context: InvestigationPlan(issue_summary=issue,suspected_files=['auth.py'],relevant_functions=['login'],investigation_steps=['Inspect login'],missing_information=[],possible_test_cases=['Missing password']))
    assert c.post(base+'/plans',json={'issue':'login','consent_to_send_public_or_synthetic_code':True}).status_code==200
    assert (src/'auth.py').read_text()==original
    monkeypatch.setattr(llm,'plan',lambda *a: (_ for _ in ()).throw(llm.ProviderError(429,'quota')))
    assert c.post(base+'/plans',json={'issue':'login','consent_to_send_public_or_synthetic_code':True}).status_code==429

def test_invalid(tmp_path):
    c=TestClient(create_app(tmp_path/'data')); assert c.post('/repositories',json={'kind':'github','source':'https://evil.com/a/b'}).status_code==400
    assert c.get('/repositories/../../etc').status_code==404
