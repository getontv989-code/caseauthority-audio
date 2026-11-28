#!/usr/bin/env python3
"""Stop two blog posts competing with the homepage and the Local SEO service page (Mash, 2026-11-28 evening).
usage: overlap_patch.py public   (PI blog build, after homeseo_patch, before schema_patch). Fails the build on any miss."""
import sys, os, re
root = sys.argv[1]
errors = []
LSL = '<a class="in" href="/local-seo-personal-injury-lawyers">local SEO for personal injury lawyers</a>'
def path(slug):
    for p in (os.path.join(root, 'blog', slug + '.html'), os.path.join(root, 'blog', slug, 'index.html')):
        if os.path.isfile(p): return p
    errors.append('missing /blog/' + slug)
def edit(slug, pairs):
    p = path(slug)
    if not p: return
    s = open(p, encoding='utf-8').read()
    for old, new, n in pairs:
        k = s.count(old)
        if k != n:
            errors.append(f'/blog/{slug}: expected {n} of {old[:60]!r}, found {k}'); continue
        s = s.replace(old, new)
    open(p, 'w', encoding='utf-8').write(s)
    return s
# 1. multi-location post: one in-body link to the Local SEO service page
s1 = edit('multi-location-seo-for-personal-injury-law-firms', [
    ('For a single office injury firm, that is a sound plan.',
     f'For a single office injury firm, that is a sound plan, and our page on {LSL} covers it in detail.', 1)])
# 3. Why SEO Matters: drop the local SEO heading that mirrors the Is Local SEO post and the service page
s3 = edit('why-seo-for-personal-injury-lawyers-matters', [
    ('Is local SEO worth it for personal injury attorneys?', 'Is local search worth the effort for an injury firm?', 3)])
def body(s):
    m = s[s.find('<main'):s.find('</main>')]
    return re.sub(r'<script.*?</script>', '', m, flags=re.S)
if s1 is not None:
    b = body(s1)
    if b.count(LSL) != 1: errors.append('multi-location: expected 1 in-body Local SEO link')
if s3 is not None:
    b = body(s3); v = re.sub(r'<[^>]+>', ' ', b)
    if re.search(r'(?i)local seo worth it for personal injury', v): errors.append('why-seo: local SEO heading still present')
    if len(re.findall(r'(?i)personal injury seo', v)) != 1: errors.append('why-seo: expected exactly 1 "personal injury SEO" (the homepage link)')
    if b.count(LSL) != 1: errors.append('why-seo: lost its link to the Local SEO service page')
for s in (s1, s3):
    if s is not None and '—' in body(s): errors.append('em dash in body')
if errors:
    print('overlap_patch FAILED:'); [print('  ' + e) for e in errors]; sys.exit(1)
print('overlap_patch: OK')
