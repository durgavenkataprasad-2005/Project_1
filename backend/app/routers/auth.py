from fastapi import APIRouter
from ..models import UserProfile
router = APIRouter()

@router.get('/me', response_model=UserProfile)
async def current_user() -> UserProfile:
    return UserProfile(name='Jordan Davis', email='jordan@example.com')
