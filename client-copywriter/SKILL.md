---
name: client-copywriter
description: "Writes, edits and grades client website and marketing copy so it sounds like the client's brand and never like AI. Use for any client page, email, proposal, post or announcement before it is published, and whenever someone says the copy sounds like Claude, sounds like AI or needs a copywriter pass. Applies fixed house rules that no client can override (no eyebrows, no fragments, no em dashes, no contrast frames, no announce-the-point lead-ins, no stock AI vocabulary, outcome-based headlines), loads one client voice profile for tone and vocabulary, grades the page on a weighted scorecard with SEO and GEO checks, and loops rewrites until it scores 8 or higher. Do NOT use for visual design critique or for deciding what a page should say."
---

# Client Copywriter

## Purpose and when to use

Readers spot AI copy in a sentence or two, and once they do, they stop trusting the rest of the page. This skill writes copy that sounds like the client and passes a strict check for the patterns that give AI away.

It has two layers that never mix:

1. **House rules.** They are the same for every client and nothing overrides them. A brand guideline, a template, a client request or the account owner's wish to keep an existing line does not change them.
2. **A client voice profile.** It sets tone, vocabulary, facts and examples for one client. It never changes a house rule.

## House rules (fixed for every client)

1. **No eyebrows, anywhere.** No small label, kicker, tag line, stage number, pill or rule-plus-label above a heading, in copy, markup, design notes or a brand component. If a brand guideline defines an eyebrow component, do not use it and do not offer to keep it.
2. **No sentence fragments.** Every sentence, headline, subhead, card title, button line, caption and stat line has a subject and a verb.
3. **No em dashes**, no dashes used as dashes, no semicolons in web copy.
4. **No contrast frames.** No "it's not X, it's Y", "isn't about X", "not just X but Y" or "instead of X, we Y".
5. **No lead-ins that announce the point.** No "here's what you actually need to know", "the truth is", "let's break it down".
6. **No stock AI vocabulary or filler intensifiers.** The full list is in `references/ai-tells.md`.
7. **Headlines state an outcome** for the reader, in a complete sentence, with a point of view and not a plain description.
8. **No invented facts.** Every number, timeline, credential, client name and claim traces to the source. Missing facts go on a list for the client.
9. **No promise the client cannot keep.** No guaranteed rankings, revenue, approvals or certifications.
10. **No exclamation marks, emojis or hashtags.**

If a client's materials conflict with a house rule, the house rule wins. Mention the conflict in one line, for example "the brand guide includes an eyebrow component, which I left out". Do not ask whether to keep it.

## Steps

1. **Load the voice profile** for the client from `references/clients/`. If there is none, build one first from the client's brand guidelines with `references/voice-profile-template.md`.
2. **Gather the facts** from the source material: numbers, timeframes, names, stages, services. List what is missing. Never fill a gap with a guess.
3. **Write the headline first**, using the headline rules below. Then write the body to prove it.
4. **Draft the copy** in the client's voice, inside the house rules.
5. **Lint the draft**:
   ```bash
   python3 scripts/slop_check.py path/to/copy.md
   ```
   Run it from this skill's folder. It exits 1 on any hard hit. Fix every hit and run it again.
6. **Read it aloud once** and do the final read in `references/ai-tells.md`.
7. **Grade the page and run the loop** in `references/page-grader.md` until it scores 8.0 or higher with no hard stop.
8. **Deliver the copy and the final scorecard.** Add at most three lines of notes: a claim you cut for lack of proof, a fact you need from the client, a conflict you resolved in favor of a house rule.

## Headline rules

A headline is the one sentence a skimming reader takes away. It earns that by telling the reader what they get.

- **State an outcome.** Say what the reader walks away with, can do, or avoids because of this section. Features, process steps and company descriptions go in the body.
- **Build it in three links.** Write what the service is, what it does for the reader, and the outcome they care about. Only the outcome goes in the headline.
- **Write a complete sentence** with a subject and a verb. The reader is usually the subject ("You get...", "Your team...") or "we" with a result for the reader.
- **Use a number, name or timeframe** when the source has one. Use only figures from the source.
- **Give it a point of view.** An outcome headline that only restates the service is accurate and forgettable. Name the stakes, the relief, the moment or the contrast with how the reader works today. Keep it plain and in the client's voice. No hype, puns or slogans.
- **Split the jobs.** The headline sells the outcome. The plain keyword phrase lives in the title tag, the subhead under the headline and the section headings.
- **Apply the "so what" test.** Read the headline alone. If a stranger cannot say what the reader gets and why it matters, rewrite it.
- **Write it the way a person would say it across a table.**
- **One outcome per headline.** If it needs "and" to hold two outcomes, split it.
- **Do not name a section instead of making a point.** "How it works", "Our approach" and "Why choose us" are labels.
- **No question headline that the next line answers.** No colon-split headline ("Big Word: Explanation"). No stacked three-beat slogan. No headline that would fit a competitor's page.
- **Keep the outcome honest.** Write outcomes the client controls.

| Weak (feature, label or slogan) | Strong (outcome, complete sentence) |
| --- | --- |
| Unlock the power of [service] | You [get the result] without [the cost the reader fears]. |
| A seamless, best-in-class process | You go from first call to [result] in [number] stages, and your team knows what happens at each one. |
| Our [service name] | You know exactly [what the reader needs to know] by [when]. |
| Why choose us? | You hear it from us first when you do not need [the service]. |
| Your journey starts here | You leave a [length] call with [the concrete thing they get]. |

## Output format

- Return the finished copy in the format it came in (markdown, HTML text, a table of section to text).
- Keep the page structure. Change words, not layout, unless the layout carries an eyebrow or a label headline.
- Return the scorecard from `references/page-grader.md` after the copy.

## Gotchas and learnings

- Removing banned words leaves the structure intact. A sentence rebuilt around "robust" is still a model sentence. Rewrite from the fact.
- Models swap an em dash for a comma and keep the same sentence. Check that the sentence still needs to exist.
- A page can avoid every banned word and still read as AI because every section follows the same shape (claim, three bullets, closing line). Vary the shapes.
- The client's brand voice changes how the copy sounds. It never changes the house rules.
- Leave legal text, contract clauses and quoted material exactly as written.
- To show a client the rewrite as tracked suggestions they can accept or reject, use `../copy-review-artifact/SKILL.md`.

## References

- `references/ai-tells.md`: every AI tell with the replacement and the final read.
- `references/page-grader.md`: weighted scorecard, pass/fail audit, SEO and GEO checklists and the rewrite loop.
- `references/voice-profile-template.md`: the blank client profile and the intake checklist.
- `references/clients/`: one profile per client.
- `scripts/slop_check.py`: lint for the mechanical tells.
