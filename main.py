from fastapi import FastAPI
from routes.planner import router as planner_router
from routes.executor import router as executor_router
from routes.report import router as report_router
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv
import os

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

app = FastAPI(title="Multi-Agent Game Tester POC")

app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
#Include routers from different modules
app.include_router(planner_router, prefix="/planner", tags=["Planner"])
app.include_router(executor_router, prefix="/executor", tags=["Executor"])
app.include_router(report_router, prefix="/report", tags=["Report"])

@app.get("/")
def root():
    return {"message": "Welcome to the Multi-Agent Game Tester POC API"}