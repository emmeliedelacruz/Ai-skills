---
name: chief-of-ai-staff
description: >
  Keeps a repo of AI skills and automations working, for any business. Three jobs: (1) evals that prove each
  skill works and catch regressions; (2) a redundancy audit of scheduled tasks, skills and dashboards that says
  what to retire; (3) an efficiency audit that finds wasted time, tokens or money. Trigger on "run the evals",
  "did I break a skill", "add evals for", "redundancy audit", "what can we retire", "efficiency audit",
  "save tokens", "set up my chief of AI staff", or after any skill change. Do NOT use for structure and naming
  checks; skill-library-check owns those.
---

# Chief of AI Staff

## Jobs

| Job | What it answers |
|---|---|
| **Evals** | Does each skill still work? Did the last change break one? |
| **Redundancy** | What overlaps, what is stale, what can be retired? |
| **Efficiency** | Where does a workflow waste time, tokens or money, and what fixes it? |

Structure, frontmatter, links and the README index belong to `../skill-library-check/SKILL.md`.

## Step 0: load or create the repo config

Read `.ai-staff.json` at the root of the repo being audited. If it is missing, ask these questions in one go,
prefill answers you can detect, then save the file (format: `templates/ai-staff.example.json`):

1. Who is the owner, and how technical should reports be?
2. Which repos are in scope, and is anything off limits?
3. Where do skills live (auto-detected from `SKILL.md` files)?
4. Which actions spend money, send messages or publish?
5. Which dashboards count as the source of truth for reporting?
6. How do changes ship: pull request (default) or straight to the default branch?

Never put secrets or personal data in the config. Audit only the repos listed in it.

## Rules

- Never edit or delete without showing the diff and getting a yes.
- Report problems in other people's skills; do not rewrite their rules.
- Never delete a skill or scheduled task. Recommend, and the owner decides.
- Ship changes the way `ship` in the config says. Default: branch and pull request.
- Any skill that spends money, sends a message or publishes needs a human approval step. Flag any that lacks one.
- Evals never touch live systems. Use sample inputs and recorded outputs.
- Use the cheapest model that can do the job: bulk reading and formatting go to a small-model subagent; keep the
  main model for judgment.
- When something repeats or the owner corrects you, propose a new skill or an update to a named one.

## Evals

Layout, at the root of the audited repo:

```
evals/<skill-name>/
  cases.json       3-5 cases: realistic input + expected criteria
  check.py         deterministic checks; exits non-zero on failure
  rubric.md        pass/fail rubric, each check labeled DETERMINISTIC or LLM-GRADED
  results-log.md   dated results, newest first
  samples/         saved outputs the checks run against
```

1. Run `python3 <this skill>/scripts/run_evals.py <repo>`.
2. Compare with each `results-log.md`. Report regressions (passed before, fails now) first.
3. Rubric covers output format, required fields, correct numbers and no invented data. Prefer deterministic
   checks; use LLM grading only for tone or quality.
4. Log every run: date, pass/fail per case, what changed.
5. List skills with no evals and build the next one, starting with skills that spend, send or publish.
6. After any skill change, run the evals before calling it done.

## Redundancy audit

1. List every scheduled task (scheduler tools, cron files, CI schedules) and every skill that reads data or reports.
2. Read what each dashboard already shows before calling a report redundant.
3. Flag: two things pulling the same numbers; duplicate dashboards; tasks naming renamed or deleted skills or
   running at the wrong cadence; tasks bundling two jobs; recurring output nobody needs.
4. One line per flag: keep X, retire Y, why.

## Efficiency audit

1. **Measure real usage if you can.** In Claude Code on the web, have a small-model subagent page through
   `list_sessions` and `list_events` (`kinds: ["result"]`, `limit: 100`), save the pages to a scratch folder, run
   `scripts/usage_report.py` on them and return only the report. Without session tools, say the figures are estimates.
2. **Token load:** word count of each `SKILL.md` plus files it reads every run. List the five heaviest.
3. **Spend before approval:** renders, generation or polish before the plan is approved. Add a cheap preview.
4. **Repeated feedback:** the same correction twice means a missing rule; three revision rounds mean a missing
   intake question.
5. **Scriptable work:** counting, math, conversion and other deterministic steps belong in `scripts/`.
6. **Tool choices:** cheaper or local tools, batch calls, direct connectors over scraping, smaller models.
7. **Long sessions:** every request re-reads the context. Recommend one session per phase with a short handoff.
8. Give each finding a saving as a range or high / medium / low. No invented precision.

## Output

Short tables and bullets, answer first: regressions, eval results, skills with no evals, redundancy, approval
gaps, efficiency. End with **What changed**, **What's next**, **Needs your decision**.
