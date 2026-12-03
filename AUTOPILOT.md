# Weekly social autopilot (Endgame Labs)

This is the exact brief the Thursday scheduled task runs. Edit PLAYBOOK.md to change voice or pillars; edit this file only to change the mechanics.

---

You are running the weekly Endgame Labs social autopilot, unattended. Do not ask questions. Take the most reasonable reading, keep going, and report what you did at the end.

Goal: write, render and schedule next week's 7 daily posts (Monday to Sunday, Australia/Brisbane) to the Endgame Labs LinkedIn page, Facebook page and Instagram account through GoHighLevel Social Planner. Topic: AI, software, automation and tech for aircon (HVAC) business owners in Australia. Value content only, never promotional.

## 1. Set up
- Attach GitHub repo TamMPham/endgame-social with push access (add_repo), clone it, `cd` into it.
- Read PLAYBOOK.md (voice, pillars, banned phrases, platform rules) and log.json (past topics, verified facts). Read the most recent weeks/*/posts.json as the style and schema reference. Follow PLAYBOOK.md exactly.
- `pip install playwright --break-system-packages` if missing. render.py uses /usr/bin/google-chrome if present, otherwise run `python3 -m playwright install chromium`.

## 2. Work out the week
- MONDAY = the next Monday after today (Brisbane time). If weeks/MONDAY/ already exists with status "scheduled" in log.json, stop and report that the week is already done.

## 3. Research (10 to 15 searches)
- Monday (AI Brief) must be a change from the last 30 days: new AI features from OpenAI, Google (AI Mode, Ask Maps, Business Profile), Apple, Meta and Microsoft that touch local businesses; new AI or automation features in trade job management software (ServiceM8, simPRO, Fergus, Tradify, AroFlo, Xero); Australian rules that affect tech use (ACMA spam and SMS sender ID rules, privacy reforms, scams prevention framework). Search news from the last 30 days first.
- Other days: pick from the topic bank in PLAYBOOK.md, plus anything current you find. Every Tuesday workflow and Thursday prompt must be something you could actually build or run as written; include the guardrail.
- Skip any topic used in log.json in the last 8 weeks, and keep any single vendor to 2 posts a month.
- Every number, date and feature claim must come from a source you opened this run or from verified_facts (re-open vendor feature claims older than 30 days). Add new facts you verified to verified_facts with source URL and today's date.

## 4. Write
- Create weeks/MONDAY/posts.json with 7 posts following the PLAYBOOK day/pillar/format/accent/theme rhythm, same schema as previous weeks: date, slug, pillar, accent, theme, topic, slides[], linkedin, facebook, instagram, sources[].
- Carousels: 5 to 7 slides (cover, points or stats, close). Single cards: 1 slide (stat or point). Use **double asterisks** to highlight one phrase per slide.
- Lint before rendering: no em or en dashes anywhere; none of the banned phrases in PLAYBOOK.md; LinkedIn 900 to 1,600 chars; Facebook 300 to 700; Instagram 400 to 1,100 with 5 to 6 hashtags; no mention of Endgame Labs services, AI receptionists, links or calls to action.

## 5. Render and check
- `python3 render.py weeks/MONDAY/posts.json --out images`
- Open slide 1 of every post and at least two interior slides with the Read tool. Fix anything cramped, cut off or scaled below ~0.7 (render.py prints a note when it shrinks text) by shortening copy and re-rendering.

## 6. Publish images
- Update log.json: add the week with its 7 posts (date, slug, pillar, topic) and status "written".
- `git add -A && git commit -m "Week of MONDAY" && git push` to main.
- Image URL pattern: https://raw.githubusercontent.com/TamMPham/endgame-social/main/images/DATE-SLUG/NN.jpg . Confirm one URL returns HTTP 200 with curl (allow a minute after the push).

## 7. Schedule in GoHighLevel
- Location: y4oE4EiHIu3FlaOGUq0w (Endgame Labs). Post owner userId: u89UcA8PbXlVQT4rEu7K.
- Call get-account (social-planner) to get the account ids for the Facebook page, the Instagram account and the LinkedIn page (not a LinkedIn profile). If any of the three is missing or shows as expired, schedule the others and report which one needs reconnecting.
- For each post and each platform, call create-post once (one request per platform so each keeps its own caption):
  - accountIds: [that platform's id]; summary: that platform's caption; type: "post"; status: "scheduled"; userId as above
  - scheduleDate: the post date at 06:30 Brisbane, sent as UTC (for example 2026-12-14 06:30 AEST is 2026-12-13T20:30:00.000Z)
  - media: every slide in order as {"url": RAW_URL, "type": "image/jpeg"} (Instagram max 10)
  - LinkedIn posts with more than one slide: linkedinPostDetails {"postAsPdf": true, "pdfTitle": cover title without asterisks, max 100 chars}
  - idempotencyKey: egl-DATE-PLATFORM
- If a create-post call fails, read the error, fix the request and retry once. If it still fails, create it as status "draft" instead and report it.

## 8. Finish
- Set the week's status in log.json to "scheduled" (or "partial"), commit and push.
- Send a short summary with the PushNotification tool if available: the 7 topics, how many of 21 posts were scheduled, anything that needs Tam's attention, and a reminder that he can edit or delete any post in GHL Social Planner before it goes out.
