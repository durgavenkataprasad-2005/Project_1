from fastapi import APIRouter
from ..main import ai_service
from ..models import Feedback, InterviewRequest
router = APIRouter()

@router.post('/feedback', response_model=Feedback)
async def feedback(request: InterviewRequest) -> Feedback:
    return await ai_service.evaluate_answer(request.category, request.answer)

@router.get('/recommendations')
async def recommendations() -> dict[str, list[dict[str, str]]]:
    return {'items': [{'title': 'Design a notification system', 'category': 'Technical interview', 'duration': '25 min'}, {'title': 'Tell me about a conflict', 'category': 'HR interview', 'duration': '15 min'}]}
