# Style and Conventions
- Backend uses Python/Flask with an application factory (`create_app`) and configuration from `backend/app/config.py`.
- Environment configuration is centralized in root `.env`, loaded by backend config.
- Frontend uses Vue 3 + Vite with standard npm scripts.
- README is the primary operational source of truth for setup and run commands.
- No repo-local Codex/AGENTS/CLAUDE guidance files were found during onboarding.
- Naming in backend appears module/service-oriented (`services`, `api`, `models`, `utils`).