import uvicorn
from fastapi import FastAPI, Request
from pydantic import BaseModel
import difflib
import uuid

app = FastAPI()
sessions = {}

class CodeInput(BaseModel):
    session_id: str | None = None
    code: str
    language: str

class CompanionResponse(BaseModel):
    session_id: str
    feedback: str
    suggestions: list

def mock_analysis(code: str, language: str):
    feedback = f"[Analysis] Your {language} code was received and analyzed."
    suggestions = []
    if "==" in code and "if" in code:
        suggestions.append("Consider using 'is' instead of '==' when comparing to None.")
    if "print(" in code:
        suggestions.append("Use logging instead of print for production code.")
    return feedback, suggestions

@app.post("/analyze", response_model=CompanionResponse)
async def analyze(input: CodeInput):
    session_id = input.session_id or str(uuid.uuid4())
    if session_id not in sessions:
        sessions[session_id] = []
    feedback, suggestions = mock_analysis(input.code, input.language)
    sessions[session_id].append({
        "code": input.code,
        "feedback": feedback,
        "suggestions": suggestions
    })
    return CompanionResponse(session_id=session_id, feedback=feedback, suggestions=suggestions)

@app.get("/history/{session_id}")
async def history(session_id: str):
    return sessions.get(session_id, [])

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000)
