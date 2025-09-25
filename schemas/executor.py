from pydantic import BaseModel
from typing import List

class ExecutorRequest(BaseModel):
    test_cases: List[str]

class ExecutorResult(BaseModel):
    test_case: str
    status: str
    artifacts: List[str]

class ExecutorResponse(BaseModel):
    results: List[ExecutorResult]