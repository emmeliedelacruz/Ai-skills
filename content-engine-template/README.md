# Content Engine (template)

A kanban board for running content through Drafting, Production, Approved, Scheduled and Published. Each card has a checklist, your approval stops, a grader score, and places for the outline, script, rough cuts, voiceovers, storyboard link, caption and Buffer link.

It is only the board. It has no skills attached: the steps marked as skills and checks are the places where you plug in your own writing, editing and review skills.

## Use it

1. Ask Claude to publish `index.html` as an artifact, or paste the file into one.
2. Edit the `TYPES` list near the top to match the content you make. Each type is `text`, `carousel` or `video`. Add `voiceover: true` to a video type to record the voiceover after storyboard approval instead of before the rough cut.
3. Add cards with **+ New card**, drag them between stages, and tick steps as they finish.

## How it behaves

- Cards live in the artifact's database, so they persist and sync.
- Your stops show in a "Your stops" bar at the top.
- Fields are the source of truth. If a rough cut or voiceover is uploaded, that step counts as done even if its tick lags.
- Rough cuts and voiceovers accept several files at once.
- Nothing is published for you: scheduling is a step you or your own routine does, after you approve.
