from fastapi import APIRouter
from schemas.planner import PlannerResponse
from services.planner_agent import generate_test_cases
from services.ranker_agent import rank_tes_cases

router = APIRouter()

@router.get("/plan", response_model=PlannerResponse)
def plan():
    candidates = generate_test_cases()
    top_cases = rank_tes_cases(candidates)
    return PlannerResponse(candidate_test_cases=candidates, top_test_cases=top_cases)