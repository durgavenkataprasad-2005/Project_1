from fastapi import APIRouter
router = APIRouter()

@router.get('/metrics')
async def metrics() -> dict[str, int]:
    return {'active_candidates': 1248, 'sessions_this_week': 5820, 'completion_rate': 68, 'questions_in_bank': 342}
