# API reference

Base URL: `http://localhost:8000/api`

- `GET /health` returns service status and active AI mode.
- `GET /auth/me` returns the current candidate profile.
- `POST /resume/analyze` accepts a multipart `file` and returns scoring, strengths, improvements, and suggested roles.
- `POST /interviews/feedback` accepts `{ category, difficulty, answer }` and returns score and next question.
- `GET /interviews/recommendations` returns personalized practice sessions.
- `GET /admin/metrics` returns workspace metrics.

Swagger UI is available at `/docs` when the API is running.
