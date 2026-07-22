from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import get_settings
from .models import HealthResponse
from .services import AIService, FirebaseService

settings = get_settings()
ai_service = AIService(settings)
firebase_service = FirebaseService(settings)
app = FastAPI(title=settings.app_name, version='1.0.0', description='Interview preparation platform API')
app.add_middleware(CORSMiddleware, allow_origins=[origin.strip() for origin in settings.cors_origins.split(',')], allow_credentials=True, allow_methods=['*'], allow_headers=['*'])
from .routers import auth, interviews, resume, admin
app.include_router(auth.router, prefix='/api/auth', tags=['authentication'])
app.include_router(interviews.router, prefix='/api/interviews', tags=['interviews'])
app.include_router(resume.router, prefix='/api/resume', tags=['resume'])
app.include_router(admin.router, prefix='/api/admin', tags=['admin'])

@app.get('/api/health', response_model=HealthResponse)
async def health() -> HealthResponse:
    return HealthResponse(status='ok', service=settings.app_name, ai_mode=ai_service.mode)
