from services.executor_agent import execute_test_case

def run_executions(test_cases: list[str]):
    # TODO: later call executor agents
    result=[]
    for case in test_cases:
        result.append(execute_test_case(case))
    return {"executed": test_cases, "status": "success"}
