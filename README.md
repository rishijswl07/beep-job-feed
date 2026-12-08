# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

## Backend track
Run: `pip install -r requirements.txt pytest && pytest -q && python app.py`
Try: `GET /jobs?city=Pune&q=analyst` (optional `fresher_only=false`). Deploy: `gunicorn app:app` (see Procfile).
