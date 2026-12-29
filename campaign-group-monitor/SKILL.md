---
name: campaign-group-monitor
description: >
  Report paid campaign groups weekly, last 7 days and month to date against the prior window, with a status per
  group, from an existing dashboard or export. Use for "campaign group status", "weekly paid monitor" or a
  scheduled weekly run. Do not use for writing ad copy.
---

# Campaign Group Monitor

## Settings

Read `campaign-monitor.json` in the repo being worked in. If it is missing, ask once and save: ad platform, data
source, how campaign names map to groups, conversion metrics, status threshold (default 15%), stale limit in days
(default 4), channel, owner to alert, schedule with time zone, and `autopost` (default false).

## Steps

1. Read the data source. Read only; never re-pull or edit it.
2. If the latest data is older than the stale limit, alert the owner and stop.
3. Build last 7 days vs the week before, then month to date vs the same days last month.
4. Per group: spend, change, conversions, cost per conversion, change, status. Add a total row. Sort by spend.
5. Status on cost per conversion: 🔴 worse by the threshold or more, 🟢 better by it or more, 🟡 otherwise,
   ⚪ no spend, 🔴 spend with no conversions.
6. If `autopost` is true, post once. Otherwise show the draft and wait for a yes.

## Output

Title and date, "Data through <date>", the two tables, caveats, source. No other commentary.

## Rules

- Never compare groups built with different mapping rules; show n/a and say why.
- Never post twice or post stale data.
