# MiniTube

A quick YouTube-style clone with:
- Python FastAPI backend
- React frontend
- HTTP/JSON communication between them

## Backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

## Frontend

Open `frontend/index.html` in a browser.

The frontend expects the backend on:
- `http://127.0.0.1:8000`
