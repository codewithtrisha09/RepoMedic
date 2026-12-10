import pytest
from app.repair import FIXTURE, Proposal, validate, run_fixture

def proposal(replacement):
    return Proposal(root_cause='Missing key',path='auth.py',original="data['password']",replacement=replacement,explanation='Use safe lookup')

def test_repair():
    assert run_fixture(FIXTURE)['exit_code'] != 0
    assert run_fixture(validate(FIXTURE,proposal("data.get('password')")))['exit_code']==0

def test_reject():
    with pytest.raises(ValueError): validate(FIXTURE,proposal("__import__('os')"))
    with pytest.raises(ValueError): validate(FIXTURE,proposal("data['password']"))
