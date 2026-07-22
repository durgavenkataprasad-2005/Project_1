# Interview Atlas

Interview Atlas is an AI-assisted interview preparation platform for candidates who want a clear signal on what to practice next. The workspace includes resume analysis, mock interviews, coding challenges, HR and technical practice, analytics, reports, and admin metrics.

## Run locally

Requirements: Node.js 22+, Python 3.12+, and npm.

```bash
cp .env.example .env
npm --prefix frontend install
npm --prefix frontend run dev
```

In another terminal:

```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r backend/requirements.txt
python -m uvicorn backend.app.main:app --reload
```

Open `http://localhost:5173`. The app uses deterministic local AI and persistence behavior without credentials. Add Gemini and Firebase values to `.env` to activate cloud integrations as those adapters are connected to production infrastructure.

## Verification

```bash
npm --prefix frontend run build
npm --prefix frontend run test
pytest backend/tests
```

## Deployment

- Frontend: import the repository into Vercel. `vercel.json` provides the build and SPA rewrite.
- Backend: create a Render web service from `render.yaml` and provide the secret environment variables.
- Docker Compose runs both services locally with `docker compose up --build`.

See [docs/API.md](docs/API.md) for endpoint contracts and [docs/PROJECT_REPORT.md](docs/PROJECT_REPORT.md) for the architecture and production hardening notes.
