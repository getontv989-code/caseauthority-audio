#!/usr/bin/env python3
"""Fixes Mash asked for on the 4 blog posts of 2026-12-04 (and only those 4 pages).
- BlogPosting schema gets "image": the post's share/cover image (its og:image, 1200 px wide).
- Author card bio gets one line of background: founder of CaseAuthority.
Runs on built output right after schema_patch.py (which adds the sister og:image tags).
Usage: fix1204_patch.py <public_dir>. Fails the build if any target page is found but not patched."""
import html, json, pathlib, re, sys

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'public')
SLUGS = ['personal-injury-keywords', 'video-marketing-for-criminal-defense-lawyers',
         'google-reviews-for-divorce-lawyers', 'marketing-to-seniors-for-estate-planning-attorneys',
         # 2026-12-07 posts get the same BlogPosting image + founder bio line
         'technical-seo-for-personal-injury-law-firms', 'call-tracking-for-criminal-defense-lawyers',
         'landing-pages-for-divorce-lawyers', 'local-citations-for-estate-planning-attorneys',
         # 2026-12-09 posts
         'in-house-marketing-vs-agency-for-law-firms', 'law-firm-marketing-statistics',
         'geo-for-law-firms', 'small-law-firm-marketing',
         # 2026-12-10 posts
         'how-to-vet-a-law-firm-marketing-agency', 'how-much-does-seo-cost-for-criminal-defense-lawyers',
         'how-much-does-a-family-law-firm-website-cost', 'estate-planning-law-firm-marketing-budget',
         # 2026-12-14 posts
         'chatgpt-ads-for-law-firms', 'law-firm-social-media-marketing-for-criminal-defense-lawyers',
         'law-firm-marketing-plan-for-divorce-lawyers', 'linkedin-for-estate-planning-lawyers',
         # 2026-12-15 posts
         'medical-malpractice-lawyer-marketing', 'law-firm-web-hosting-for-criminal-defense-lawyers',
         'child-custody-lawyer-marketing', 'estate-planning-attorney-bio',
         # 2026-12-16 posts
         'law-firm-conversion-rate-optimization', 'law-firm-seo-mistakes-criminal-defense-lawyers-make',
         'law-firm-awards-for-family-lawyers', 'attorney-advertising-rules-for-estate-planning-websites',
         # 2026-12-17 posts
         'personal-injury-seo-packages', 'how-long-does-seo-take-for-criminal-defense-lawyers',
         'family-law-seo-pricing', 'chatgpt-for-estate-planning-attorneys']
OLD_BIO = 'Armash Peer writes the CaseAuthority guides on SEO and marketing for law firms. '
NEW_BIO = ('Armash Peer is the founder of CaseAuthority, an SEO agency for law firms, '
           'and writes its guides on SEO and marketing. ')
LD_RE = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)


def meta(s, prop):
    m = re.search(r'<meta property="%s" content="([^"]*)"' % re.escape(prop), s)
    return html.unescape(m.group(1)) if m else None


def walk(o):
    if isinstance(o, dict):
        yield o
        for v in o.values():
            yield from walk(v)
    elif isinstance(o, list):
        for i in o:
            yield from walk(i)


done, bad = 0, []
for f in sorted(ROOT.rglob('*.html')):
    rel = f.relative_to(ROOT).as_posix()
    slug = next((x for x in SLUGS if rel in ('blog/%s.html' % x, 'blog/%s/index.html' % x)), None)
    if not slug:
        continue
    s = f.read_text(encoding='utf-8')
    img, w, h = meta(s, 'og:image'), meta(s, 'og:image:width'), meta(s, 'og:image:height')
    if not img or not w or int(w) < 1200:
        bad.append('%s: no og:image at least 1200 px wide' % rel)
        continue
    hits = [0]

    def ld(m):
        data = json.loads(m.group(2))
        for o in walk(data):
            if o.get('@type') == 'BlogPosting':
                o['image'] = {'@type': 'ImageObject', 'url': img, 'width': int(w), 'height': int(h or 630)}
                hits[0] += 1
        return m.group(1) + json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + m.group(3)

    s = LD_RE.sub(ld, s)
    if hits[0] != 1:
        bad.append('%s: %d BlogPosting nodes' % (rel, hits[0]))
    if s.count(OLD_BIO) == 1:
        s = s.replace(OLD_BIO, NEW_BIO)
    if s.count(NEW_BIO) != 1:
        bad.append('%s: author bio line not found' % rel)
    f.write_text(s, encoding='utf-8')
    done += 1

if done != 8:  # one post per site for each of 12-04, 12-07, 12-09, 12-10, 12-14, 12-15, 12-16, 12-17
    bad.append('expected 8 target pages (12-04 + 12-07 + 12-09 + 12-10 + 12-14 + 12-15 + 12-16 + 12-17 post), patched %d' % done)
if bad:
    print('fix1204_patch FAILED:\n' + '\n'.join(bad))
    sys.exit(1)
print('fix1204_patch: %d page(s) patched' % done)
