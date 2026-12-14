# Grind Tracker

A day-by-day tracker for SDE interview prep from 15 Dec 2026 to 31 Jul 2027. It covers DSA, competitive programming, system design, development, DevOps and AI/ML.

## Views

- **Today:** a time-blocked schedule with a tick for each block, the day's Striver problems, and notes.
- **Contests:** upcoming Codeforces, CodeChef, LeetCode and AtCoder contests with live countdowns. Mark each one done or skipped.
- **Striver A2Z:** all 511 sheet items. Each one links to the exact LeetCode or GeeksforGeeks problem, matched by statement, not just by name.
- **CP & ratings:** counters for each CP-31 band, a rating log with a chart, and an advanced-topics checklist.
- **Tracks:** system design, development, CS fundamentals, DevOps and AI/ML/GenAI, each with planned dates.
- **Calendar** and **Resources.**

## Run locally

```sh
python3 -m http.server 8765
# open http://localhost:8765
```

When opened as a plain file, the page cannot load its JSON. Serve the folder instead.

## Files

- `index.html`: the whole app (HTML, CSS, JS).
- `plan.json`: the curriculum, phases, CP bands and resources.
- `striver.json`: Striver A2Z items, each with a link, match quality and planned date.

Progress is saved in the browser's localStorage.
