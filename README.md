# Grind Tracker

A personal tracker with two sections: **DSA** (Striver A2Z, then system design and core CS) and **Body** (a six-day training program and nutrition).

## DSA

- **Today:** builds a daily queue from the Striver A2Z sheet at your chosen pace (9 problems a day by default).
  - Unfinished problems roll into the next day.
  - The finish date updates as you go.
  - Sunday is for revising starred problems.
- **Sheet:** all 511 items, grouped into 20 steps, with search and filters.
  - Each item links to the exact LeetCode or GeeksforGeeks problem. Links were matched by problem statement, not just by name.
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
- **Program:** the split, with working weights you can edit and the progression rules.

## Run locally

```sh
python3 -m http.server 8765
# open http://localhost:8765
```

Progress is saved in the browser's localStorage. When the page is hosted as a Claude artifact, it syncs through the artifact database.

## Files

- `index.html`: the whole app (HTML, CSS, JS).
- `data/striver.json`: Striver A2Z items and their links.
- `data/program.json`: exercises, sets, rep ranges, cues and the weekly split.
- `data/foods.json`: food values per 100 g, plus serving sizes.
- `data/tracks.json`: system design and core CS topics, with resources.
- `img/ex/`: exercise photos.

Exercise photos and instructions come from [free-exercise-db](https://github.com/yuhonas/free-exercise-db), which is in the public domain.
