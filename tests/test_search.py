from jobfeed.feed import load, search, fresher_feed, normalize_city, min_years, dedupe
from app import app


def test_min_years_formats():
    assert min_years("0 to 1 year") == 0
    assert min_years("Freshers welcome") == 0
    assert min_years("Internship") == 0
    assert min_years("2+ years") == 2


def test_dedupe_keeps_distinct_posts():
    a = {"company": "A", "title": "T", "city": "Pune", "url": "https://x/1"}
    b = {"company": "A", "title": "T", "city": "Pune", "url": "https://x/2"}
    assert len(dedupe([a, b])) == 2


def test_search_filters_and_sorts():
    jobs = load()
    r = search(jobs, city="bangalore", role_contains="ANALYST")
    assert r and all(j["city"] == "Bengaluru" and "analyst" in j["title"].lower() for j in r)
    assert [j["posted_on"] for j in r] == sorted((j["posted_on"] for j in r), reverse=True)
    assert all(j["city"] == "Pune" for j in search(jobs, city="PUNE"))


def test_search_fresher_only_flag():
    jobs = load()
    assert len(search(jobs, fresher_only=False)) > len(search(jobs))
    assert search(jobs) == sorted(fresher_feed(jobs), key=lambda j: (j["posted_on"], j["id"]), reverse=True)


def test_search_does_not_mutate_input():
    jobs = load()
    snapshot = [dict(j) for j in jobs]
    search(jobs, city="Pune")
    assert jobs == snapshot


def test_endpoint():
    c = app.test_client()
    r = c.get("/jobs?city=Pune&q=analyst")
    assert r.status_code == 200
    data = r.get_json()
    assert isinstance(data, list) and all(j["city"] == "Pune" for j in data)
    assert c.get("/jobs?city=Nowhere").get_json() == []
