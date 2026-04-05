# MiroFish Project Overview
- Purpose: multi-agent prediction/simulation engine that builds a digital world from uploaded materials and returns prediction reports.
- Tech stack: root Node.js scripts, frontend in Vue 3 + Vite, backend in Python Flask with uv for environment/dependency management.
- Runtime expectations from README: Node.js >=18, Python >=3.11 and <=3.12, uv latest.
- Important env vars loaded from repository root `.env`: `LLM_API_KEY`, `LLM_BASE_URL`, `LLM_MODEL_NAME`, `ZEP_API_KEY`.
- Entrypoints: `npm run dev` from repo root starts backend and frontend together; `npm run backend` starts Flask backend via `uv run python run.py`; `npm run frontend` starts Vite dev server.
- Main service ports: frontend 3000, backend 5001.
- Rough structure: `frontend/` Vue app, `backend/` Flask app and services, `locales/` language resources, `static/` assets, root scripts in `package.json`.
- Deployment paths documented: source deployment and Docker via `docker compose up -d`.