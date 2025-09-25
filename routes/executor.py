from fastapi import APIRouter
from schemas.executor import ExecutorRequest, ExecutorResponse
from services.orchestrator import run_executions


router = APIRouter()

@router.post("/execute", response_model=ExecutorResponse)
def execute(request: ExecutorRequest):
    # TODO: add executor logic
    return run_executions(request.test_cases)