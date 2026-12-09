#!/usr/bin/env python3
"""table_patch.py (2026-12-09): blog tables readable on phones, desktop unchanged.

usage: python3 table_patch.py <public dir>

Every <table> inside a blog post (<article class="post") gets:
- a .ca-tbl wrapper if it has none (tables from extras_patch already have one);
- data-label on each body cell, copied from its column header;
- explicit ARIA table roles, so screen readers keep the table when CSS
  turns rows into blocks;
- class ca-tbl--stack (4+ columns: each row becomes a card on phones) or
  ca-tbl--fit (up to 3 columns: the 620px min-width is dropped so it fits).
Mobile CSS (max-width 640px only) goes in <head> once per page.
The build fails if a post table is left unpatched or a body cell lacks a label.
"""
import html, os, re, sys

MARK = 'data-ca-tblfix'
CSS = ('<style id="ca-table-css">@media (max-width:640px){'
       '.ca-tbl{overflow:visible}'
       '.ca-tbl table{min-width:0!important;width:100%;table-layout:auto}'
       '.ca-tbl caption{line-height:1.35}'
       '.ca-tbl th,.ca-tbl td{overflow-wrap:break-word}'
       '.ca-tbl--fit th,.ca-tbl--fit td{padding:9px 8px}'
       '.ca-tbl--fit thead th{font-size:.9em}'
       '.ca-tbl--stack table,.ca-tbl--stack tbody,.ca-tbl--stack tr,.ca-tbl--stack th,.ca-tbl--stack td,.ca-tbl--stack caption{display:block;width:auto}'
       '.ca-tbl--stack thead{position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}'
       '.ca-tbl--stack tbody tr{border:1px solid #e4e4e7;border-radius:8px;margin:0 0 12px;overflow:hidden;background:#fff}'
       '.ca-tbl--stack tbody th{background:#0E0E0F;color:#fff;padding:10px 14px;border:0}'
       '.ca-tbl--stack td{padding:8px 14px;border:0;border-top:1px solid #f0f0f2}'
       '.ca-tbl--stack tbody th+td{border-top:0}'
       '.ca-tbl--stack td[data-label]:not([data-label=""])::before{content:attr(data-label);display:block;font-size:.78em;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:#45454b;margin-bottom:2px}'
       '}</style>')

TABLE_RE = re.compile(r'<table\b[^>]*>.*?</table>', re.S)
CELL_RE = re.compile(r'<(th|td)\b([^>]*)>', re.S)


def strip(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s)).strip()


def add_attr(tag_open, attrs):
    # tag_open like '<td class="x">' -> insert attrs before '>'
    return tag_open[:-1] + ''.join(f' {k}="{html.escape(v)}"' for k, v in attrs) + '>'


def fix_table(t):
    m = re.search(r'<thead\b[^>]*>(.*?)</thead>', t, re.S)
    heads = [strip(x) for x in re.findall(r'<th\b[^>]*>(.*?)</th>', m.group(1), re.S)] if m else []
    ncols = len(heads) or max((len(re.findall(r'<t[hd]\b', r)) for r in re.findall(r'<tr\b.*?</tr>', t, re.S)), default=0)

    t = re.sub(r'<table\b', '<table role="table"', t, count=1) if 'role=' not in t.split('>', 1)[0] else t
    t = re.sub(r'<(thead|tbody)\b(?![^>]*role=)', r'<\1 role="rowgroup"', t)
    t = re.sub(r'<tr\b(?![^>]*role=)', '<tr role="row"', t)

    def fix_rows(body, in_head):
        def row(rm):
            r = rm.group(0)
            i = [0]
            def cell(cm):
                tag, attrs = cm.group(1), cm.group(2)
                col = i[0]; i[0] += 1
                if 'role=' in attrs:
                    return cm.group(0)
                if in_head:
                    role = 'columnheader'
                elif tag == 'th':
                    role = 'rowheader'
                else:
                    role = 'cell'
                extra = [('role', role)]
                if not in_head and tag == 'td' and 'data-label=' not in attrs:
                    extra.append(('data-label', heads[col] if col < len(heads) else ''))
                return add_attr(cm.group(0), extra)
            return CELL_RE.sub(cell, r)
        return re.sub(r'<tr\b.*?</tr>', row, body, flags=re.S)

    t = re.sub(r'(<thead\b[^>]*>)(.*?)(</thead>)', lambda mm: mm.group(1) + fix_rows(mm.group(2), True) + mm.group(3), t, flags=re.S)
    if '<tbody' in t:
        t = re.sub(r'(<tbody\b[^>]*>)(.*?)(</tbody>)', lambda mm: mm.group(1) + fix_rows(mm.group(2), False) + mm.group(3), t, flags=re.S)
    else:
        t = fix_rows(t, False)
    return t, ncols


def patch(path):
    h = open(path, encoding='utf-8').read()
    if '<article class="post"' not in h or '<table' not in h or MARK in h:
        return 0
    n = [0]

    out, pos = [], 0
    for m in TABLE_RE.finditer(h):
        t, ncols = fix_table(m.group(0))
        mod = 'ca-tbl--stack' if ncols >= 4 else 'ca-tbl--fit'
        before = h[pos:m.start()]
        w = re.search(r'<div class="ca-tbl"([^>]*)>\s*$', before)
        if w:
            before = before[:w.start()] + f'<div class="ca-tbl {mod}" {MARK}="{ncols}"{w.group(1)}>'
            out += [before, t]
        else:
            out += [before, f'<div class="ca-tbl {mod}" {MARK}="{ncols}">', t, '</div>']
        pos = m.end(); n[0] += 1
    out.append(h[pos:])
    h = ''.join(out)
    if 'id="ca-table-css"' not in h:
        if h.count('</head>') != 1:
            raise SystemExit(f'table_patch: {path} has {h.count("</head>")} </head>')
        h = h.replace('</head>', CSS + '</head>')
    open(path, 'w', encoding='utf-8').write(h)
    return n[0]


def check(path):
    h = open(path, encoding='utf-8').read()
    if '<article class="post"' not in h or '<table' not in h:
        return
    tables = TABLE_RE.findall(h)
    if h.count(f'{MARK}=') != len(tables) or 'id="ca-table-css"' not in h:
        raise SystemExit(f'table_patch: unpatched table in {path}')
    for t in tables:
        for c in re.findall(r'<td\b[^>]*>', t):
            if 'data-label=' not in c:
                raise SystemExit(f'table_patch: cell without data-label in {path}')


def main():
    root = sys.argv[1]
    pages = tables = 0
    for d, _, fs in os.walk(root):
        for f in fs:
            if f.endswith('.html'):
                p = os.path.join(d, f)
                k = patch(p)
                if k:
                    pages += 1; tables += k
                check(p)
    print(f'table_patch: {tables} table(s) on {pages} page(s)')


if __name__ == '__main__':
    main()
