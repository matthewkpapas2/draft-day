# Draft Day

A browser party game about what is biggest: most followed, most streamed, most looked up.

- `index.html` is the whole game in one file. Open it in a browser to play.
- `template.html` is the source. `python3 build.py` fills in the Wikipedia data from `data.json` and writes `index.html`.
- `fetch.py` and `cats.json` download 2025 Wikipedia page-view totals into `data.json`.
- `archive/` holds earlier looks and daily modes.

## Versions

- `v7-daily-draft`: the daily is a three-round draft against three bots with one scout per round. Friends mode is a turn-based draft on one laptop.

## Data

Wikipedia lookups are 2025 page views from the Wikimedia pageviews API. Follower, stream, sales, restaurant and sports numbers come from Wikipedia's lists, read in December 2026, and have not been checked against a second source.
