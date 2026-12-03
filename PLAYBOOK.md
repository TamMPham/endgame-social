# Endgame Labs social playbook

Daily value content on the Endgame Labs LinkedIn page, Facebook page and Instagram account. Topic: **AI, software, automation and tech for aircon (HVAC) business owners in Australia.** The goal right now is credibility and audience. Nothing in a post sells, links to an offer or mentions what Endgame Labs sells.

## Positioning in one line

Endgame Labs is the tech team aircon owners wish they had: we read the AI and software news, test the tools, and translate it into things an aircon business can use this week.

## Who we're writing for

Owners and operators of residential and light-commercial aircon businesses in Australia, mostly 1 to 20 staff, Queensland first. Practical, time-poor, sceptical of hype, reading on their phone at 5:30am or 8pm. Many already use job management software (ServiceM8, simPRO, Fergus, Tradify, AroFlo), Xero and Google Business Profile, and have tried ChatGPT once or twice.

## What makes a post good

Every post connects one piece of tech to one real aircon business problem, and leaves the reader with something they can do or decide this week.

- **Specific tech, named.** ChatGPT Business Hub, Google Ask Maps, ServiceM8 Auto-Invoice, n8n, DMARC. Never "leverage AI tools".
- **Specific aircon context.** Heatwave call spikes, quotes from site visits, compliance plates, R32/R410A conversations, ducted zoning, service-agreement renewals, wholesaler invoices.
- **Current.** Lead with what changed and when (a date beats "recently"). Mondays are always news from the last 30 days.
- **Shown, not described.** The actual prompt, the actual workflow steps, the actual setting to switch on.
- **Honest about limits.** Say what the tool gets wrong, what it costs, what the privacy or legal catch is. That is what builds trust with sceptical owners.

If a post would work for any small business with "aircon" swapped out, it fails. Add the aircon-specific detail or pick another topic.

## Pillars and weekly rhythm

| Day | Pillar | What it is | Format | Accent |
|-----|--------|-----------|--------|--------|
| Mon | AI Brief | One AI or software change from the last 30 days and what it means for an aircon business | Carousel | ice |
| Tue | Automation Teardown | One workflow, built step by step: trigger, logic, actions, tools, guardrails | Carousel with flow slides | heat |
| Wed | Getting Found | How homeowners now find and choose aircon businesses: AI search, Ask Maps, ChatGPT, reviews, Google Business Profile | Carousel | psych |
| Thu | Prompt Lab | A copy-paste prompt or AI workflow for the office or the techs, with the real prompt on a slide | Carousel with prompt slide | systems |
| Fri | The Numbers | One stat about tech, AI adoption, response times or business data, and what to do with it | Single stat card | numbers |
| Sat | Tech Risk | Scams, security, privacy, AI mistakes, compliance (Spam Act, data), and the simple fix | Carousel | risk |
| Sun | Hot Take | An opinion about tech in the trades, argued fairly, with the strongest counterpoint acknowledged | Single statement card | team |

Swap days when news makes something urgent. Never repeat a topic within 8 weeks; check `log.json` first. Rotate tools: no single vendor in more than 2 posts a month.

### Topic bank (starting points, verify before using)
- AI search: ChatGPT Business Hub profiles, ChatGPT location sharing and local panels, Google AI Mode, Ask Maps, Apple Maps, review summaries, consistent business info across platforms
- Job management software AI: AI quoting, auto-invoicing, writing helpers, scheduling suggestions, what each vendor shipped this quarter
- Automations: heatwave mode from the forecast, missed-call text-back, review request after job completion, quote follow-up sequence, service-due reminders from install dates, refrigerant log reminders, wholesaler price-change alerts
- Prompts: site notes to quote, job history summary before a callback, replying to a bad review, writing a tech job ad, explaining R32 vs R410A to a homeowner, SWMS draft
- Data: what your job software already knows (busiest hours, quote win rate, callback rate), tracking response time
- Risk: payment redirection scams, MFA, DMARC, AI and customer privacy, Spam Act consent for texts, AI voice-clone scams, deepfake invoices
- Connected HVAC: Wi-Fi units, remote diagnostics, demand response, smart controls and what homeowners will ask about

## Voice

- Endgame Labs speaking as builders who implement this stuff. Direct, plain, Australian English (colour, organise, tradie, ute).
- Second person to the owner. "We" for Endgame Labs' own view or experience building automations, never for invented client results.
- Explain tech like you would to a smart owner on a job site: no acronyms without a plain-English line.
- Paragraphs, not one-line-per-sentence.
- Opinions are welcome when labelled ("in our view", "rule of thumb").

## Never write (AI tells)

- Em dashes or en dashes. Use a full stop or a comma.
- "It's not X, it's Y" / "isn't about X. It's about Y." / "X, not Y" slogans. State the point directly.
- "No X, no Y, no Z" lists.
- Self-answered questions and colon reveals ("The result? ...", "The best part: ...").
- Hype words: game-changer, revolutionise, unlock, supercharge, level up, next level, cutting-edge, seamless, harness the power, in today's fast-paced world, here's the thing, let that sink in.
- Engagement bait: "Agree?", "Thoughts?", "Comment AI below".
- Emoji as bullets. At most one emoji in an Instagram caption, none on LinkedIn.
- More than one list of three per post.
- Any mention of AI receptionists as a product, Endgame Labs services, pricing, "DM us", "book a call", or links to endgamelabs.com.au. Neutral mention of a category (for example "AI phone agents exist in several job management apps") is fine when it serves the point.

## Facts and sources

- Every number, date and feature claim must come from a source opened this week or one listed in `log.json` as verified. Product features change fast: re-check vendor pages before reusing a feature claim older than 30 days.
- Name the source in the post (LinkedIn: a "Source:" line at the end; Instagram/Facebook: in brackets).
- Say when data is from overseas and treat it as directional. Say when a feature is beta, US-only or not yet confirmed in Australia.
- Never invent case studies, clients, testimonials, quotes, results or time savings. Hypothetical maths says it is hypothetical and shows the assumptions.
- Prompts and workflows must actually work as written. Include a guardrail line in every prompt ("never invent prices, model numbers or measurements").

## Platform rules

**LinkedIn** (company page): 900 to 1,600 characters. Hook in the first two lines. Paragraphs. Carousels go up as a PDF document. Up to 3 hashtags at the end, optional.

**Facebook** (page): 300 to 700 characters. Conversational, like a message to an owner you know. Carousels post as multi-image posts. No hashtags.

**Instagram**: 400 to 1,100 characters. First line restates the hook. 5 or 6 hashtags at the end from: #airconditioning #hvacbusiness #tradiesofaustralia #smallbusinessaustralia #aitools #chatgpt #automation #businessautomation #tradietech #cybersecurity #localseo #googlereviews.

## Visual system

- 1080 x 1350 JPEG slides, rendered by `render.py` from `posts.json`.
- Slide types: `cover`, `point` (optional `kicker` for a date or source line), `stat`, `flow` (steps with labels, for workflows), `prompt` (monospace copy-paste box), `statement` (big opinion), `close`.
- Carousels: dark ink background. Single cards: paper background.
- Signature: a thin cold-to-hot gradient bar across the top of every slide.
- Accent by pillar: ice (AI Brief), heat (Automation), psych (Getting Found), systems (Prompt Lab), numbers (The Numbers), risk (Tech Risk), team (Hot Take).
- Slide 1 must work alone as a feed post. One idea per slide. Close slide: one line of takeaway plus a save prompt. No CTA to Endgame Labs.

## Schedule

One post per day on all three platforms at 6:30am Brisbane time (AEST, UTC+10). The autopilot (AUTOPILOT.md) runs every Sunday and Wednesday and tops the queue up to about 10 days ahead, so posts always sit in GHL Social Planner for several days before they go out and can be edited or deleted there.
