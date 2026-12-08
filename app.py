"""GET /jobs?city=Pune&q=analyst  ->  JSON list of jobs, newest first."""
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load()


@app.get("/jobs")
def jobs():
    fresher_only = request.args.get("fresher_only", "true").strip().lower() not in ("false", "0", "no")
    result = search(JOBS, city=request.args.get("city"), role_contains=request.args.get("q"),
                    fresher_only=fresher_only)
    return jsonify(result)


@app.get("/")
def health():
    return jsonify({"status": "ok", "try": "/jobs?city=Pune&q=analyst"})


if __name__ == "__main__":
    app.run(debug=False)
