from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from typing import List, Optional
from schemas.report import TestResult, Report
from services.report_generator import ReportGenerator

router = APIRouter()
templates = Jinja2Templates(directory="templates")  # folder where report.html will live

# Temporary storage for last results (can be replaced later with DB or cache)
_last_results: List[dict] = []

@router.post("/set-results")
def set_results(results: List[dict]):
    """
    Store execution results temporarily to generate a report later.
    """
    global _last_results
    _last_results = results
    return {"status": "results set", "count": len(results)}

@router.post("/generate-report", response_model=Report)
def generate_report_endpoint(execution_results: Optional[List[dict]] = None):
    """
    Generate a comprehensive JSON report.
    If execution_results is not provided, uses the last stored results.
    """
    global _last_results
    data_to_use = execution_results if execution_results is not None else _last_results

    if not data_to_use:
        return {"summary": {"total_tests": 0, "passed": 0, "failed": 0},
                "tests": [],
                "triage_notes": []}

    generator = ReportGenerator()
    report = generator.generate_report(data_to_use)
    return report

@router.get("/report", response_model=Report)
def get_last_report():
    """
    Get JSON report from the last stored execution results.
    """
    global _last_results
    if not _last_results:
        return {"summary": {"total_tests": 0, "passed": 0, "failed": 0},
                "tests": [],
                "triage_notes": []}

    generator = ReportGenerator()
    report = generator.generate_report(_last_results)
    return report

@router.get("/report/html", response_class=HTMLResponse)
def get_report_html(request: Request):
    """
    Render the last report as an HTML page using Jinja2 template.
    """
    global _last_results
    if not _last_results:
        # Handle empty results gracefully
        empty_summary = {"total_tests": 0, "passed": 0, "failed": 0, "execution_time": "0s", "generated_at": "N/A"}
        return templates.TemplateResponse(
            "report.html",
            {"request": request, "summary": empty_summary, "tests": [], "triage_notes": []}
        )

    generator = ReportGenerator()
    report = generator.generate_report(_last_results)

    return templates.TemplateResponse(
        "report.html",
        {
            "request": request,
            "summary": report["summary"],
            "tests": report["tests"],
            "triage_notes": report.get("triage_notes", [])
        }
    )
