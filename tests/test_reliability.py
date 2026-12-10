import pytest
from app import llm
from app.repair import FIXTURE, validate, run_fixture, Proposal

def test_incorrect_patch_then_correct():
    def proposal(replacement):
        return Proposal(root_cause='Missing key',path='auth.py',original="data['password']",replacement=replacement,explanation='Test')
    assert run_fixture(validate(FIXTURE,proposal("data.get('password', 'default')")))['exit_code'] != 0
    assert run_fixture(validate(FIXTURE,proposal("data.get('password')")))['exit_code'] == 0

def test_missing_configuration(monkeypatch):
    monkeypatch.delenv('GEMINI_API_KEY',raising=False)
    with pytest.raises(llm.ProviderError) as exc:
        llm.structured('bug',[],Proposal,'test')
    assert exc.value.status == 503
