from pydantic import BaseModel, Field
from typing import Literal
class RepositoryInput(BaseModel):
    source: str = Field(min_length=1,max_length=2048)
    kind: Literal['local','github']
class PlanInput(BaseModel):
    issue: str = Field(min_length=1,max_length=2000)
    consent_to_send_public_or_synthetic_code: bool = False
class InvestigationPlan(BaseModel):
    issue_summary: str
    suspected_files: list[str]
    relevant_functions: list[str]
    investigation_steps: list[str]
    missing_information: list[str]
    possible_test_cases: list[str]

class TaskInput(PlanInput):
    mode: Literal["live", "demo"] = "live"
