#!/usr/bin/env python3
"""In-article extras for blog posts (added 2026-12-02 for Mash's rewrite brief).

usage: extras_patch.py <public dir>

1. "From our audits" box: a paragraph that starts with "From our audits. " becomes
   <aside class="ca-audit">, titled by its bold lead. Allowed only on AUDIT_SLUGS;
   the build fails if the box text shows up on any other post.
2. Tables: a paragraph holding only {{table:<name>}} is replaced by TABLES[<name>].
   The build fails if a marker is left or a table is unknown.
Runs after sources_patch and before cta_patch. Idempotent.
"""
import sys, os, re, html

PUB = sys.argv[1]
AUDIT_SLUGS = {'workers-comp-lawyer-marketing', 'criminal-defense-leads'}
MARK = 'data-ca-extras'

TABLES = {
    'pi-inhouse-agency': {
        'caption': 'In-house, agency and hybrid marketing compared',
        'head': ['', 'In-house team', 'Agency', 'Hybrid'],
        'rows': [
            ['Knows your firm', 'Best. Works inside the firm every day', 'Needs your input and access', 'Good. The in-house lead brings the context'],
            ['Range of skills', 'Limited to the people you hire', 'Wide. Several specialists', 'Wide, with one owner inside'],
            ['Speed of small changes', 'Fast', 'Depends on the agreement', 'Fast for small jobs, planned for big ones'],
            ['Costs to plan for', 'Salary, benefits, tools, training, management time', 'Monthly fee and your staff time', 'One salary plus a smaller outside fee'],
            ['If someone leaves', 'Knowledge can leave with them', 'The agency covers the gap', 'The firm keeps the plan and the accounts'],
            ['Best fit', 'Larger firms with steady, varied work', 'Smaller firms that need several skills', 'Growing firms with several offices'],
        ],
        'note': 'General comparison for illustration. Costs, quality and fit vary by firm, market and provider.',
    },
    'criminal-search-demand': {
        'caption': 'Estimated US monthly searches and cost per click, criminal defense searches (Semrush, 9 December 2026)',
        'head': ['Search term', 'Est. monthly US searches', 'Avg. cost per click (USD)'],
        'rows': [
            ['dui lawyer', '450,000', '$38.83'],
            ['criminal defense attorney', '90,500', '$20.12'],
            ['criminal defense attorney near me', '22,200', '$17.00'],
            ['dui attorney', '22,200', '$38.39'],
            ['dui lawyer near me', '18,100', '$25.05'],
            ['dwi lawyer', '18,100', '$38.83'],
            ['domestic violence lawyer', '12,100', '$19.96'],
            ['federal criminal defense attorney', '6,600', '$23.06'],
            ['sex crimes lawyer', '6,600', '$24.18'],
            ['assault lawyer', '6,600', '$23.80'],
            ['expungement lawyer', '5,400', '$7.66'],
            ['theft lawyer', '2,900', '$14.31'],
            ['drug lawyer', '2,900', '$14.19'],
            ['how much does a criminal lawyer cost', '720', '$5.11'],
            ['do i need a lawyer for a dui', '140', '$16.31'],
        ],
        'note': 'Semrush Keyword Overview, US database, read 9 December 2026. Figures are estimates and change month to month.',
    },
    'criminal-lead-sources': {
        'caption': 'Criminal defense lead sources compared',
        'head': ['Source', 'Cost', 'Speed', 'Is the lead shared?', 'Who owns it'],
        'rows': [
            ['Google search and maps (SEO)', 'Time and work to build pages and reviews, with no fee per lead', 'Slow to start, then steady', 'No. The person contacts your firm directly', 'Your firm'],
            ['Referrals', 'Time spent on relationships. Bar rules limit paying for them', 'Slow to build', 'Rarely', 'Your firm, through the referrer\'s trust'],
            ['Legal directories', 'Listing or upgrade fees', 'Weeks', 'Yes. Your profile sits beside rival firms', 'The directory owns the page and its traffic'],
            ['Paid search ads', 'A charge for each click, whether or not the person calls', 'Days', 'No, but the flow stops when spending stops', 'You keep the contact. The ad platform controls the traffic'],
            ['Lead vendors', 'A fee per lead or per call', 'Days', 'Often, depending on the vendor', 'The vendor controls the source'],
        ],
        'note': 'General comparison. Terms, prices and rules vary by vendor, market and state.',
    },
}

CSS = ('<style id="ca-extras-css">'
       '.ca-audit{margin:28px 0;padding:20px 22px;border:1px solid #e6dfd2;border-left:4px solid var(--ca-gold,#CEAA32);'
       'background:var(--ca-cream,#F5F1EA);border-radius:4px}'
       '.ca-audit p{margin:0}.ca-audit strong{display:block;margin-bottom:6px;font-size:.82em;letter-spacing:.06em;text-transform:uppercase}'
       '.ca-tbl{margin:24px 0;overflow-x:auto;-webkit-overflow-scrolling:touch}'
       '.ca-tbl table{width:100%;min-width:620px;border-collapse:collapse;font-size:.92em;line-height:1.45}'
       '.ca-tbl caption{text-align:left;font-weight:600;padding:0 0 10px}'
       '.ca-tbl th,.ca-tbl td{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid #e4e4e7}'
       '.ca-tbl thead th{background:#0E0E0F;color:#fff;font-weight:600}'
       '.ca-tbl tbody th{font-weight:600}'
       '.ca-tbl-note{font-size:.85em;color:#45454b;margin:8px 0 0}'
       '</style>')


def table_html(t):
    e = lambda x: html.escape(x, quote=False)
    head = ''.join(f'<th scope="col">{e(c)}</th>' for c in t['head'])
    rows = ''.join('<tr><th scope="row">' + e(r[0]) + '</th>' + ''.join(f'<td>{e(c)}</td>' for c in r[1:]) + '</tr>'
                   for r in t['rows'])
    return (f'<div class="ca-tbl" {MARK}="table" role="region" aria-label="{html.escape(t["caption"])}" tabindex="0">'
            f'<table><caption>{e(t["caption"])}</caption><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>'
            f'<p class="ca-tbl-note">{e(t["note"])}</p></div>')


def patch(path):
    h = open(path, encoding='utf-8').read()
    if '<article class="post"' not in h or MARK in h:
        return 0
    slug = os.path.basename(os.path.dirname(path)) if os.path.basename(path) == 'index.html' else os.path.splitext(os.path.basename(path))[0]
    n = 0
    boxes = re.findall(r'<p>From our audits\. ', h)
    if boxes:
        if slug not in AUDIT_SLUGS:
            raise SystemExit(f'extras_patch: "From our audits" box not allowed on {slug}')
        if len(boxes) != 1:
            raise SystemExit(f'extras_patch: {slug} has {len(boxes)} audit boxes, expected 1')
        h, k = re.subn(r'<p>From our audits\. (.*?)</p>',
                       lambda m: f'<aside class="ca-audit" {MARK}="audit" aria-label="From our audits"><p><strong>From our audits.</strong> {m.group(1)}</p></aside>',
                       h, count=1, flags=re.S)
        n += k
    elif slug in AUDIT_SLUGS:
        raise SystemExit(f'extras_patch: {slug} is missing its "From our audits" box')

    def tab(m):
        name = m.group(1)
        if name not in TABLES:
            raise SystemExit(f'extras_patch: unknown table {name} in {slug}')
        return table_html(TABLES[name])
    h, k = re.subn(r'<p>\{\{table:([a-z0-9-]+)\}\}</p>', tab, h)
    n += k
    if '{{table:' in h:
        raise SystemExit(f'extras_patch: table marker left in {slug}')
    if n:
        if '—' in h or '&mdash;' in h:
            raise SystemExit(f'extras_patch: em dash in {slug}')
        h = h.replace('</head>', CSS + '</head>', 1)
        open(path, 'w', encoding='utf-8').write(h)
    return n


done = 0
for root, _, files in os.walk(os.path.join(PUB, 'blog')):
    for fn in files:
        if fn.endswith('.html'):
            done += patch(os.path.join(root, fn))
print(f'extras_patch: {done} extras')
