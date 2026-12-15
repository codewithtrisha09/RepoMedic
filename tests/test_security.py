import pytest
from app.repository import scan, snapshot
from app.repair import run_fixture, validate, Change, FIXTURES

def test_scan_excludes_secret_and_link(tmp_path):
    (tmp_path/'ok.py').write_text('x = 1')
    (tmp_path/'secret.py').write_text('x = 2')
    (tmp_path/'hidden.py').write_text('api_key = "example-secret"')
    assert {row[0] for row in scan(tmp_path)} == {'ok.py'}

def test_runner_rejects_unvalidated_code():
    with pytest.raises(ValueError):
        run_fixture('import os\\n', 'cart.py')
    with pytest.raises(ValueError):
        run_fixture('import os\n', 'cart.py')

def test_runner_rejects_extra_path():
    with pytest.raises(ValueError):
        run_fixture({'../outside.py':'x=1'}, 'orders')

def test_large_literal_rejected():
    original=FIXTURES['cart.py'][0]
    with pytest.raises(ValueError):
        validate(original,Change(path='cart.py',original='price + quantity',replacement='price * 1000000000'))

def test_scan_rejects_link_parent(tmp_path):
    source=tmp_path/'source'; source.mkdir()
    (source/'a.py').write_text('x=1')
    link=tmp_path/'link'
    try: link.symlink_to(source,target_is_directory=True)
    except OSError: pytest.skip('Symlink privilege unavailable')
    assert scan(link)==[]
    with pytest.raises(ValueError): snapshot(link,tmp_path/'out')
