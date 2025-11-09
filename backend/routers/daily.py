from fastapi import APIRouter
from datetime import date

router = APIRouter(prefix="/daily", tags=["daily"])

@router.get("")
def get_daily():
    return {
        "date": str(date.today()),
        "theme": "Discipline",
        "quote": "The mirror never lies. Neither should you.",
        "challenge": "5 minutes of shadowboxing today.",
        "routine": [
            {"key": "morning_move", "label": "Morning Reset"},
            {"key": "midday_act", "label": "Midday Momentum"},
            {"key": "evening_strength", "label": "Evening Strength"},
            {"key": "night_reflect", "label": "Night Reflection"},
        ],
    }
