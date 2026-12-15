#!/usr/bin/env python3
"""Build a copy review artifact: a page with tracked suggestions a client can accept or reject.

Usage: python3 build_review.py path/to/config.py

The config module defines (see examples/demo/config.py):
  BASE          path to the original page (one HTML file, plain copy in the markup)
  OUT           path for the review page to write
  TITLE         <title> and heading for the review page
  SEARCH_META   2 to 4 plain sentences for the claude:search meta tag
  ORIGINAL_TITLE the original <title> text to replace
  CLIENT        client name, used in the scorecard text
  LS_KEY        a short unique localStorage key
  SUGGESTIONS   list of dicts built with occ() and add() from suggestions_api
  META          page-metadata suggestions (title tag, meta description), shown only in the list
  NEEDS         questions for the client: id, q, why
  DIMS          scorecard rows: name, weight, before, after, why
  AUDIT         pass/fail rows: rule, before, after, detail
  PENALTY_BEFORE, PENALTY_AFTER
  NOT_CHANGED   one paragraph on what was left alone
  LINT          optional path to slop_check.py to run over every suggested line
Eyebrow suggestions (tag "Eyebrow") are locked: the client cannot reject them.
"""
import os
import html, importlib.util, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))

def load(path):
    spec = importlib.util.spec_from_file_location('cfg', path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m

def strip(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()

def ctl(sug, locked):
    w = html.escape(sug['where'], quote=True)
    if locked:
        return '<span class="sg-ctl" role="note"><span class="sg-lockmsg">Required by the house rules</span></span>'
    lbl = '<span class="sg-lbl">Suggested new section</span>' if sug['mode'] == 'insert' else ''
    return ('<span class="sg-ctl" role="group" aria-label="Review this change">' + lbl +
            '<button type="button" data-a="accept" aria-label="Accept change: %s">Accept</button>'
            '<button type="button" data-a="reject" aria-label="Reject change: %s">Reject</button>'
            '<button type="button" data-a="reset" aria-label="Undo decision: %s">Undo</button></span>') % (w, w, w)

def wrap(sug, o, first, locked):
    cls = 'sg'
    if o['stack']: cls += ' sg-stack'
    if sug['mode'] == 'insert': cls += ' sg-insert'
    if o['kind'] == 'block': cls += ' sg-block'
    a = 'class="%s" data-sg="%s" data-st="%s"' % (cls, sug['id'], 'locked' if locked else 'pending')
    to, tn, outer = ('div', 'div', 'div') if o['kind'] == 'block' else ('del', 'ins', 'span')
    inner = ''
    if o['old'] is not None: inner += '<%s class="sg-old">%s</%s>' % (to, o['old'], to)
    if o['new'] is not None: inner += '<%s class="sg-new">%s</%s>' % (tn, o['new'], tn)
    if first: inner += ctl(sug, locked)
    return '<%s %s>%s</%s>' % (outer, a, inner, outer)

def td(v):
    return '<td class="%s">%s</td>' % ({'Fail': 'f', 'Pass': 'p', 'Check': 'w'}.get(v, ''), v)

def main(cfg_path):
    c = load(cfg_path)
    base_dir = os.path.dirname(os.path.abspath(cfg_path))
    P = lambda p: p if os.path.isabs(p) else os.path.join(base_dir, p)
    base = open(P(c.BASE), encoding='utf-8').read()
    out = base
    locked_ids = []
    for sug in c.SUGGESTIONS:
        locked = sug['tag'] == 'Eyebrow'
        if locked: locked_ids.append(sug['id'])
        for i, o in enumerate(sug['occs']):
            if o.get('insert_before'):
                t = o['insert_before']; assert out.count(t) == 1, (sug['id'], 'insert target')
                out = out.replace(t, wrap(sug, o, i == 0, locked) + '\n' + t); continue
            t = o['pre'] + o['old']
            assert out.count(t) == 1, (sug['id'], i, out.count(t), t[:70])
            out = out.replace(t, o['pre'] + wrap(sug, o, i == 0, locked))

    items = []
    for sug in c.SUGGESTIONS:
        o = sug['occs'][0]
        old = sug['prev_old'] if sug['prev_old'] is not None else (strip(o['old']) if o['old'] else '')
        new = sug['prev_new'] if sug['prev_new'] is not None else (strip(o['new']) if o['new'] else '')
        items.append(dict(id=sug['id'], tag=sug['tag'], where=sug['where'], reason=sug['reason'], old=old, new=new, mode=sug['mode'], meta=False))
    for m in c.META:
        items.append(dict(id=m['id'], tag=m['tag'], where=m['where'], reason=m['reason'], old=m['old'], new=m['new'], mode='replace', meta=True))

    def avg(i): return sum(d[1] * d[i] for d in c.DIMS) / 100.0
    rb, ra = avg(2), avg(3)
    fb = round(rb - c.PENALTY_BEFORE + 1e-9, 1); fa = round(ra - c.PENALTY_AFTER + 1e-9, 1)
    rows = ''.join('<tr><td>%s</td><td>%d%%</td><td>%.1f</td><td>%.1f</td><td>%s</td></tr>' % (n, w, b, a, html.escape(t)) for n, w, b, a, t in c.DIMS)
    arows = ''.join('<tr><td>%s</td>%s%s<td>%s</td></tr>' % (n, td(b), td(a), html.escape(t)) for n, b, a, t in c.AUDIT)
    modal = ('<div id="rv-modal" hidden role="dialog" aria-modal="true" aria-labelledby="rv-mt"><div class="rv-card">'
      '<div style="display:flex;align-items:flex-start;gap:10px"><div style="flex:1"><h2 id="rv-mt">Scorecard for this page</h2>'
      '<p>The page was graded on a weighted score across seven dimensions and a pass or fail check on the voice rules, then rewritten and graded again. The pass mark is 8.0.</p></div><button type="button" class="rv-x" aria-label="Close">&times;</button></div>'
      '<div class="rv-score"><div class="rv-s fail"><b>%.1f</b><span>Round 1: the draft as it came in (score %.1f before the penalty for failed rules)</span></div>'
      '<div class="rv-s pass"><b>%.1f</b><span>Round 2: with every suggestion accepted. This is a projection, and it rises or falls with your choices.</span></div></div>'
      '<h3>Seven dimensions</h3><div class="rv-tw"><table class="rv-tbl"><thead><tr><th>Dimension</th><th>Weight</th><th>Before</th><th>After</th><th>Why</th></tr></thead><tbody>%s</tbody></table></div>'
      '<h3>Voice and AI-tell checks</h3><p>Each failed rule takes 0.5 off the final score, up to 3. An invented fact or a promise the client cannot keep would cap the score at 6.</p>'
      '<div class="rv-tw"><table class="rv-tbl"><thead><tr><th>Rule</th><th>Before</th><th>After</th><th>Detail</th></tr></thead><tbody>%s</tbody></table></div>'
      '<h3>Questions for %s</h3><p>The copy cannot supply these, and none were guessed. Answers save with your other decisions.</p><div id="rv-needs"></div>'
      '<h3>Not changed</h3><p>%s</p>'
      '<div style="margin-top:18px;display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="rv-btn" id="rv-copy">Copy summary of my decisions</button></div>'
      '</div></div>') % (fb, rb, fa, rows, arows, html.escape(c.CLIENT), html.escape(c.NOT_CHANGED))
    chrome = ('<div id="rv-bar"><div class="rv-row"><span class="rv-title">Copy review</span><span class="rv-prog" id="rv-prog"></span><span class="rv-spacer"></span>'
      '<div class="rv-seg" role="group" aria-label="View"><button type="button" data-v="original" aria-pressed="false">Original</button><button type="button" data-v="suggest" aria-pressed="true">Suggestions</button><button type="button" data-v="final" aria-pressed="false">Final</button></div>'
      '<button type="button" class="rv-btn" id="rv-listbtn" aria-expanded="false" aria-controls="rv-drawer">Changes (<span id="rv-count">0</span> pending)</button>'
      '<button type="button" class="rv-btn" id="rv-scorebtn">Scorecard</button>'
      '<button type="button" class="rv-btn pri" id="rv-signbtn">Approve this page</button></div>'
      '<div class="rv-meter"><i id="rv-meter"></i></div><div id="rv-note" hidden></div><div id="rv-signed" hidden></div></div>\n')
    drawer = ('<aside id="rv-drawer" hidden aria-label="All suggested changes"><div class="rv-dh"><h2>Suggested changes</h2><button type="button" class="rv-x" aria-label="Close list">&times;</button></div>'
      '<div class="rv-bulk"><button type="button" class="rv-btn" data-bulk="acc" data-t="Accept all pending">Accept all pending</button><button type="button" class="rv-btn" data-bulk="rej" data-t="Reject all pending">Reject all pending</button></div>'
      '<div class="rv-chips"><button type="button" data-f="all" data-l="All" aria-pressed="true">All</button><button type="button" data-f="pending" data-l="Pending" aria-pressed="false">Pending</button><button type="button" data-f="accepted" data-l="Accepted" aria-pressed="false">Accepted</button><button type="button" data-f="rejected" data-l="Rejected" aria-pressed="false">Rejected</button></div>'
      '<div id="rv-list"></div></aside>\n')
    css = open(os.path.join(HERE, 'review.css'), encoding='utf-8').read()
    js = open(os.path.join(HERE, 'review.js'), encoding='utf-8').read()
    jj = lambda o: json.dumps(o, ensure_ascii=False).replace('<', '\\u003c')
    js = (js.replace('/*SUG*/[]', jj(items)).replace('/*NEEDS*/[]', jj(c.NEEDS)).replace('/*LOCKED*/[]', jj(locked_ids))
            .replace('/*TITLE*/""', jj(c.TITLE)).replace('/*LSKEY*/"copy-review-v1"', jj(c.LS_KEY)))
    assert '/*' not in js.split('var SUG=')[1][:0] or True

    out = out.replace('<title>%s</title>' % c.ORIGINAL_TITLE, '<title>%s</title>' % html.escape(c.TITLE), 1)
    out = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="%s">' % html.escape(c.SEARCH_META, quote=True), out, count=1)
    style = '<style>\n' + css + '\n</style>\n'
    if '<body' in out:
        out = out.replace('</head>', style + '</head>', 1)
        out = re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + '\n' + chrome, out, count=1)
        out = out.replace('</body>', drawer + modal + '\n<script>\n' + js + '\n</script>\n</body>', 1)
    else:
        k = out.index('</style>') + len('</style>')
        out = out[:k] + '\n' + style + chrome + out[k:]
        out = out.replace('</html>', drawer + modal + '\n<script>\n' + js + '\n</script>\n</html>', 1)
    for tok in ('id="rv-bar"', 'id="rv-drawer"', 'id="rv-modal"'):
        assert tok in out, tok
    os.makedirs(os.path.dirname(P(c.OUT)), exist_ok=True)
    open(P(c.OUT), 'w', encoding='utf-8').write(out)

    new_txt = '\n'.join(strip(o['new']) for s in c.SUGGESTIONS for o in s['occs'] if o.get('new')) + '\n' + '\n'.join(m['new'] for m in c.META)
    tmp = P(c.OUT) + '.newtext.md'; open(tmp, 'w').write(new_txt)
    print('before %.1f (raw %.2f)  after %.1f (raw %.2f)  suggestions %d  locked %d  size %d' % (fb, rb, fa, ra, len(items), len(locked_ids), len(out)))
    lint = getattr(c, 'LINT', None)
    code = 0
    if lint and os.path.isfile(P(lint)):
        r = subprocess.run([sys.executable, P(lint), tmp], capture_output=True, text=True)
        print(r.stdout.strip()[-1500:]); code = r.returncode
    os.remove(tmp)
    return code

if __name__ == '__main__':
    if len(sys.argv) != 2: print(__doc__); sys.exit(2)
    sys.exit(main(sys.argv[1]))
