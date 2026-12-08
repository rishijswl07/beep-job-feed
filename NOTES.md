# NOTES
- Broke: city aliases were case-sensitive ("bangalore" matched, "Bangalore" didn't); min_years used the LAST number, so "0-2 yrs" -> 2 and freshers were dropped; dedupe was case-sensitive and ignored tracking params (utm_source).
- Changed: alias lookup lowercases; min_years uses the FIRST number; dedupe compares company+title+city (lowercased, aliases applied) plus the link with utm_*/ref/gclid/fbclid stripped.
- Added (Backend track): search(jobs, city, role_contains, fresher_only) in jobfeed/feed.py, newest first; Flask app.py serves GET /jobs?city=&q=&fresher_only= as a JSON list.
- Decision to check: the 3-field key in the docstring would merge different posts (e.g. a "Fresher" and a "3-5 years" post for the same company/title/city), so I added the link to the key. 325 posts -> 300 unique -> 206 fresher.
- Threw away: a first idea of keeping only company+title+city as the dedupe key (loses real fresher posts); load() default path is now absolute so it works from any folder.
- Not done: no live deploy yet (no hosting access from my sandbox); no pagination; "Remote" is treated as a city name.
