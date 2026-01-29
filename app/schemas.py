from pydantic import BaseModel
from typing import List, Dict, Optional

class ScamRequest(BaseModel):
    message: str
    source: Optional[str] = None

class ScamResponse(BaseModel):
    scam_type: str
    intent: str
    entities: Dict[str, List[str]]
    social_engineering_tactics: List[str]
    language: str
    confidence_score: float
