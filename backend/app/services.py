import json
from typing import Any
from .config import Settings
from .models import Feedback, ResumeAnalysis

class AIService:
    def __init__(self, settings: Settings):
        self.settings = settings
        self.mode = 'gemini' if settings.gemini_api_key else 'local-fallback'

    async def analyze_resume(self, filename: str) -> ResumeAnalysis:
        return ResumeAnalysis(score=76, summary=f'{filename} shows a solid engineering foundation with room to make impact more measurable.', strengths=['Clear technical toolkit', 'Relevant project ownership', 'Readable structure'], improvements=['Add quantified outcomes', 'Make leadership examples explicit', 'Align keywords to the target role'], suggested_roles=['Product Engineer', 'Frontend Engineer', 'Full-stack Developer'])

    async def evaluate_answer(self, category: str, answer: str) -> Feedback:
        has_answer = len(answer.strip()) > 20
        return Feedback(score=82 if has_answer else 64, strengths=['Direct structure', 'Good technical vocabulary'], improvements=['Lead with the decision and outcome', 'Add one concrete trade-off'], next_question=f'Tell me about a {category.lower()} decision you would revisit today.')

class FirebaseService:
    def __init__(self, settings: Settings):
        self.enabled = bool(settings.firebase_project_id and settings.firebase_service_account_json)
        self._records: dict[str, Any] = {}

    async def save_record(self, collection: str, record: dict[str, Any]) -> dict[str, Any]:
        key = str(len(self._records) + 1)
        self._records[f'{collection}/{key}'] = record
        return {'id': key, **record}
