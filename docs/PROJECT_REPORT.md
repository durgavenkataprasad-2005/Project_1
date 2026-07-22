# Project report

## Product
Interview Atlas is a preparation workspace that combines resume signal, interview rehearsal, coding practice, analytics, and operational reporting in one focused flow.

## Architecture
The Vite React client owns presentation and route navigation. FastAPI owns typed API contracts and orchestration. `AIService` and `FirebaseService` are explicit adapters: Gemini and Firebase can be enabled with environment variables while local fallback behavior keeps development and CI deterministic.

## Security and operations
Secrets are read from environment variables and excluded from source control. CORS is configured per environment. The CI workflow builds and tests both applications. Vercel serves the client and Render serves the API.

## Next production hardening
Configure Firebase Authentication token verification middleware, replace in-memory fallback persistence with Firestore, add signed Storage upload URLs, and add structured request logging and rate limits at the edge.
