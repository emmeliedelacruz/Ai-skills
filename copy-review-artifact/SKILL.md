---
name: copy-review-artifact
description: Build a client-facing review page where tracked copy suggestions can be accepted or rejected inline, like suggesting mode in a Google Doc. Use when a client needs to approve website or page copy changes, when the user says "make a review artifact", "let the client approve the changes", or "run the copy skill on this page and let them review it". Pairs with the client-copywriter skill, which writes and grades the suggestions.
---

# Copy review artifact

Turns an existing one-file HTML page plus a list of suggested edits into a review page. The client sees the real page with each change marked in place. They accept or reject each one, answer questions, read the before and after score, and sign off. Everything runs inside the artifact.

## What the client gets

- The original page with struck-through old copy and highlighted new copy at every change.
- Accept and Reject buttons on each suggestion, plus a note field.
- Three views: Original, Suggestions, Final.
- A changes drawer listing every suggestion, with bulk accept and reject (two-step confirm).
- A scorecard modal with the before and after grade and the open questions for the client.
- A sign-off step that records who approved and when.
- Required suggestions (house-rule fixes such as eyebrow removal) show a "Required" badge and have no buttons. The client cannot reject them.

## Files

- `assets/build_review.py` builds the page from a config module.
- `assets/suggestions_api.py` provides `occ()` to find the text in the base page and `make_adder()` to register suggestions.
- `assets/review.css` and `assets/review.js` are inlined into the output.
- `examples/demo/` is a small working example. Copy it as the starting point for a new client.

## Steps

1. Put the original page in `base.html`. It must be one file with plain copy in the markup.
2. Copy `examples/demo/` to a new folder and edit `config.py`: title, client name, `LS_KEY` (unique), `NEEDS` (questions for the client), `DIMS` and `AUDIT` (the grader scores before and after, see `client-copywriter/references/page-grader.md`).
3. Write the suggestions in `suggestions.py` or in `config.py`. Each one has a tag, a where-label, the old text found with `occ()`, the new text, and a one-line reason. Group repeated text into one suggestion.
4. Tag every eyebrow removal "Eyebrow". The builder locks these automatically. Never write a suggestion that adds an eyebrow.
5. Build: `python3 ../../assets/build_review.py config.py` from the example folder. The builder runs the slop lint at `../../../client-copywriter/scripts/slop_check.py` over the new copy and prints the score. Fix every hard hit before publishing.
6. Open `out/review.html` in a browser. Check that every suggestion accepts and rejects, the three views render, the bulk buttons work, and the page works at phone width.
7. Publish `out/review.html` as an artifact. Publish first, then call `declare_capabilities` with:
   - a `db` capability with collections `decisions`, `answers` and `meta`, read `view`, write `interact`;
   - a `user` capability with the `profile` scope.
8. Share the artifact with the client as Contributor. Viewers cannot save decisions. Without write access the page keeps decisions in the browser and offers "Copy summary of my decisions".
9. After the client signs off, read their choices with `db_list` on the `decisions` collection, apply the accepted changes to the real site, and publish a clean final version.

## Rules

- Locked suggestions stay locked. House rules from `client-copywriter` cannot be overridden by a client, so the review page never offers them a choice.
- Do not invent numbers, quotes or claims in a suggestion. Put anything unverified in `NEEDS` as a question.
- Keep the base page byte for byte except where a suggestion edits it.
