import os
import uvicorn
from fastapi import FastAPI, Body
from pydantic import BaseModel
from typing import Dict, Any, Optional

from env.models import Action, Observation, Reward
from env.environment import CodeReviewEnvironment

app = FastAPI(title="CodeReviewEnv Server - Hugging Face Spaces Optimized")
env = CodeReviewEnvironment()

# Endpoint Models
class ResetRequest(BaseModel):
    difficulty: Optional[str] = "easy"

class ResetResponse(BaseModel):
    observation: Observation
    info: Dict[str, Any]

class StepResponse(BaseModel):
    observation: Observation
    reward: Reward
    done: bool
    info: Dict[str, Any]

@app.post("/reset", response_model=ResetResponse)
def reset(request: ResetRequest = Body(default=ResetRequest())) -> Dict[str, Any]:
    """Resets the environment and optionally binds specific difficulties."""
    difficulty = request.difficulty if request.difficulty else "easy"
    obs, info = env.reset(difficulty=difficulty)
    return {"observation": obs, "info": info}

@app.post("/step", response_model=StepResponse)
def step(action: Action) -> Dict[str, Any]:
    """Progresses the evaluation environment with the LLM's parsed actions."""
    obs, reward, done, info = env.step(action)
    return {
        "observation": obs,
        "reward": reward,
        "done": done,
        "info": info
    }

@app.get("/state", response_model=ResetResponse)
def state() -> Dict[str, Any]:
    """Exposes the current implicit state natively to standard API metrics."""
    return {"observation": env.state(), "info": {"message": "Current state tracked"}}

@app.get("/")
def health_check():
    """Hugging Face uses root calls to verify if the server is actively serving."""
    return {"status": "ok", "app": "CodeReviewEnv OpenEnv Configuration"}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 7860))
    uvicorn.run("server:app", host="0.0.0.0", port=port, reload=False)
