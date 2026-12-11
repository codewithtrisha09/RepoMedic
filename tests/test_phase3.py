import pytest
from app.repair import FIXTURES, Proposal, validate, run_fixture, fixture_for

@pytest.mark.parametrize('name,old,new', [('cart.py','price + quantity','price * quantity'),('calculator.py','a / b','a / b if b != 0 else None'),('inventory.py','stock > requested','stock >= requested')])
def test_new_fixture(name,old,new):
    source=FIXTURES[name][0]
    p=Proposal(path=name,original=old,replacement=new,root_cause='fixture bug',explanation='repair')
    assert run_fixture(source,name)['exit_code'] != 0
    assert run_fixture(validate(source,p),name)['exit_code']==0

def test_fixture_identity(tmp_path):
    (tmp_path/'cart.py').write_text(FIXTURES['cart.py'][0])
    assert fixture_for(tmp_path)=='cart.py'
    (tmp_path/'extra.py').write_text('pass')
    assert fixture_for(tmp_path) is None

def test_signature_rejected():
    p=Proposal(path='cart.py',original='price, quantity',replacement='price=1, quantity=2',root_cause='x',explanation='x')
    with pytest.raises(ValueError): validate(FIXTURES['cart.py'][0],p)
