import pytest
from app import repair

def test_scripted_cart():
    first=repair.demo_propose('cart.py',0)
    second=repair.demo_propose('cart.py',1)
    source=repair.FIXTURES['cart.py'][0]
    assert repair.run_fixture(repair.validate(source,first),'cart.py')['exit_code'] != 0
    assert repair.run_fixture(repair.validate(source,second),'cart.py')['exit_code'] == 0

def test_unknown_demo():
    with pytest.raises(ValueError): repair.demo_propose('other.py',0)

def test_demo_api(tmp_path,monkeypatch):
    pytest.importorskip('langgraph.checkpoint.sqlite')
    from fastapi.testclient import TestClient
    from app.main import create_app
    def forbidden(*args,**kwargs): pytest.fail('Live provider called in demo')
    monkeypatch.setattr(repair,'propose',forbidden)
    c=TestClient(create_app(tmp_path/'runtime'))
    rid=c.post('/repositories',json={'kind':'local','source':'samples/cart'}).json()['id']
    c.post(f'/repositories/{rid}/index')
    t=c.post(f'/repositories/{rid}/tasks',json={'issue':'cart total price quantity','mode':'demo'}).json()
    assert t['mode']=='demo' and t['status']=='awaiting_approval'
    url=f"/tasks/{t['id']}/approval"
    first=t['patch']['id']
    t=c.post(url,json={'patch_id':first,'approve':True}).json()
    assert t['status']=='awaiting_approval' and t['attempts']==1
    assert c.post(url,json={'patch_id':first,'approve':True}).status_code==409
    t=c.post(url,json={'patch_id':t['patch']['id'],'approve':True}).json()
    assert t['status']=='complete' and t['attempts']==2 and t['mode']=='demo'
