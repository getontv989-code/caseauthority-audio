#!/usr/bin/env python3
"""FAQ all-open on selected pages (Mash, 16 Dec 2026).

Usage: python3 faqopen_patch.py public <pi|criminal|divorce|estate> <main|blog>

On the pages listed below, every <details> in the FAQ block (<div class="acc">)
gets the open attribute, so all answers show on load and in the HTML.
Header/nav <details> menus are outside .acc and are not touched.
site.js closes the other FAQ items when one opens (toggle listener on document,
capture phase). Opening several at once would fire that and close all but one,
so the .acc block gets class "all-open" and a small inline script stops the
toggle event for .acc.all-open items before it reaches that listener
(window capture runs before document capture). Only on these pages.
Fails the build if a page is missing or the FAQ count is not as expected.
Run before sitename4_patch.py (which stays last).
"""
import os, re, sys

PAGES = {
    ('pi', 'blog'): {'blog/why-seo-for-personal-injury-lawyers-matters': 5,
                     'blog/mass-tort-marketing': 6,
                     'blog/personal-injury-lead-generation': 6,
                     'blog/personal-injury-seo-packages': 6},
    ('criminal', 'blog'): {'blog/criminal-defense-attorney-website-design': 6,
                           'blog/google-business-profile-for-criminal-defense-lawyers': 6,
                           'blog/call-tracking-for-criminal-defense-lawyers': 6,
                           'blog/how-long-does-seo-take-for-criminal-defense-lawyers': 6},
    ('divorce', 'blog'): {'blog/email-marketing-for-divorce-lawyers': 6,
                          'blog/divorce-attorney-advertising': 6,
                          'blog/divorce-leads': 6,
                          'blog/family-law-seo-pricing': 6},
    ('estate', 'blog'): {'blog/estate-planning-seminars': 6,
                         'blog/estate-planning-keywords': 6,
                         'blog/chatgpt-for-estate-planning-attorneys': 6},
    ('estate', 'main'): {'estate-planning-leads': 5},
}
SCRIPT = ('<script>/* FAQ all-open: keep every answer open on this page */'
          "window.addEventListener('toggle',function(e){var d=e.target;"
          "if(d&&d.tagName==='DETAILS'&&d.closest&&d.closest('.acc.all-open'))e.stopImmediatePropagation()},true);</script>")
ACC = '<div class="acc">'
DET = re.compile(r'<details(\s[^>]*)?>')

root, brand, mode = sys.argv[1], sys.argv[2], sys.argv[3]
pages = PAGES.get((brand, mode), {})
errors, done = [], 0
for rel, want in pages.items():
    path = next((p for p in (os.path.join(root, rel + '.html'), os.path.join(root, rel, 'index.html')) if os.path.isfile(p)), None)
    if not path:
        errors.append('missing page: ' + rel); continue
    s = open(path, encoding='utf-8').read()
    if '<div class="acc all-open">' in s and s.count(SCRIPT) == 1:
        done += 1; continue
    if s.count(ACC) != 1:
        errors.append(f'{rel}: expected 1 FAQ block, found {s.count(ACC)}'); continue
    a = s.index(ACC) + len(ACC)
    # the FAQ block is a run of sibling <details>...</details> right after the opening div
    pos, n, out = a, 0, []
    while True:
        m = re.match(r'\s*<details(\s[^>]*)?>', s[pos:])
        if not m:
            break
        attrs = m.group(1) or ''
        tag = m.group(0) if re.search(r'\bopen\b', attrs) else m.group(0)[:-1] + ' open>'
        end = s.index('</details>', pos) + len('</details>')
        out.append(tag + s[pos + m.end():end])
        pos, n = end, n + 1
    if n != want:
        errors.append(f'{rel}: expected {want} FAQ items, found {n}'); continue
    s = s[:a - len(ACC)] + '<div class="acc all-open">' + ''.join(out) + s[pos:]
    if SCRIPT not in s:
        s = s.replace('</body>', SCRIPT + '</body>', 1)
    # checks
    blk = s[s.index('<div class="acc all-open">'):pos + 40]
    opened = len(re.findall(r'<details[^>]*\bopen\b', blk))
    if opened != want or s.count(SCRIPT) != 1:
        errors.append(f'{rel}: after patch {opened}/{want} open, script x{s.count(SCRIPT)}')
        continue
    open(path, 'w', encoding='utf-8').write(s)
    done += 1
if errors:
    print('faqopen_patch FAILED:'); [print('  ' + e) for e in errors]; sys.exit(1)
print(f'faqopen_patch: {done} page(s), all FAQ answers open ({brand} {mode})')
