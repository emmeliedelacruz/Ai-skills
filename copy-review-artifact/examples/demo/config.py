# Demo: a tiny fictional page, so you can see the kit work. Build with:
#   python3 ../../assets/build_review.py config.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets"))
from suggestions_api import occ, make_adder

BASE = "base.html"
OUT = "out/review.html"
TITLE = "Northline Bookkeeping: Copy Review"
ORIGINAL_TITLE = "Northline Bookkeeping"
SEARCH_META = "A demo copy review for a small bookkeeping homepage. Tracked suggestions can be accepted or rejected one by one, with original and final views, a scorecard and approval."
CLIENT = "Northline"
LS_KEY = "demo-copy-review-v1"
LINT = "../../../client-copywriter/scripts/slop_check.py"
PENALTY_BEFORE = 2.0
PENALTY_AFTER = 0.0
NOT_CHANGED = "The button label and the three cards were already complete sentences or plain labels and are untouched."

S = []; add = make_adder(S)
add("s01", "Eyebrow", "Hero, label above the headline", "A label above a headline repeats what the headline and subhead say.",
    [occ('<div class="kicker">Bookkeeping for small teams</div>', None, kind="block")], mode="delete")
add("s02", "Headline", "Hero headline", "The old line named no result. The new line says what the reader gets.",
    [occ('Your books, simplified.', 'Your books close by the tenth, so you always know where the business stands.', stack=True)])
add("s03", "Clarity", "Hero subhead", "The old copy used stock phrases and a contrast frame. The new copy says what the service does.",
    [occ("We leverage best-in-class tools to deliver seamless bookkeeping. It's not just numbers, it's peace of mind.",
         "We reconcile your accounts every month and send you a one-page summary you can read in five minutes.")])
add("s04", "Headline", "How it works, headline", "'How it works' names the section. The new line states the outcome.",
    [occ('How it works', 'You get three things every month without chasing anyone.')])
add("s05", "Fragment", "Third card", "The card title had no verb.",
    [occ('<h3>Tax-ready</h3>', '<h3>Your taxes are ready.</h3>', kind="block")])
add("s06", "Headline", "Closing headline", "'Let's talk.' promises nothing. The new line says what the call gives you.",
    [occ("Let's talk.", 'You leave the call with a fixed monthly price.', stack=True)])
S_ = S
SUGGESTIONS = S
META = [dict(id="m01", tag="SEO", where="Title tag", reason="Leads with the words a buyer searches for.",
             old="Northline Bookkeeping", new="Monthly bookkeeping for small teams | Northline")]
NEEDS = [dict(id="n1", q="Is the tenth of the month the real close date?", why="The page says accounts are reconciled by the tenth. The copy keeps that figure and cannot confirm it.")]
DIMS = [("Headlines and marketing craft", 25, 4.0, 8.0, "Two headlines named sections and one promised nothing."),
        ("Brand voice", 20, 5.0, 8.0, "Stock phrases replaced with what the service does."),
        ("Right information", 20, 7.0, 7.5, "Price and timing are present. The close date needs confirming."),
        ("SEO fundamentals", 10, 5.0, 7.5, "Title tag suggested."),
        ("GEO (AI answer readiness)", 10, 5.0, 6.5, "No FAQ in the demo."),
        ("Human sound", 10, 5.0, 8.0, "Contrast frame and stock vocabulary removed."),
        ("Structure and conversion", 5, 7.0, 8.0, "One action per section.")]
AUDIT = [("No eyebrows", "Fail", "Pass", "One label above the hero headline."),
         ("No fragments", "Fail", "Pass", "Headings and a card title had no verb."),
         ("No contrast frames", "Fail", "Pass", "'It's not just numbers, it's peace of mind.'"),
         ("No stock vocabulary", "Fail", "Pass", "'leverage', 'best-in-class', 'seamless'.")]
