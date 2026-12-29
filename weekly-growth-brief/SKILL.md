---
name: weekly-growth-brief
description: >
  Write a weekly growth brief from the last 7 days of industry news, paid platform changes, competitor moves,
  ecosystem shifts and audience signals, then post it to the team channel once approved. Use for "run the weekly
  brief", "growth brief" or a scheduled weekly run.
---

# Weekly Growth Brief

## Settings

Read `growth-brief.json` in the repo being worked in. If it is missing, ask once and save: company, competitors,
ecosystem, audience, paid channels, news beats, channel, day and time with time zone, and `autopost` (default false).

## Steps

1. Search the last 7 days. Do not repeat items from the last brief.
2. Write these sections in order:
   1. Growth and industry news: 2 to 4 items, each from a different outlet, no competitor news.
   2. Paid platform changes: skip if nothing real.
   3. Competitor watch: 🟢 minor, 🟡 watch, 🔴 direct threat (price cut on a core feature, raise or overlapping launch).
   4. Ecosystem: 1 to 3 items.
   5. Audience radar: 1 to 3 items.
3. Each item: one headline line, one "so what" line, one source link.
4. If `autopost` is true, post. Otherwise show the draft and wait for a yes.

## Rules

- Lead with `Week of <Mon D>`. Readable in under 60 seconds.
- Write "Nothing material today." for an empty section. Never pad or invent.
- State the company's own figures only from a verified source. Report what a publication said as it said it.
- Color flags appear only in competitor watch.
