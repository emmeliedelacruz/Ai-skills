#!/usr/bin/env python3
"""Lint copy for AI tells. Usage: slop_check.py FILE [FILE...]   or   ... -  (stdin)
Exit 1 if any HARD hit. WARN hits are listed but do not fail."""
import re, sys

HARD = [
    ("eyebrow: stage or step label", r"(?im)^[#>*\-\s]*(?:stage|step|phase|part|chapter)\s*[\u00b7\u2022|:/-]\s*\d+\b.*$"),
    ("eyebrow: capitals label with separator", r"(?m)^[#>*\-\s]*[A-Z0-9][A-Z0-9 &]{2,40}\s[\u00b7\u2022|]\s[A-Z0-9][A-Z0-9 &]{1,40}\s*$"),
    ("eyebrow: named in copy or notes", r"\b(?:eyebrow|kicker|overline|pre-?headline|tag ?line above)\b"),
    ("em dash", r"—|&mdash;|&#8212;"),
    ("en dash used as dash", r"\s–\s|&ndash;"),
    ("spaced hyphen as dash", r"\w\s-\s\w|\w--\w"),
    ("contrast frame: not X, it's Y", r"\b(?:it|this|that|these|they)(?:'s| is| are|’s)? ?(?:not|n['’]t) (?:just |only |about |a |an |merely )?[^.?!]{1,80}[,.;:] ?(?:it|this|that|they)(?:'s| is| are|’s| ) ?(?:about |a |an )?"),
    ("contrast frame: isn't about", r"\b(?:isn['’]t|aren['’]t|is not|are not|wasn['’]t) (?:just |only |merely )?about\b"),
    ("contrast frame: not just X but Y", r"\bnot (?:just|only|merely) [^.?!]{1,80}\bbut(?: also)?\b"),
    ("contrast frame: more than X", r"\bmore than (?:just )?(?:a|an|the) [^.?!]{1,40}, (?:it['’]s|it is|we['’]re|we are)\b"),
    ("contrast frame: Instead of/Rather than", r"(?:^|[.?!]\s+)(?:instead of|rather than) [^.?!]{1,80}, (?:we|you|it|they)\b"),
    ("contrast frame: X isn't the problem", r"\b[^.?!]{1,40}(?:isn['’]t|is not) the (?:problem|point|goal|answer)\b"),
    ("contrast frame: question isn't", r"\b(?:the )?(?:question|issue|point|goal) (?:isn['’]t|is not)\b"),
    ("announce-the-point lead-in", r"here['’]?s (?:what|the thing|the truth|the catch|why|how|everything)\b|here is what you (?:actually )?need|what (?:most people|nobody|no one|everyone) (?:miss|tell|know|get)|let['’]?s (?:break (?:it|this) down|dive in|unpack|get into)|\b(?:the truth|the reality|the bottom line) is\b|\bthe bottom line:|\bpicture this\b|\bimagine (?:a world|if|that)\b|\bat the end of the day\b"),
    ("filler opener", r"in today['’]s (?:fast[- ]paced |digital |ever[- ]changing )?(?:world|landscape|age|era)|in an? (?:era|age|world) (?:of|where)|in a world where|it['’]?s (?:worth noting|important to (?:note|remember))|needless to say|it goes without saying"),
    ("AI vocabulary", r"\b(?:leverag(?:e|es|ed|ing)|utili[sz](?:e|es|ed|ing)|harness(?:es|ed|ing)?|unlock(?:s|ed|ing)?|elevat(?:e|es|ed|ing)|empower(?:s|ed|ing)?|streamlin(?:e|es|ed|ing)|supercharg\w*|revolutioni[sz]\w*|delv(?:e|es|ed|ing)|embark\w*|unveil\w*|showcas(?:e|es|ed|ing)|underscor\w*|bolster\w*|spearhead\w*|operationali[sz]\w*|seamless(?:ly)?|robust|holistic(?:ally)?|cutting[- ]edge|best[- ]in[- ]class|world[- ]class|game[- ]chang\w*|groundbreaking|transformative|pivotal|vibrant|tapestry|realm|synerg\w*|paradigm|testament|cornerstone|turnkey|hassle[- ]free|next[- ]level|state[- ]of[- ]the[- ]art|ever[- ]evolving|navigat(?:e|es|ed|ing) the|stay ahead of the curve|move the needle|deep dive|pain points?)\b"),
    ("filler intensifier", r"\b(?:very|really|truly|genuinely|honestly|incredibly|extremely|literally|basically|actually|simply)\b"),
    ("self-praise", r"we pride ourselves|we(?: are|['’]re) passionate|our team of experts|trusted partner|holistic approach|peace of mind|we(?: have|['’]ve) got you covered"),
    ("summary closer", r"(?:^|\n)\s*(?:in summary|in conclusion|ultimately|to sum up|overall),"),
    ("emoji", "[\U0001F300-\U0001FAFF☀-➿]"),
    ("hashtag", r"(?<!\w)#[A-Za-z]\w+(?<!\d)(?=\s|$)"),
]

WARN = [
    ("eyebrow-like label (all caps line)", r"(?m)^(?:[#>*\-\s]*)(?:[A-Z0-9][A-Z0-9 ·•|/&\-]{5,60})\s*$"),
    ("semicolon", r";"),
    ("exclamation mark", r"!"),
    ("rhetorical Q then answer", r"\?\s+(?:The answer|Simple|Short answer|Spoiler|Yes|No)[:.,]"),
    ("colon reveal", r"\b(?:The result|The answer|The catch|The truth|The fix|The goal|The secret): "),
    ("mirrored pair", r"\b(?:don['’]t|do not) just [^.?!]{1,40}, (?:we|they|you) "),
    ("hedge stack", r"\b(?:may|might|could) (?:potentially|possibly|help to)\b"),
    ("fragment chain (3 one-to-three-word sentences)", r"(?:\b\w+(?: \w+){0,2}\.\s+){3}"),
    ("flattery / reassurance", r"great question|we understand how (?:challenging|hard|difficult)|can be overwhelming|don['’]t miss out|act now"),
    ("bold-lead paragraph", r"(?m)^\*\*[^*\n]{1,40}\.\*\*\s"),
    ("headline ends with colon split", r"(?m)^#{1,3} [A-Z][\w ]{1,25}: [A-Z]"),
]

def scan(label, text):
    hard = warn = 0
    for tier, rules in (("HARD", HARD), ("WARN", WARN)):
        for name, pat in rules:
            flags = re.I if name not in ("eyebrow-like label (all caps line)", "eyebrow: capitals label with separator") else 0
            for m in re.finditer(pat, text, flags):
                line = text.count("\n", 0, m.start()) + 1
                snip = text[max(0, m.start()-25): m.end()+25].replace("\n", " ")
                print(f"{label}:{line}: {tier} {name}: ...{snip}...")
                if tier == "HARD": hard += 1
                else: warn += 1
    return hard, warn

def main(argv):
    if len(argv) < 2:
        print(__doc__); return 2
    th = tw = 0
    for p in argv[1:]:
        text = sys.stdin.read() if p == "-" else open(p, encoding="utf-8").read()
        h, w = scan("stdin" if p == "-" else p, text)
        th += h; tw += w
    print(f"\n{th} hard, {tw} warn")
    return 1 if th else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))
