"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, os, re
from urllib.parse import urlsplit, parse_qsl, urlencode, urlunsplit

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

DEFAULT_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "jobs.json")

def load(path=DEFAULT_PATH):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip()
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

TRACKING_PARAMS = {"ref", "source", "gclid", "fbclid"}

def clean_url(url):
    """Drop tracking params (utm_*, ref, ...) so the same link compares equal."""
    parts = urlsplit(url.strip())
    keep = [(k, v) for k, v in parse_qsl(parts.query)
            if not k.lower().startswith("utm_") and k.lower() not in TRACKING_PARAMS]
    return urlunsplit((parts.scheme.lower(), parts.netloc.lower(), parts.path.rstrip("/"), urlencode(keep), ""))

def dedupe(jobs):
    """Remove the same post listed twice: same company + title + city (ignoring case)
    AND the same link once tracking params are stripped. The link is part of the key on
    purpose: in the data, different posts share company+title+city but have different
    links and experience levels, and merging them would drop real fresher posts."""
    seen, out = set(), []
    for j in jobs:
        k = (j["company"].strip().lower(), j["title"].strip().lower(),
             normalize_city(j["city"]).lower(), clean_url(j["url"]))
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Clean, filter and sort jobs (newest first).

    city: matched after normalising, case-insensitive ("bangalore" finds Bengaluru).
    role_contains: case-insensitive substring of the job title.
    fresher_only: keep only posts that accept 0-1 years.
    Works on raw or already-cleaned jobs; the input list is not modified.
    """
    want_city = normalize_city(city).lower() if city and city.strip() else None
    needle = role_contains.strip().lower() if role_contains and role_contains.strip() else None
    out = []
    for j in dedupe(jobs):
        if fresher_only and not is_fresher(j):
            continue
        j = dict(j, city=normalize_city(j["city"]))
        if want_city and j["city"].lower() != want_city:
            continue
        if needle and needle not in j["title"].lower():
            continue
        out.append(j)
    out.sort(key=lambda j: (j["posted_on"], j["id"]), reverse=True)
    return out
