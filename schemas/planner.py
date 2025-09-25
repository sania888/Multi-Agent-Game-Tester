from pydantic import BaseModel
from typing import List

class PlannerResponse(BaseModel):
    candidate_test_cases: List[str]
    top_test_cases: List[str]
