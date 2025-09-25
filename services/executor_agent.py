#Implementation of Executor Agent Mock
import random
from utils.artifacts import save_artifact

def execute_test_case(test_case: str):
    #Simulate pass/fail
    status = random.choice(["passed", "failed"])

    #Save dummy srtifcats
    console_log = save_artifact(f"{test_case}_console.log", "Console log placeholder")
    screenshot = save_artifact(f"{test_case}_screenshot.png", "Fake screenshot placeholder")

    return {
        "test_case": test_case,
        "status": status,
        "artifacts": [console_log, screenshot]
    }