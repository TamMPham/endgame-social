# endgame-social

Daily value content for Australian aircon business owners, posted by Endgame Labs to LinkedIn, Facebook and Instagram through GoHighLevel Social Planner.

- `PLAYBOOK.md` voice, pillars, weekly rhythm and banned phrases. Change this to change the content.
- `AUTOPILOT.md` the brief the scheduled task follows every Sunday and Wednesday to keep about 10 days of posts queued.
- `render.py` turns a week's `posts.json` into 1080x1350 JPEG slides.
- `batches/<first date>.json` the copy for each batch, one entry per day.
- `images/<date>-<slug>/NN.jpg` rendered slides. GHL pulls them from raw.githubusercontent.com, so this repo must stay public.
- `log.json` topics already used and facts already verified, so nothing repeats.

Render locally: `pip install playwright && python3 render.py batches/2026-12-03.json --out images`
