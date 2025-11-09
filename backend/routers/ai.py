# backend/routers/ai.py
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import os

# OpenAI SDK v1.x
from openai import OpenAI

router = APIRouter(prefix="/ai", tags=["ai"])

class JournalRequest(BaseModel):
    text: str

def _client():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY not set")
    return OpenAI(api_key=api_key)

@router.post("/summary")
def summarize(req: JournalRequest):
    text = (req.text or "").strip()
    if not text:
        raise HTTPException(status_code=400, detail="Text is required.")
    try:
        client = _client()
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You create concise, masculine, blunt summaries."},
                {"role": "user", "content": f"Summarize this journal in 3 punchy bullet points:\n{text}"}
            ],
            max_tokens=140,
            temperature=0.6,
        )
        summary = resp.choices[0].message.content.strip()
        return {"summary": summary}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
