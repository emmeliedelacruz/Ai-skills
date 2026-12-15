# Page grader and rewrite loop

Use this on every finished page and on any draft someone asks you to review. It grades the page, ranks the fixes and sends the draft back through a rewrite until it passes. It grades against the house rules and the client voice profile. It does not invent facts to raise a score.

## Inputs

1. The page copy, with its title tag and meta description if they exist. If they do not, grade them as missing.
2. The source material for facts (service descriptions, proposal template, anything the client supplied).
3. The page's job: who it is for, which service it sells, and the one action it asks for. If the brief does not say, state your assumption at the top of the scorecard.

## Step 1: Pass/fail voice and AI-tell audit

Each rule is pass or fail. Quote the line that fails.

| Rule | Pass means |
| --- | --- |
| No eyebrows | No label, kicker or tag line above any headline |
| No em dashes | Zero em dashes, and no dashes used as dashes |
| No fragments | Every sentence, headline, card title, button line and stat line has a subject and a verb |
| No contrast frames | No "not X, it's Y", "isn't about X", "not just X but Y" or "instead of X, we Y" shapes, unless a real person holds the denied belief |
| No announce-the-point lead-ins | No "here's what you need to know", "the truth is", "let's break it down" or similar |
| No stock vocabulary | None of the banned words in the vocabulary list in ai-tells.md |
| No filler intensifiers | None of very, really, truly, genuinely, honestly, simply, just, quite, extremely |
| No self-praise | No "we pride ourselves", "our team of experts", "trusted partner", "peace of mind" |
| Active voice, we and you | The subject does the verb, and the page talks to one reader |
| No invented facts | Every number, timeline, client, credential and claim traces to the source |
| No promises the client cannot keep | Nothing guarantees a result the client does not control (certification, ranking, revenue, timelines) |
| No exclamation marks, emojis or hashtags | None on the page |

Each failed rule subtracts 0.5 from the final score, capped at 3 points. Two failures are hard stops: **an invented fact** and **a promise the client cannot keep** cap the final score at 6 until fixed, whatever the other dimensions say.

## Step 2: Score the seven dimensions

Score each from 1 to 10. Explain every score under 8 with a quoted line. Be strict. A 7 is good, an 8 is strong, a 9 needs almost nothing, and a 10 does not exist.

| Dimension | Weight | What a high score looks like |
| --- | --- | --- |
| Headlines and marketing craft | 25% | Every headline is a complete sentence that states an outcome for the reader, carries a point of view or a concrete picture, and could not sit on a competitor's page. It is not a label, a slogan or a plain description of the service. The H1 makes a skimmer want to read the subhead. |
| Client brand voice | 20% | Matches every rule in the client voice profile. Sounds like the people the profile describes. Facts in place of adjectives. Says what does not fit when the profile asks for that. Tone and vocabulary match the profile. |
| Right information | 20% | The page tells this reader what they need to decide: what the service is, who it fits and who it does not, what happens at each stage, how long it takes, what it costs or how pricing works, what it needs from them, and what to do next. Facts match the source. Gaps are listed for the owner and not filled with guesses. |
| SEO fundamentals | 10% | See the SEO checklist below. |
| GEO (AI answer readiness) | 10% | See the GEO checklist below. |
| Human sound | 10% | Rhythm varies, sentences differ in length and shape, sections do not all follow one template, and the page has at least one specific detail a model would not produce by default. |
| Structure and conversion | 5% | One primary action per section, scannable sections, short paragraphs of two or three lines, and a clear path from the headline to the booking or contact step. |

**Overall score** = the weighted average of the seven dimensions, minus the audit penalty from Step 1, then capped at 6 if a hard stop failed. Round to one decimal.

**Pass mark: 8.0.**

### SEO checklist (feeds the SEO dimension)

- One H1 per page, written as the outcome headline, with the main service phrase in the H1 or the subhead directly under it.
- Title tag of about 60 characters or fewer. It leads with the plain keyword phrase and the brand name last, for example "[Main service phrase] for [audience] | [Brand name]". The title can be more literal than the H1.
- Meta description of about 155 characters or fewer. It states the outcome and the next step and reads like a sentence a person would click.
- H2s and H3s follow a logical outline. Where it is natural, they use the words a buyer would type, such as "How long does [the service] take?" Do not repeat the same keyword in every heading.
- The main term and its close variants (the words the client's buyers type) appear in plain body text, in the first 100 words and again where they fit. No keyword stuffing.
- Descriptive link text ("see the six stages of the readiness assessment"), never "click here".
- Image alt text describes the image in a phrase. No text baked into images that carries the page's key facts.
- A unique title, description and H1 for each page across the site.
- Internal links connect the service pages, the process page and the contact step.
- Flag, and do not invent, the items that need the client or their web team: schema markup, the sitemap, redirects and analytics.

### GEO checklist (feeds the GEO dimension)

GEO means writing so AI answer tools (ChatGPT, Google AI Overviews, Copilot, Perplexity) quote the client correctly.

- **Answer first.** Each section opens with a one or two sentence plain answer to the question a buyer asks, then adds detail. These are the sentences AI tools lift.
- **Define the terms on the page.** The page says in one plain sentence what each key term, standard, product or method is, so a model does not invent its own meaning.
- **Name things the same way everywhere.** Use one name for the company, one for each service and one for each stage. Do not alternate between the full name, a short name and an acronym within a page or across pages.
- **Make facts extractable.** Put stages, durations, deliverables and who does what in lists or tables with complete sentences, so a model can quote them without guessing.
- **Include a real FAQ** of 5 to 8 questions that buyers ask before hiring, each answered in two to four sentences with the answer in the first sentence. Include the questions that cost a sale, such as "Do I need all of this?" and "Can you guarantee the result?"
- **State who the page is for and who it is not for.** Models quote clear scoping statements.
- **Show authorship and recency.** Where the page makes claims about standards, laws or data, name the source and the version or year, and give a review date. Do not claim a date you cannot confirm.
- **Keep key facts in text.** Not only in images, carousels, tabs or scripts.
- **Flag for the client:** structured data (Organization, Service and FAQ markup), a consistent business profile across LinkedIn and other listings, and a Bing Webmaster Tools submission, since Bing feeds ChatGPT search and Copilot.

### Deep SEO and GEO checks (run on the live page or the staged build)

Score the two dimensions from evidence. Label each finding **Seen** (you checked it on the page or in the page code) or **Judged** (your reasoning from what you read). If you could not check something, say so in one line. Never invent traffic, rankings, backlinks or review counts.

**Crawler's-eye check.** AI crawlers often do not run JavaScript, so a page that loads its copy with scripts can look empty to them.
- Read the page with JavaScript off. If the headline, subhead or main body disappears, the page fails the GEO dimension until it is fixed.
- Look for `application/ld+json` in the page code. Organization, Service and FAQPage markup in one `@graph` block is the target. Without page code access, mark it Judged and flag it for the client's web team.
- Check `robots.txt` for blocks on AI crawlers, check that `/llms.txt` exists and returns plain text and not an HTML page, check the XML sitemap, and check that a canonical tag is set.
- Check Search Console and Bing Webmaster Tools are connected. Bing feeds ChatGPT search and Copilot.

**Extractable answer block.** Near the top of the page, one self-contained paragraph of 40 to 60 words that a model can lift whole: "[Company] is a [category] for [audience]. Based in [place], working [scope]. [One proof fact from the source]." It uses full sentences and names the company and the service exactly as the rest of the site does.

**One entity statement.** The company description is identical in substance across the site, LinkedIn, directories and bios: same name, same claim, same numbers, same link. Flag any page that gives a different number or claim, because models cross-check and a contradiction costs the citation.

**Question-shaped headings.** At least some H2s match questions in the words buyers type, and each answer opens with a one or two sentence answer before the detail.

**Site-level pass (after the pages pass).**
- Map each page to one main search intent and one keyword cluster. Flag two pages that compete for the same query.
- Flag missing pages: a service, a process, a "who it is for", a pricing or how-pricing-works page, and a page for each question buyers ask before a call.
- Check internal links join the service pages, the process page and the contact step with descriptive link text.
- Check every page has its own title, description and H1.

**Measure AI visibility, do not assume it.** The grader scores how ready the copy is. It does not claim the client appears in AI answers. If the team wants that number, run the buyer's real question in two AI answer tools with web search on, record who is recommended, which sources are cited and which follow-up searches the tool ran, and repeat monthly with the same prompts. Citations tell you which outside pages to pitch. Report progress on this ladder: (1) the page is live, marked up and indexed, (2) a first outside citation, (3) a first mention in an AI answer, (4) named in the answer for a narrow segment, (5) the default recommendation.

**Ranking promises.** Results are judged over months. The copy never promises a ranking or a place in AI answers.

When SEO and brand voice pull in different directions, brand voice wins in the copy and the keyword goes in the title tag, description, subhead and H2s.

## Step 3: Top three fixes

List the three changes that would raise the score the most, ranked by impact. For each, give:

1. **What is wrong.** Quote the line.
2. **Why it costs points.** Name the dimension.
3. **The fix.** An exact rewrite, or the exact instruction, such as "replace this headline with: ...". Never "make it stronger".

## Step 4: Output the scorecard

```
## Page grade: X.X / 10    (pass mark 8.0)

Page job: [reader, service, one action]    Assumptions: [any]

### Dimensions
| Dimension | Weight | Score | Note (quote the line when under 8) |
| Headlines and marketing craft | 25% | | |
| Client brand voice | 20% | | |
| Right information | 20% | | |
| SEO fundamentals | 10% | | |
| GEO (AI answer readiness) | 10% | | |
| Human sound | 10% | | |
| Structure and conversion | 5% | | |

### Voice and AI-tell audit
| Rule | Pass/Fail | Quote |
(one row per rule in Step 1)

Penalty: -X.X    Hard stops: none / invented fact / promise the client cannot keep

### Top 3 fixes
1. ...
2. ...
3. ...

### Needs from the client
- Facts, numbers or approvals the copy cannot supply, each with where it goes on the page.
```

## The loop

Run this for every page.

1. **Draft** the page from the source using the house rules and the client voice profile.
2. **Grade** it with Steps 1 to 4.
3. **If the score is 8.0 or higher and no hard stop failed**, stop and deliver the copy with its scorecard.
4. **If not, rewrite.** Apply the three fixes and every failed audit rule. Rewrite from the fact, not by swapping banned words. Add nothing that the source does not support. Any fact the page needs and the source lacks goes on the "Needs from the client" list.
5. **Grade again from scratch.** Do not carry scores over. A rewrite that fixes one dimension often breaks another, so the full scorecard runs every round.
6. **Stop after 3 rewrite rounds.** If the page is still under 8.0, deliver the best version with its scorecard, say which dimension is holding the score down and what the client must supply to close the gap. The usual cause is a missing fact.
7. **Never raise a score by loosening a rule.** Fix the copy.

### Loop across a whole site

After every page passes on its own, run one site-level pass:

- Each page has a unique title, description and H1.
- Terms, service names, stage names and the company name are identical on every page.
- Numbers and timelines agree across pages (the assessment length on the home page matches the service page and the FAQ).
- The homepage, service pages and FAQ do not contradict each other about who the service is for.
- Each page links to the next step in the buyer's path.
- No two pages open with the same sentence shape or the same section order. Vary them.

Fix any mismatch, regrade the pages you changed, and report the final score for each page in a single table.
