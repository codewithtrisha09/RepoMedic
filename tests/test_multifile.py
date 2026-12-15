import pytest
from app import repair

def test_bundle():
    p=repair.demo_propose('orders',0)
    updated,diff=repair.prepare(p,repair.ORDER_SOURCES.__getitem__,repair.ORDER_SOURCES,'orders')
    assert len(updated)==2 and '+++ b/orders.py' in diff and '+++ b/pricing.py' in diff
    assert repair.run_fixture(updated,'orders')['exit_code']==0
    assert repair.bundle_hash(updated)==repair.bundle_hash(dict(reversed(list(updated.items()))))

def test_bundle_rejects_invalid_second_file():
    p=repair.demo_propose('orders',0)
    p.changes[1].original='missing'
    with pytest.raises(ValueError): repair.prepare(p,repair.ORDER_SOURCES.__getitem__,repair.ORDER_SOURCES,'orders')

def test_duplicate():
    p=repair.demo_propose('orders',0)
    p.changes[1]=p.changes[0]
    with pytest.raises(ValueError): repair.prepare(p,repair.ORDER_SOURCES.__getitem__,repair.ORDER_SOURCES,'orders')

def test_multi_api(tmp_path):
    pytest.importorskip('langgraph.checkpoint.sqlite')
    from fastapi.testclient import TestClient
    from app.main import create_app
    c=TestClient(create_app(tmp_path))
    rid=c.post('/repositories',json={'kind':'local','source':'samples/orders'}).json()['id']
    c.post(f'/repositories/{rid}/index')
    t=c.post(f'/repositories/{rid}/tasks',json={'issue':'Order subtotal price quantity final total amount fee','mode':'demo'}).json()
    assert t['status']=='awaiting_approval' and len(t['patch']['changes'])==2
    url=f"/tasks/{t['id']}"
    assert c.get(url+'/patches/'+t['patch']['id']+'/diff').text==t['patch']['diff']
    t=c.post(url+'/approval',json={'patch_id':t['patch']['id'],'approve':True}).json()
    assert t['status']=='complete'
