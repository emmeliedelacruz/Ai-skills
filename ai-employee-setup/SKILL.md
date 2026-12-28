---
name: ai-employee-setup
description: Set up AI employees for any business or client and produce their three diagrams: an AI agent org chart, a nightly agent routine flow and a routines chart that shows every scheduled routine on one timeline. Use when onboarding a client to AI staff, mapping skills to agent roles, wiring a nightly routine, or when someone says "set up AI employees", "make the agent org chart" or "draw the routine".
---

# AI employee setup

Repeats the process used to set up F28's own AI staff, written to work for any business. Output: named AI employees, each owning skills and routines, a nightly routine that runs their assigned tasks, and three diagrams the client can read in one minute. Finished examples from F28 are in `examples/` (`f28-org-chart-final.png`, `f28-nightly-routine-final.png`). Use them for layout only; build each client's from their own skills.

## Steps

1. **Inventory.** List every skill, scheduled routine and recurring job the business has or needs. For each, note the owner today, the schedule (with time zone) and the system it touches. Never put client names, pay details or personal contact data in the diagrams or the skill.
   - **Skills:** read the schedule or trigger written in each skill file in the library, and any skills installed in the client's LLM account.
   - **Saved routines:** check whichever LLM the client uses and list every routine saved to the account. In Claude, check scheduled tasks, routines and triggers. In ChatGPT, check Tasks and scheduled actions, and any custom GPT or project that runs on a schedule. If the account cannot be reached, ask the client to read the list from the account settings and paste it in.
   - **Reconcile:** match each saved routine to a skill. Flag routines with no skill, skills that claim a schedule but have no saved routine, and any time or day that is not set. Record each one as time set, time not set, or on demand. Use this list for Diagram 3.
2. **Group into jobs.** Cluster by the work, not the tool. Typical groups: run the business, win and grow clients, build and check. Keep each group to one sentence.
3. **Define agents.** One AI employee per job, named like a role (Systems Agent, Sales Agent, Social Media Manager, Video Producer, Funnel Builder, QA Engineer, App Builder). Each gets a one-line purpose and a list of skills. A skill belongs to one agent, except shared checks such as skill-library-check. Add one manager role, the Chief of AI Staff, that owns the routines and the `chief-of-ai-staff` and `skill-library-check` skills. Mark ownership as a draft until the client approves it.
4. **Create the agents as people in the task system.** In the client's task system (Bubble, Airtable, Asana or similar), each agent is a team member flagged as an AI agent so tasks can be assigned to it. Check live field names first, do a dry run before writing, and read each record back.
5. **Wire the nightly routine.** Create a scheduled routine for the client (F28's `f28-nightly-agent-routine` is the model). Rules that must stay: run a skill only for AI agent assignees, dry run before writing, never change assignee, set "needs review" only after work is done and a comment is added, skip and comment when a task is unclear or has no skill, post a morning summary.
6. **Set guardrails.** In the repo config (for example `.ai-staff.json`), list what needs approval (spending, sending messages, publishing, writing to client systems) and what is off limits.
7. **Draw the org chart** (see Diagram 1).
8. **Draw the nightly routine flow** (see Diagram 2).
9. **Draw the routines chart** (see Diagram 3).
10. **Dry run with one client**, check the morning summary, fix, then roll out to others.
11. **Save and check.** Commit diagrams and skills, run `skill-library-check`, then `chief-of-ai-staff`.

## Diagram 1: AI agent org chart

- Title, then one line of context (data date, number of agents, "ownership is a draft").
- Top: Chief of AI Staff box in the accent color, with its routines and skills.
- Below: one card per agent, with a tinted header (role and one-line purpose) and a white body listing "Skill: name" lines.
- Optional richer variant: group agents into numbered lanes (run, grow, build), add icons for agent, Claude skill, routine, and the system of record, and show Done, Active and To do counts from live task data.
- Off-white background, one accent color, plain sans-serif. Every skill name must exist in the library.

## Diagram 2: Nightly agent routine flow

Three lanes, left to right inside each lane:

1. Client projects (daily): work done that day, nightly write logs it into the task system.
2. Nightly agent routine (time and zone): read assignments, check assignee is an AI agent, does a skill exist and is the task clear, run skill with dry run first. "No" at the skill check goes to a Skip path: comment why, keep status.
3. Output and completion: write deliverable (Doc, Sheet or workspace), comment on task what changed, set needs review with the assignee staying the agent.

Numbered boxes with a one-line subtitle, colored left edges per lane, a dashed arrow for the skip path.

## Diagram 3: Routines chart

Built from the Step 1 inventory of skills and saved account routines, so it shows what actually runs.

- Title "[Business] routines: how they run together", then one line: time zone, "times are taken from each skill and saved routine", "owners are a draft", and a note that grey dashed means time not set.
- **Every night, in order:** a timeline across the night with hour labels and light vertical gridlines. One row per routine, with the owning agent name on the left, a dot at the run time and the label and time beside it. Routines with no time set sit in a grey dashed bar across the row. Routines with no agent yet show "Not assigned yet".
- One line under the timeline stating which routines feed which, because order matters.
- **Once a week:** seven day cards, Mon to Sun, with a tinted header and the weekly routines listed in each, with times. Leave an empty day empty.
- Footer: what runs on demand, what the nightly routine does in one sentence, and which skills stay with human staff.
- Off-white background, one accent color for the dots, plain sans-serif, same style as Diagrams 1 and 2.
- The example PNG is kept out of this public repo because it names a client. Build each client's chart from their own inventory.

## Rules for the diagrams

- Build as SVG, export PNG, keep both. Check text does not clip at full size.
- Use plain words. No em dashes, no emojis.
- Update the diagram when an agent, skill or routine changes.
- This repo is public: no client names, client sync names or live task counts in diagrams saved here.

## Client checklist

- [ ] Skills and routines inventoried
- [ ] Agents and ownership approved by the client
- [ ] Agents created in the task system
- [ ] Nightly routine installed, dry run passed
- [ ] Guardrails and approvals recorded
- [ ] Skills and saved LLM account routines reconciled
- [ ] All three diagrams saved and shared with the client
