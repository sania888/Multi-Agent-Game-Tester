import json
import os
from datetime import datetime
from services.analyzer_agent import analyze_results


class ReportGenerator:
    def __init__(self, report_dir="reports") -> None:
        """
        Initializes the report generator.
        :param report_sir: Directory to save reports and artifacts.
        """
        self.report_dir = report_dir
        os.makedirs(report_dir, exist_ok=True)

    def generate_report(self, execution_results: list[dict], triage_notes=None):
        """
        Generates a comprehensive report after analyzing execution results.
        :param execution_results: List of raw test execution reuslts (dicts).
        :param triage_notes: Optional list of triage notes.
        :return: Report Dictionary.
        """

        analyzed = analyze_results(execution_results)

        total_test = len(analyzed)
        passed = sum(1 for t in analyzed if t.get("status") == "passed")
        failed = total_test - passed
        execution_time = sum(t.get("execution_time", 0) for t in analyzed)
        execution_time_str = f"{execution_time // 60}m {execution_time &60}s"


        report = {
            "summary": {
                "total_tests": total_test,
                "passed": passed,
                "failed": failed,
                "execution_time": execution_time_str,
                "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            },
            "tests": analyzed,
            "triage_notes": triage_notes or []
        }
        report_filename = os.path.join(
            self.report_dir,
            f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        )
        with open(report_filename, "w") as f:
            json.dump(report, f, indent=4)

        return report

    # TODO: later add analyzer + artifacts
    #return {"report": {"summary": "Sample report placeholder"}}
