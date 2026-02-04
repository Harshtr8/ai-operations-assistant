from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv

from agents.planner import planner_agent
from agents.executor import executor_agent
from agents.verifier import verifier_agent

# Load environment variables
load_dotenv()

app = FastAPI(
    title="AI Operations Assistant",
    description="Multi-agent GenAI system with Planner, Executor, and Verifier",
    version="1.0.0"
)

# -------------------------
# Request / Response Models
# -------------------------

class RunRequest(BaseModel):
    task: str

class RunResponse(BaseModel):
    status: str
    results: list

# -------------------------
# Routes
# -------------------------

@app.get("/")
def health():
    """
    Health check endpoint
    """
    return {"status": "AI Ops Assistant running"}

from fastapi import HTTPException

@app.post("/run")
def run_task(request: RunRequest):
    try:
        plan = planner_agent(request.task)
        print("PLAN:", plan)

        execution_results = executor_agent(plan)
        print("EXECUTION:", execution_results)

        final_response = verifier_agent(execution_results)
        print("FINAL:", final_response)

        return final_response

    except Exception as e:
        print("RUN ERROR:", e)
        return {
            "status": "error",
            "results": [],
            "message": str(e)
        }