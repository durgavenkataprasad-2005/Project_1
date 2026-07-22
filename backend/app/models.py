from pydantic import BaseModel, Field

class HealthResponse(BaseModel):
    status: str
    service: str
    ai_mode: str

class UserProfile(BaseModel):
    id: str = 'local-user'
    name: str
    email: str
    readiness_score: int = Field(ge=0, le=100, default=78)

class InterviewRequest(BaseModel):
    category: str
    difficulty: str = 'medium'
    answer: str = ''

class Feedback(BaseModel):
    score: int
    strengths: list[str]
    improvements: list[str]
    next_question: str

class ResumeAnalysis(BaseModel):
    score: int
    summary: str
    strengths: list[str]
    improvements: list[str]
    suggested_roles: list[str]
