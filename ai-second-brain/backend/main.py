import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional

# Relative imports
from .memory import MemoryEngine
from .context import ContextAggregator
from .analyzer import Analyzer

app = FastAPI(title="AI Second Brain", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize
memory = MemoryEngine()
aggregator = ContextAggregator(memory)
analyzer = Analyzer()

class ErrorRequest(BaseModel):
    error: str
    code_context: Optional[str] = ""
    language: Optional[str] = "Python"

@app.get("/")
async def root():
    return {"status": "Backend Active"}

@app.post("/analyze-error")
async def analyze_error(req: ErrorRequest):
    try:
        context = aggregator.build(req.error, req.code_context, req.language)
        result = analyzer.analyze(context)
        memory.store(req.error, result)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))