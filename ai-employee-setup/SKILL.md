---
name: ai-employee-setup
description: Set up AI employees for any business and produce three diagrams: an AI agent org chart, a nightly routine flow and a routines chart. Use when someone says "set up AI employees", "map my skills to agent roles", "wire a nightly routine", "make the agent org chart" or "draw my routines".
---

# AI employee setup

This skill works for any business, any task system and any AI tool. It is one self-contained file. It needs no repo, no folder of examples and no other skill. Everything it refers to is written below.

Output: a short list of named AI employees, each owning a set of skills and routines, a nightly routine with safe rules, a guardrails list, and three diagrams a business owner can read in one minute.

## Before you start

Ask the person three things. Do not guess.

1. Which AI tool do they use: Claude, ChatGPT or something else?
2. Where do their tasks live (a task app, spreadsheet, database, notes or nowhere yet)?
3. Where will the results be saved? A Google Drive folder, a document, a repo or a local folder all work. If they say "just this file", save everything next to it in the same Drive folder.

## Steps

1. **Inventory.** List every skill, scheduled routine and recurring job the business has or wants. For each one, write the owner today, the schedule with time zone, and the system it touches. Never put client names, pay details or personal contact data in the diagrams or the saved files.
   - **Skills:** read whichever of these exists. A Drive folder or document of skills, a repo of skills, or the skills installed in the AI tool. If none exist, list the repeating jobs the person describes and treat each as a future skill.
   - **Saved routines:** open the AI tool account and list every routine saved to it. In Claude, check scheduled tasks, routines and triggers. In ChatGPT, check Tasks, scheduled actions and any custom GPT or project that runs on a schedule. If the account cannot be reached from here, ask the person to copy the list from their account settings and paste it in.
   - **Reconcile:** match each saved routine to a skill. Flag routines with no skill, skills that mention a schedule but have no saved routine, and any routine with no time or day. Mark each item as time set, time not set or on demand. Diagram 3 uses this list.
2. **Group into jobs.** Cluster by the work, not the tool. Typical groups are run the business, win and keep customers, make things, and check quality. Describe each group in one sentence.
3. **Define the agents.** Create one AI employee per job and name each like a role, such as Operations Agent, Sales Agent, Marketing Agent, Content Producer, Support Agent or Quality Checker. Give each a one-line purpose and a list of skills. A skill belongs to one agent, except shared checks. Add one manager role, the AI Staff Manager, who owns the routines and the checks that keep skills current and working. Mark ownership as a draft until the person approves it.
4. **Create the agents in the task system.** If the business has a task system, add each agent as a team member flagged as an AI agent so tasks can be assigned to it. Check the real field names first, do a dry run before writing, and read each record back. If there is no task system, use a simple table with the columns Task, Assigned to, Skill, Status and Notes.
5. **Wire the nightly routine.** Create one scheduled routine in the AI tool. These rules always stay:
   - Run a skill only for tasks assigned to an AI agent.
   - Do a dry run before writing anything.
   - Never change who a task is assigned to.
   - Set the status to needs review only after the work is done and a comment explains what changed.
   - If a task is unclear or has no matching skill, skip it, comment why and keep its status.
   - Post a morning summary of what ran, what was skipped and what needs review.
6. **Set guardrails.** Write a short list in the person's own document. Include what needs approval first (spending money, sending messages, publishing, writing to a customer's system) and what is off limits.
7. **Draw the org chart** (Diagram 1).
8. **Draw the nightly routine flow** (Diagram 2).
9. **Draw the routines chart** (Diagram 3).
10. **Dry run** with one real task, read the morning summary, fix what is wrong, then roll out to the rest.
11. **Save and check.** Save the diagrams and the agent list where the person chose. Confirm every skill named in a diagram exists in their skill list. If they use a skill audit tool, run it after any change.

## How to draw

Use whatever the tool can produce, in this order: an HTML or SVG page the person can open, a slide, an image, then a plain table with the same boxes and labels. Keep a PNG or PDF copy if the tool can export one. Check that no text is clipped at full size.

Style for all three: off-white background, one accent color, plain sans-serif, plain words, no em dashes, no emojis.

## Diagram 1: AI agent org chart

- Title, then one line of context: date, number of agents and "ownership is a draft".
- Top: the AI Staff Manager box in the accent color, with its routines and skills.
- Below: one card per agent. Each card has a tinted header with the role and a one-line purpose, and a white body with one "Skill: name" line per skill.
- Optional richer version: group agents into numbered lanes, add small icons for agent, skill, routine and task system, and show Done, Active and To do counts if live task data exists.
- Every skill name must exist in the person's skill list.

## Diagram 2: Nightly routine flow

Three lanes. Boxes are numbered and read left to right inside each lane. Each box has a one-line subtitle, each lane has a colored left edge, and the skip path is a dashed arrow.

1. **Work during the day.** What people did and what was assigned. The nightly run records it in the task system.
2. **Nightly routine (time and time zone).** Read assignments, check the assignee is an AI agent, check a skill exists and the task is clear, then run the skill as a dry run first. If a check says no, take the skip path: comment why and keep the status.
3. **Output and completion.** Write the deliverable (a document, sheet or folder), comment on the task with what changed, and set needs review while the assignee stays the agent. End with the morning summary.

Rename lane labels and boxes to match the person's own task system and tools.

## Diagram 3: Routines chart

Built from the Step 1 inventory of skills and saved account routines, so it shows what really runs.

- Title "[Business] routines: how they run together". Under it, one line with the time zone, "times are taken from each skill and saved routine", "owners are a draft" and "grey dashed means time not set".
- **Every night, in order:** a timeline across the night with hour labels and light vertical gridlines. One row per routine, with the owning agent on the left, a dot at the run time and the routine name and time beside it. A routine with no time set sits in a grey dashed bar across its row. A routine with no agent yet shows "Not assigned yet".
- One line under the timeline stating which routines feed which, because order matters.
- **Once a week:** seven day cards from Monday to Sunday, each with a tinted header and the weekly routines for that day with times. Leave an empty day empty.
- Footer: what runs on demand, what the nightly routine does in one sentence, and which skills stay with people.

## Rules for the diagrams

- Update a diagram whenever an agent, skill or routine changes.
- Keep client names, sync meeting names and live task counts out of any diagram that will be shared outside the business.

## Checklist

- [ ] Skills and routines inventoried
- [ ] Saved AI account routines reconciled with skills
- [ ] Agents and ownership approved by the person
- [ ] Agents created in the task system or table
- [ ] Nightly routine installed, dry run passed
- [ ] Guardrails and approvals recorded
- [ ] All three diagrams saved where the person chose and shared with them
