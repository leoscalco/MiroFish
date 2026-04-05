# Done Checklist
- After changes, run the relevant setup/build/test commands available for the affected area.
- For runtime verification, prefer `npm run dev` (or `npm run backend` / `npm run frontend`) and confirm services bind to ports 5001 and 3000.
- If backend dependencies are recreated, ensure uv uses Python 3.11 or 3.12 as required by the README.
- Validate required env vars exist in root `.env`: `LLM_API_KEY` and `ZEP_API_KEY` at minimum.