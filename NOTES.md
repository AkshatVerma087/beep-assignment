# Notes

**What broke:** `min_years` read the wrong number from ranges, so "0-2 yrs" and "1-3 years" were treated as 2 and 3 years and freshers were dropped. City aliases and dedupe were case-sensitive, so "Bangalore" and "PUNE" were not normalized and "DATA ANALYST" vs "Data Analyst" were counted as two posts.

**What I changed:** `min_years` now takes the lowest (first) number. `normalize_city` lowercases the city before the alias lookup and title-cases anything else. `dedupe` keys on the lowercased company, title and normalized city.
Added `search(jobs, city, role_contains, fresher_only=True)`, which dedupes and does case-insensitive city and title matching. It is served by FastAPI at `GET /jobs?city=Pune&q=analyst`. Both parameters are optional and results are sorted newest first by `posted_on`. `/` redirects to `/docs`.

**Thrown away:** I did not do the frontend track and chose the backend track instead. I did not dedupe on URL, because the title, company and city key already covers posts that differ only in tracking parameters.
