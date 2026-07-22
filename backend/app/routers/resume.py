from fastapi import APIRouter, File, UploadFile
from ..main import ai_service
from ..models import ResumeAnalysis
router = APIRouter()

@router.post('/analyze', response_model=ResumeAnalysis)
async def analyze_resume(file: UploadFile = File(...)) -> ResumeAnalysis:
    return await ai_service.analyze_resume(file.filename or 'resume.pdf')
