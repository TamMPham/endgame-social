# endgame-social

Daily value content for Australian aircon business owners, posted by Endgame Labs to LinkedIn, Facebook and Instagram through GoHighLevel Social Planner.

- `PLAYBOOK.md` voice, pillars, weekly rhythm and banned phrases. Change this to change the content.
- `AUTOPILOT.md` the brief the Thursday scheduled task follows to write, render and schedule the next week.
- `render.py` turns a week's `posts.json` into 1080x1350 JPEG slides.
- `weeks/<monday>/posts.json` the copy for each week, one entry per day.
- `images/<date>-<slug>/NN.jpg` rendered slides. GHL pulls them from raw.githubusercontent.com, so this repo must stay public.
- `log.json` topics already used and facts already verified, so nothing repeats.

Render locally: `pip install playwright && python3 render.py weeks/2026-12-07/posts.json --out images`
