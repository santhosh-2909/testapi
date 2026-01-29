from fastapi import FastAPI, HTTPException
from app.schemas import ScamRequest, ScamResponse
from app.extractor import analyze_message

app = FastAPI(title="Agentic Honey-Pot API")

@app.post("/analyze", response_model=ScamResponse)
async def analyze_scam(request: ScamRequest):
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Empty message")

    return analyze_message(request.message)
