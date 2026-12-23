# Grind Tracker

A personal tracker with two sections: **DSA** (Striver A2Z, company revision sheets, then system design and core CS) and **Body** (a six-day training program and nutrition).

## DSA

- **Today:** builds a daily queue from the Striver A2Z sheet at your chosen pace (9 problems a day by default).
  - Unfinished problems roll into the next day.
  - The finish date updates as you go.
  - Sunday is for revising starred problems.
- **Sheet:** all 511 items, grouped into 20 steps, with search and filters.
  - Every practice problem links to a free problem on LeetCode, GeeksforGeeks or Code360. Links were matched by problem statement, not just by name.
  - Where no platform has the exact problem, the nearest one is marked "close variant", with a line saying what differs. The page icon opens Striver's own version.
- **Companies:** revision sheets for Rubrik, Meta, Apple, Google, Uber, Stripe, Atlassian, Microsoft and Amazon.
  - Built from LeetCode's company tags, with how often each problem was asked. Each sheet takes up to 100 problems: the ones asked in the last six months first, most asked first, then the most asked before that.
  - Problems are grouped by when they were last asked: last 30 days, 1–3 months, 3–6 months, or earlier.
  - Each problem says whether it is also in the Striver sheet and whether you solved it there. The Not in Striver filter lists the rest.
  - Premium LeetCode problems are marked. Where a free copy of the same problem exists on GeeksforGeeks, the link opens that instead.
  - A problem you tick counts for every company that asks it.
- **System design** and **Core CS:** checklists for after the sheet is done.

## Body

- **Workout:** the day's session, with a start-and-finish form photo, how-to steps and a target weight × reps for every exercise. Log each set as you go.
  - Weights follow double progression:
    - Hit the top of the rep range on every set: the weight goes up next session.
    - Fall short twice in a row: the weight drops 10%.
  - If you log a lower weight or fewer reps than planned, the next session adjusts to what you actually did.
  - A rest timer starts automatically after each logged set.
- **Nutrition:** search about 130 common foods, enter a quantity in grams or servings (roti, bowl, scoop, glass) and get calories and macros.
  - Targets come from your maintenance calories, your goal and your body weight.
  - You can add custom foods. In the hosted version, Claude can estimate anything that isn't on the list.
- **Progress:** a body-weight trend line (7-day average), estimated 1-rep-max trends and weekly sets per muscle.
- **Program:** everything about the split is editable.
  - Rename, add or remove sessions, and choose their weekdays.
  - Add, remove or reorder exercises, and change sets, rep ranges, rest and working weight.
  - Create your own exercises.
  - Reset to the original program at any time; your logs stay.

## Calendar

The date button in the header opens a month calendar. Dots mark the days with problems solved (blue), a workout logged (red) and food logged (amber).

Pick a day to see your performance on it: problems solved against your target, sets and volume lifted, calories and protein against target, and body weight. The Today, Workout, Nutrition and Progress pages all switch to that date, so you can also fix anything you forgot to log:

- tick a problem you solved that day;
- log sets or meals;
- save a weigh-in.

## Settings

The sliders icon in the header opens Settings:

- DSA start date, daily target and whether Sunday is a revision day;
- gym time;
- calorie goal, maintenance calories and protein per kg.

Settings also has **Copy backup** and **Restore from a backup** for all your data.

## Run locally

```sh
python3 -m http.server 8765
# open http://localhost:8765
```

Opened from its claude.ai link while signed in, the page syncs through the artifact database, so the same data shows and can be edited on every device. Each change also goes into an outbox kept on the device. It stays there until the database confirms it, so changes made on a slow or dropped connection upload once the connection is back. The first time a device connects, anything it had saved only locally is uploaded.

A dot in the header shows the sync state; tap it for details:

- green: synced;
- amber: connecting or uploading;
- grey: this device only (for example a copy hosted outside claude.ai, which saves to the browser's localStorage).

Pages use plain hash routes: `#dsa`, `#dsa-sheet`, `#dsa-co` (all companies), `#dsa-co-google` (one company, by lowercase name), `#dsa-sd`, `#dsa-cs`, `#body`, `#body-food`, `#body-progress`, `#body-program` and `#setup`. Old `#dsa/sheet`-style links still work.

## Files

- `index.html`: the whole app (HTML, CSS, JS).
- `data/striver.json`: Striver A2Z items and their links.
- `data/co/`: one file per company sheet, plus `index.json`.
- `scripts/build_companies.py`: rebuilds the company sheets from [liquidslr/leetcode-company-wise-problems](https://github.com/liquidslr/leetcode-company-wise-problems) and checks every problem on LeetCode. Run `python3 scripts/build_companies.py` for all companies, or name some (`python3 scripts/build_companies.py Google Uber`). To add a company, put its folder name from that repo in `COMPANIES`.
- `data/program.json`: the default exercises, sets, rep ranges, cues and weekly split. Your edits are saved separately and never change this file.
- `data/foods.json`: food values per 100 g, plus serving sizes.
- `data/tracks.json`: system design and core CS topics, with resources.
- `img/ex/`: exercise photos.

Exercise photos and instructions come from [free-exercise-db](https://github.com/yuhonas/free-exercise-db), which is in the public domain.
