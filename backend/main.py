from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agent import agent

app = FastAPI()

# ✅ ALLOW FRONTEND
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class InteractionRequest(BaseModel):
    input: str

@app.post("/log-interaction")
def log_interaction(request: InteractionRequest):
    result = agent.process(request.input)
    return {
        "status": "success",
        "response": result
    }
