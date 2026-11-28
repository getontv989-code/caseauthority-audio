#!/usr/bin/env python3
"""Make the Why SEO Matters post the target for "local SEO for personal injury lawyers" (Mash, 2026-11-28 evening); homepage keeps "personal injury SEO".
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
WHY = '/blog/why-seo-for-personal-injury-lawyers-matters'
LSW = f'<a class="in" href="{WHY}">local SEO for personal injury lawyers</a>'
# 1. multi-location post: one new in-body link, phrase -> Why SEO Matters post (Mash: that post owns the phrase)
s1 = edit('multi-location-seo-for-personal-injury-law-firms', [
    ('For a single office injury firm, that is a sound plan.',
     f'For a single office injury firm, that is a sound plan, and our guide to {LSW} explains why it matters so much.', 1)])
# 2. Is Local SEO Worth It post: repoint its phrase link to the Why SEO Matters post
s2 = edit('is-local-seo-worth-it-for-personal-injury-attorneys', [
    (f'Our page on {LSL} explains each part in more detail.', f'Our guide to {LSW} explains why it matters so much for injury firms.', 1)])
# 3. Why SEO Matters post: strengthen the phrase in its q6 heading, stop sending the phrase away
s3 = edit('why-seo-for-personal-injury-lawyers-matters', [
    ('Is local SEO worth it for personal injury attorneys?', 'Is local SEO for personal injury lawyers worth it?', 3),
    (f'on our {LSL} page', 'on our <a class="in" href="/local-seo-personal-injury-lawyers">local SEO service</a> page', 1)])
def body(s):
    m = s[s.find('<main'):s.find('</main>')]
    return re.sub(r'<script.*?</script>', '', m, flags=re.S)
if s1 is not None and body(s1).count(LSW) != 1: errors.append('multi-location: expected 1 in-body link to Why SEO Matters')
if s2 is not None:
    b = body(s2)
    if b.count(LSW) != 1 or LSL in b: errors.append('is-local: phrase link not repointed')
if s3 is not None:
    b = body(s3); v = re.sub(r'<[^>]+>', ' ', b)
    if 'Is local SEO for personal injury lawyers worth it?</h2>' not in b: errors.append('why-seo: heading missing')
    if LSL in b: errors.append('why-seo: still sends the phrase to another page')
    if len(re.findall(r'(?i)personal injury seo', v)) != 1: errors.append('why-seo: expected exactly 1 "personal injury SEO" (the homepage link)')
for s in (s1, s2, s3):
    if s is not None and '—' in body(s): errors.append('em dash in body')
if errors:
    print('overlap_patch FAILED:'); [print('  ' + e) for e in errors]; sys.exit(1)
print('overlap_patch: OK')
