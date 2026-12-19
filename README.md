# Draft Day

A browser party game about what is biggest: most followed, most streamed, most looked up.

- `index.html` is the whole game in one file (the blind-ranking version). Open it in a browser to play. It is also the home page of the GitHub Pages site.
- `template_rank.html` is its source. `python3 build.py template_rank.html index.html` fills in the Wikipedia data from `data.json` and writes `index.html`.
- `draft.html` is the earlier daily-draft version, built from `template.html` with `python3 build.py template.html draft.html`.
- `fetch.py` and `cats.json` download 2025 Wikipedia page-view totals into `data.json`.
- `template_blitz.html` and `blitz.html` are the fast version: `python3 build.py template_blitz.html blitz.html`.
- `archive/` holds earlier looks and daily modes.

## Versions

- `v7-daily-draft`: the daily is a three-round draft against three bots with one scout per round. Friends mode is a turn-based draft on one laptop. Saved as the branch `v7-daily-draft`.
- Fast version (branch `blitz`): the daily is seven boards of ten seconds each. You and three rivals pick in secret at the same moment, and shared picks split their points.
- Blind ranking (branch `blind-rank`): five boards a day. Tiles arrive one at a time and you lock each into your top five before seeing the next. Right spot scores 20, one spot off scores 10, and you get one peek per game. No bots. Your points place you on the day's draft board against everyone else who played: the best score is the #1 overall pick. Scores are kept in the Claude artifact's shared database (`scores/<user id>` with the day, points and running totals); 40 seeded sample players fill the board in the prototype. On the GitHub Pages site there is no shared database, so the board there is the sample players plus you.

## Data

Wikipedia lookups are 2025 page views from the Wikimedia pageviews API. Follower, stream, sales, restaurant and sports numbers come from Wikipedia's lists, read in December 2026, and have not been checked against a second source.

## Shared draft board (Firebase)

The daily draft board can rank real players against each other through a Firebase Realtime Database.

- `FB_URL` near the top of the script in `template_rank.html` holds the database address. Empty means the board is sample players only.
- `database.rules.json` is pasted into the database's Rules tab. Anyone can read one day's scores and add one score per device per day. Scores can't be changed or deleted, and no names are stored.
- A score is saved at `draftday/scores/<date>/<random device id>` as `{pts, cum[5], at}`.
- Once the database answers, the daily board is real players only. If it can't be reached, the game falls back to sample players.
- The rules file also carries the Price Tag game's `rooms` block, because both games share one Firebase project and pasting rules replaces the whole file.
