#!/usr/bin/env python3
"""Internal-link fixes on seopersonalinjurylawyer.com (Mash, 2026-12-05). Reverses overlap_patch's 2026-11-29 repoint.
1. "local SEO for personal injury lawyers" links point to /local-seo-personal-injury-lawyers (not the Why SEO Matters post).
2. One new in-body link to /blog/mass-tort-marketing on 5 posts + /services.
3. Services card label "Personal Injury SEO Services" -> "Recommended SEO Services" on 4 posts.
usage: linkfix_patch.py public main   (PI main build, runs LAST)
       linkfix_patch.py public blog   (PI blog build, runs LAST)
Fails the build on any miss. Does not touch the Why SEO Matters post or the guide."""
import sys, os, re
root, MODE = sys.argv[1], sys.argv[2]
errors = []
WHY = '/blog/why-seo-for-personal-injury-lawyers-matters'
LOC = '/local-seo-personal-injury-lawyers'
MT = '/blog/mass-tort-marketing'
PHRASE = 'local SEO for personal injury lawyers'
BAD = re.compile(r'<a\b[^>]*href="' + re.escape(WHY) + r'"[^>]*>\s*' + re.escape(PHRASE) + r'\s*</a>', re.I)
GOOD = re.compile(r'<a\b[^>]*href="' + re.escape(LOC) + r'"[^>]*>\s*' + re.escape(PHRASE) + r'\s*</a>', re.I)

def mt(anchor):
    return f'<a class="in" href="{MT}">{anchor}</a>'

def find(rel):
    for p in (os.path.join(root, rel + '.html'), os.path.join(root, rel, 'index.html')):
        if os.path.isfile(p): return p
    errors.append('missing /' + rel)

def edit(rel, pairs):
    p = find(rel)
    if not p: return None
    s = open(p, encoding='utf-8').read()
    for old, new, n in pairs:
        k = s.count(old)
        if k != n:
            errors.append(f'/{rel}: expected {n} of {old[:70]!r}, found {k}'); continue
        s = s.replace(old, new)
    open(p, 'w', encoding='utf-8').write(s)
    return s

def body(s):
    m = s[s.find('<main'):s.find('</main>')]
    return re.sub(r'<script.*?</script>', '', m, flags=re.S)

MASS = {}   # rel -> anchor, checked below
if MODE == 'main':
    # 1. homepage FAQ link only (title, H1 and every other homepage link untouched)
    edit('index', [(f'See <a href="{WHY}">{PHRASE}</a>.</p>', f'See <a href="{LOC}">{PHRASE}</a>.</p>', 1)])
    # 2. /services: new sentence in the "Which service should a personal injury firm start with?" FAQ answer (+ its FAQPage text)
    A = 'The free audit shows where your firm stands and which channel will move signed cases fastest.'
    S = ' Firms that handle product, drug or exposure cases can also read our guide to {}, which covers how those campaigns differ from local injury work.'
    edit('services', [(A + '</p>', A + S.format(mt('mass tort marketing')) + '</p>', 1),
                      (A + '"}', A + S.format('mass tort marketing') + '"}', 1)])
    MASS['services'] = 'mass tort marketing'
elif MODE == 'blog':
    # 1. every blog page: repoint the phrase from the Why SEO Matters post to the Local SEO page
    #    (two posts said "guide" for the Why post; they now say "page" because the target is a service page)
    edit('blog/is-local-seo-worth-it-for-personal-injury-attorneys', [
        (f'Our guide to <a class="in" href="{WHY}">{PHRASE}</a> explains why it matters so much for injury firms.',
         f'Our page on <a class="in" href="{LOC}">{PHRASE}</a> explains each part in more detail.', 1)])
    edit('blog/multi-location-seo-for-personal-injury-law-firms', [
        (f'and our guide to <a class="in" href="{WHY}">{PHRASE}</a>', f'and our page on <a class="in" href="{LOC}">{PHRASE}</a>', 1)])
    for dp, _, fs in os.walk(os.path.join(root, 'blog')):
        for f in fs:
            if not f.endswith('.html'): continue
            p = os.path.join(dp, f); s = open(p, encoding='utf-8').read()
            n = BAD.sub(lambda m: m.group(0).replace(f'href="{WHY}"', f'href="{LOC}"'), s)
            if n != s: open(p, 'w', encoding='utf-8').write(n)
    # 2. mass tort links (new sentences, one per post)
    edit('blog/personal-injury-lead-generation', [(
        'Others sell the same lead to several firms.</p>',
        'Others sell the same lead to several firms.</p><p>Mass tort cases work a little differently, because a firm may need many people who used the same product or were exposed to the same thing. Our guide to '
        + mt('mass tort lead generation') + ' covers where those leads come from and how to judge them.</p>', 1)])
    MASS['blog/personal-injury-lead-generation'] = 'mass tort lead generation'
    edit('blog/personal-injury-intake-form', [(
        'Here is a simple checklist you can compare with your own form.</p>',
        'Here is a simple checklist you can compare with your own form. If your firm also takes mass tort cases, those calls need their own questions, such as which product or drug the person used and when, and our guide to '
        + mt('mass tort intake') + ' explains why intake can decide whether a campaign pays off.</p>', 1)])
    MASS['blog/personal-injury-intake-form'] = 'mass tort intake'
    edit('blog/personal-injury-lawyer-advertising', [(
        'and less behind case types that rarely fit their practice.</p>',
        'and less behind case types that rarely fit their practice.</p><p>Mass torts are a case type of their own. A campaign often looks for many people affected by the same product, drug or exposure, and it raises its own questions about ad rules and intake. Our guide to '
        + mt('mass tort advertising') + ' explains how those campaigns differ from a local injury ad.</p>', 1)])
    MASS['blog/personal-injury-lawyer-advertising'] = 'mass tort advertising'
    edit('blog/how-to-get-personal-injury-clients', [(
        'Exclusive leads cost more and are worth testing only with clear refund terms for bad leads.</p>',
        'Exclusive leads cost more and are worth testing only with clear refund terms for bad leads.</p><p>Firms that take mass tort cases often buy leads in larger batches, because one campaign may need many people with the same product or exposure. Our guide to '
        + mt('mass tort leads') + ' covers where they come from and what to check before you buy.</p>', 1)])
    MASS['blog/how-to-get-personal-injury-clients'] = 'mass tort leads'
    edit('blog/law-firm-marketing-plan', [(
        'Once those are working, the plan can widen.</p>',
        'Once those are working, the plan can widen. If your firm handles mass torts, give them their own line in the plan, with a separate budget and intake process, because those campaigns run on a different timeline from local injury cases. Our guide to '
        + mt('mass tort marketing') + ' explains how they work.</p>', 1)])
    MASS['blog/law-firm-marketing-plan'] = 'mass tort marketing'
    # 3. Services card label on 4 posts
    OLDL = f'<span class="rel-t">Personal Injury SEO Services</span>'
    for slug in ('personal-injury-keywords', 'personal-injury-lawyer-commercials', 'spanish-seo-for-personal-injury-lawyers', 'workers-comp-lawyer-marketing'):
        edit('blog/' + slug, [(OLDL, '<span class="rel-t">Recommended SEO Services</span>', 1)])
    # no blog page may keep a card with the old label
    for dp, _, fs in os.walk(os.path.join(root, 'blog')):
        for f in fs:
            if f.endswith('.html') and OLDL in open(os.path.join(dp, f), encoding='utf-8').read():
                errors.append('old card label left: ' + os.path.join(dp, f))
else:
    print('linkfix_patch: mode must be main or blog'); sys.exit(1)

# checks: no page sends the phrase to the Why post; each mass tort page has exactly one in-body link with the right anchor
for dp, _, fs in os.walk(root):
    for f in fs:
        if f.endswith('.html') and BAD.search(open(os.path.join(dp, f), encoding='utf-8').read()):
            errors.append('still links the phrase to the Why SEO Matters post: ' + os.path.join(dp, f))
for rel, anchor in MASS.items():
    p = find(rel)
    if not p: continue
    b = body(open(p, encoding='utf-8').read())
    links = re.findall(r'<a\b[^>]*href="' + re.escape(MT) + r'"[^>]*>(.*?)</a>', b)
    if links != [anchor]: errors.append(f'/{rel}: expected 1 in-body mass tort link "{anchor}", found {links}')
    if '—' in b: errors.append(f'/{rel}: em dash in body')
if errors:
    print('linkfix_patch FAILED:'); [print('  ' + e) for e in errors]; sys.exit(1)
print(f'linkfix_patch {MODE}: OK')
