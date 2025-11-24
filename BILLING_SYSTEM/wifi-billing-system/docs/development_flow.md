# Development Flow — WiFi Billing System

This document describes the development workflow, conventions, and how you can remind or request tasks. Use this as a cheat-sheet when working with the project or asking me to continue work.

## Purpose
- Keep work incremental, testable and reviewable.
- Provide clear handoffs and checkpoints so you can remind me of unfinished items.

## High-level phases
1. Setup & skeleton
   - Create virtual environment, install dependencies, add `.env` file.
   - Ensure `uvicorn backend.main:app --reload` starts without import errors.
2. Core features (iterative)
   - Auth: user model, registration, login, JWT tokens, password hashing.
   - Users & Devices: CRUD, device assignment, device metadata.
   - Access control: `AccessSession` lifecycle (start, extend, pause, end).
   - Payments: Payment model, provider integration (Mpesa), callbacks, reconciliation.
   - Admin: stats, logs, manual actions, system configuration.
3. Testing & CI
   - Add unit tests per router/service.
   - Add a simple CI job to run pytest on PRs.
4. Deploy
   - Dockerfile (optional), environment variables, and deployment instructions.

## Branching & commits
- Work in short-lived branches named like `feature/auth-register` or `fix/mpesa-callback`.
- Make small commits with descriptive messages: `auth: add register endpoint and validation`.

## File & code conventions
- Put routers under `backend/routers/` (one router per file).
- Business logic lives in `backend/services/` and models in `backend/models/`.
- Utilities (hashing, jwt, helpers) go in `backend/utils/`.
- Use package-qualified imports (`from backend.database import get_db`) — the repo runs with `uvicorn backend.main:app`.

## Testing
- Add pytest tests under `tests/` and keep them fast.
- Run tests with `pytest -q` and fix failures before merging.

## How to request work / remind me
When you want me to continue or remind me about something, say one of the following:

- "Start auth" — I will implement the authentication stack (models, router, service, tests).
- "Continue payments" — I will implement the Mpesa service, endpoints, and callback handling.
- "Create .env.example" — I will add a `.env.example` file with recommended keys.
- "Run tests" — paste test output and I will fix failing tests.
- "Patch file X" — tell me the file path and the change you want.

Include these helpful details when you remind me:
- Exact filename(s) to modify (e.g., `backend/routers/auth.py`).
- Desired behavior or example request payload/response.
- Any credentials or environment specifics (never paste real secrets — use placeholders).

Example reminder message:
```
Please implement registration in `backend/routers/auth.py`:
- Accept phone, password
- Create user in DB
- Return JWT using `backend/utils/jwt_handler.py`
```

## Checkpoints I will report after major work
- Files created/edited (paths)
- Tests added/updated and test results
- Commands to run locally and quick verification steps
- Next suggested step

## Quick local commands
```cmd
cd C:\path\to\wifi-billing-system
python -m venv .venv
.venv\Scripts\activate.bat   # (cmd)
pip install -r requirements.txt
python -m uvicorn backend.main:app --reload
pytest -q
```

## Communication style
- I will be concise and action-oriented. When asking for changes, I will provide a small plan and then make edits.
- If something can't be completed (missing secrets, env vars, or system access), I will explain why and provide alternatives.

---
If you want this saved as a `README` in another location, or adjusted for more/less detail, tell me where and I will update it.
