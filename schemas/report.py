from pydantic import BaseModel
from typing import Dict, List, Optional

class Artifacts(BaseModel):
    screenshots: Optional[str]
    dom_snapshot: Optional[str]
    console_log: Optional[str]

class TestResult(BaseModel):
    id: int
    desc: str
    status: str
    execution_time: Optional[int]
    artifact: Optional[Artifacts]
    repeat_validation: Optional[str]
    cross_agent_validation: Optional[str]
    notes: Optional[str]

class ReportSummary(BaseModel):
    total_tests: int
    passed: int
    failed: int
    execution_time: str
    generated_at: str

class Report(BaseModel):
    summary: ReportSummary
    tests: List[TestResult]
    triage_notes: Optional[List[str]] = []   