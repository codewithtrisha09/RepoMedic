from fastapi.testclient import TestClient
from app.main import create_app
from pathlib import Path

def test_dashboard_lists(tmp_path):
    client=TestClient(create_app(tmp_path))
    assert client.get('/repositories').json()==[]
    assert client.get('/tasks').json()==[]
    r=client.post('/repositories',json={'kind':'local','source':str(Path('samples/cart').resolve())})
    assert r.status_code==201
    assert client.get('/repositories').json()[0]['id']==r.json()['id']
