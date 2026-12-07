"""merge1207_patch.py (Mash, approved 7 Dec 2026): flagship merge, 2 title rewrites, 3 internal links, 2 direct answers.

usage: python3 merge1207_patch.py public blog a1|a2
       python3 merge1207_patch.py public main a2
Runs LAST in the PI blog and PI main builds (after linkfix_patch). Fails the build on any miss.

a1 (blog): Part A1 only. Copies 3 sections of the guide /blog/seo-for-personal-injury-lawyers (loser) into
    /blog/why-seo-for-personal-injury-lawyers-matters (survivor) before "How should a personal injury firm measure
    SEO results?", adds their sources, adds the "is local SEO worth it" link and trims the closing sentence.
a2 (blog): a1 + Part A2 (loser page unpublished, its card, sitemap and llms.txt entries removed, every link to it
    pointed at the survivor) + Part B (2 titles/metas/first sentences) + Part C (3 links into the advertising post)
    + Part D (2 direct answers).
a2 (main): Part A2 for the main project (footer "PI SEO Guide", homepage line, any other link, llms.txt, sitemaps).

301 merge 7 Dec 2026, keep until at least Dec 2027: the redirect itself lives in both vercel.json files
(/blog/seo-for-personal-injury-lawyers and the old get-found URL go straight to the survivor, no chain).
Revert (only if Mash asks): drop this patch from build.sh, remove the 301s from vercel.json.
"""
import os, re, sys

OUT, PROJ, PHASE = sys.argv[1], sys.argv[2], sys.argv[3]
assert PROJ in ('blog', 'main') and PHASE in ('a1', 'a2') and not (PROJ == 'main' and PHASE == 'a1'), __doc__
LOSER = '/blog/seo-for-personal-injury-lawyers'
WIN = '/blog/why-seo-for-personal-injury-lawyers-matters'
SITE = 'https://seopersonalinjurylawyer.com'
ADV = '/blog/personal-injury-lawyer-advertising'
errors, log = [], []


def path(slug):
    return os.path.join(OUT, slug.lstrip('/') + '.html')


def read(p):
    return open(p, encoding='utf-8').read()


def write(p, s):
    open(p, 'w', encoding='utf-8').write(s)


def rep(s, old, new, n, where):
    c = s.count(old)
    if c != n:
        errors.append('%s: expected %d of %r, found %d' % (where, n, old[:80], c))
        return s
    return s.replace(old, new)


# ---------------------------------------------------------------- Part A1 (blog)
SECTIONS = [
    'How Does Google Decide Which Firm Shows Up First?',
    'How Do Reviews Help You Get Found First?',
    'How Do AI Answers Change Getting Found Online?',
]
NEW_IDS = ['q10', 'q11', 'q12']
NEW_SOURCES = [
    ('https://support.google.com/business/answer/7091?hl=en', 'Google Business Profile Help: Tips to improve your local ranking on Google'),
    ('https://developers.google.com/search/docs/fundamentals/seo-starter-guide', 'Google Search Central: SEO starter guide'),
]
# Copy edits: the loser linked how-to-rank-in-chatgpt from a section that is not copied; keep that link
# by adding the loser's own sentence to the AI section.
AI_OLD = 'and tools like ChatGPT answer questions directly. These answers often name or link a few sources.'
AI_NEW = ('and tools like ChatGPT answer questions directly. Our guide on <a class="in" href="/blog/how-to-rank-in-chatgpt">'
          'how to rank in ChatGPT</a> covers that side in detail. These answers often name or link a few sources.')
LOCAL_OLD = 'That makes local SEO the fastest route to calls for most PI firms.</p>'
LOCAL_NEW = ('That makes local SEO the fastest route to calls for most PI firms. For a longer answer, read our article on '
             '<a class="in" href="/blog/is-local-seo-worth-it-for-personal-injury-attorneys">is local SEO worth it for personal injury attorneys</a>.</p>')
CLOSE_OLD = ('You can also read our guide to <a class="in" href="/blog/seo-for-personal-injury-lawyers">SEO for personal injury lawyers</a>'
             ' or browse our <a class="in" href="/case-studies">case studies</a>.')
CLOSE_NEW = 'You can also browse our <a class="in" href="/case-studies">case studies</a>.'
MEASURE = 'How should a personal injury firm measure SEO results?'


def a1():
    lp, wp = path(LOSER), path(WIN)
    if not os.path.isfile(lp) or not os.path.isfile(wp):
        errors.append('A1: loser or survivor page not built'); return
    lo, s = read(lp), read(wp)
    blocks = []
    for h, nid in zip(SECTIONS, NEW_IDS):
        i = lo.find('<h2>%s</h2>' % h)
        j = lo.rfind('<div class="post-sec" id="', 0, i)
        k = lo.find('</div></div>', i)
        if i < 0 or j < 0 or k < 0 or lo.count('<h2>%s</h2>' % h) != 1:
            errors.append('A1: section not found in loser: ' + h); continue
        b = lo[j:k + 12]
        b = re.sub(r'^<div class="post-sec" id="q\d+">', '<div class="post-sec" id="%s">' % nid, b)
        if b.count('<b>Short answer:</b>') != 1:
            errors.append('A1: Short answer style missing in ' + h)
        blocks.append(b)
    if len(blocks) == 3:
        blocks[2] = rep(blocks[2], AI_OLD, AI_NEW, 1, 'A1 AI section')
    if '—' in ''.join(blocks):
        errors.append('A1: em dash in copied text')
    # insert before the measure section
    anchor = '<div class="post-sec" id="q9"><h2>%s</h2>' % MEASURE
    s = rep(s, anchor, ''.join(blocks) + anchor, 1, 'A1 survivor insert point')
    # both tables of contents: new entries before the measure entry
    s = rep(s, '<a href="#q9"><span>09</span>%s</a>' % MEASURE,
            ''.join('<a href="#%s"><span>%02d</span>%s</a>' % (nid, n, h) for n, (h, nid) in enumerate(zip(SECTIONS, NEW_IDS), 9))
            + '<a href="#q9"><span>12</span>%s</a>' % MEASURE, 1, 'A1 hero TOC')
    s = rep(s, '<li><a href="#q9">%s</a></li>' % MEASURE,
            ''.join('<li><a href="#%s">%s</a></li>' % (nid, h) for h, nid in zip(SECTIONS, NEW_IDS))
            + '<li><a href="#q9">%s</a></li>' % MEASURE, 1, 'A1 contents list')
    s = rep(s, LOCAL_OLD, LOCAL_NEW, 1, 'A1 local SEO link')
    s = rep(s, CLOSE_OLD, CLOSE_NEW, 1, 'A1 closing sentence')
    m = re.search(r'(<div class="post-sources" id="sources"><h2>Sources</h2><ol>)(.*?)(</ol>)', s, re.S)
    if not m:
        errors.append('A1: Sources list not found')
    else:
        add = ''.join('<li><a class="in src" href="%s" target="_blank" rel="noopener">%s</a></li>' % (u, t)
                      for u, t in NEW_SOURCES if u not in m.group(2))
        s = s[:m.end(2)] + add + s[m.end(2):]
    write(wp, s)
    log.append('A1 survivor: +3 sections, TOC x2, +local link, closing trimmed, +%d sources' % len(NEW_SOURCES))


# ---------------------------------------------------------------- Part A2
HREF_RE = re.compile(r'href="(?:%s)?%s/?"' % (re.escape(SITE), re.escape(LOSER)))
LEFT_RE = re.compile(r'%s/?(?=["\'<)\s]|$)' % re.escape(LOSER), re.M)


def text_files():
    for root, _, fs in os.walk(OUT):
        for f in fs:
            if f.endswith(('.html', '.xml', '.txt', '.json')):
                yield os.path.join(root, f)


def a2():
    if PROJ == 'blog':
        lp = path(LOSER)
        if not os.path.isfile(lp):
            errors.append('A2: loser page not built')
        else:
            os.remove(lp); log.append('A2 removed ' + os.path.relpath(lp, OUT))
        d = os.path.join(OUT, LOSER.lstrip('/'))
        if os.path.isdir(d):
            import shutil; shutil.rmtree(d)
        # blog index card + its BlogPosting entry
        for idx in ('blog.html', 'blog/index.html'):
            p = os.path.join(OUT, idx)
            if not os.path.isfile(p):
                continue
            s = read(p); o = s
            s, n1 = re.subn(r'<a class="post-card" href="%s"[^>]*>.*?</a>(?=<a class="post-card"|</div>|\s)' % re.escape(LOSER), '', s, flags=re.S)
            s, n2 = re.subn(r',?\{"@type":"BlogPosting","headline":"[^"]*","url":"%s%s","datePublished":"[^"]*"\}' % (re.escape(SITE), re.escape(LOSER)), '', s)
            s = s.replace('"blogPost":[,', '"blogPost":[').replace('[,{', '[{')
            if n1 != 1 or n2 != 1:
                errors.append('A2 %s: card removed %d, schema entry removed %d (want 1/1)' % (idx, n1, n2))
            if s != o:
                write(p, s); log.append('A2 %s: card + schema entry removed' % idx)
    changed = []
    for p in text_files():
        s = read(p); o = s
        rel = os.path.relpath(p, OUT)
        if rel.endswith('.xml'):
            s = re.sub(r'\s*<url>\s*<loc>%s%s/?</loc>.*?</url>' % (re.escape(SITE), re.escape(LOSER)), '', s, flags=re.S)
            s = re.sub(r'\s*<item>(?:(?!</item>).)*%s%s/?<(?:(?!</item>).)*</item>' % (re.escape(SITE), re.escape(LOSER)), '', s, flags=re.S)
        if rel.endswith('.txt'):
            s = re.sub(r'^.*\(%s%s/?\).*\n' % (re.escape(SITE), re.escape(LOSER)), '', s, flags=re.M)
        s = HREF_RE.sub('href="%s"' % WIN, s)
        if s != o:
            write(p, s); changed.append(rel)
    log.append('A2 files changed (%d): %s' % (len(changed), ', '.join(sorted(changed))))
    for p in text_files():
        s = read(p)
        if LEFT_RE.search(s):
            m = LEFT_RE.search(s)
            errors.append('A2: loser URL still in %s: ...%s...' % (os.path.relpath(p, OUT), s[max(0, m.start() - 80):m.end() + 20]))
    if PROJ == 'main':
        p = os.path.join(OUT, 'index.html')
        s = read(p)
        if 'href="%s">PI SEO Guide</a>' % WIN not in s:
            errors.append('A2 main: footer PI SEO Guide not pointing at survivor')
        if not re.search(r'New to SEO\? Read our guide to <a class="in" href="%s">' % re.escape(WIN), s):
            errors.append('A2 main: homepage guide line not pointing at survivor')
    if PROJ == 'blog':
        s = read(path(WIN))
        if '<link rel="canonical" href="%s%s">' % (SITE, WIN) not in s:
            errors.append('A2: survivor canonical is not its own URL')


# ---------------------------------------------------------------- Parts B, C, D (blog)
def page_edit(slug, edits, label):
    p = path(slug)
    if not os.path.isfile(p):
        errors.append('%s: page %s not built' % (label, slug)); return
    s = read(p)
    for old, new, n in edits:
        s = rep(s, old, new, n, '%s %s' % (label, slug))
    write(p, s); log.append('%s %s: %d edits' % (label, slug, len(edits)))


def bcd():
    T1o = 'Is Doing Local SEO Worth It for Personal Injury Attorneys? | CaseAuthority'
    T1n = 'Local SEO for Personal Injury Lawyers: Is It Worth It? | CaseAuthority'
    M1o = 'Is local SEO worth it for a personal injury firm? When it pays off, when it does not, how long it takes, how it compares with ads, and how to tell if it is working for your firm.'
    M1n = 'Yes, for most injury firms. Local SEO for personal injury lawyers pays off when you can take more local cases and give it time. Here is when it works, how long it takes and how to tell.'
    page_edit('/blog/is-local-seo-worth-it-for-personal-injury-attorneys', [
        ('<title>%s</title>' % T1o, '<title>%s</title>' % T1n, 1),
        ('content="%s"' % T1o, 'content="%s"' % T1n, 2),
        ('content="%s"' % M1o, 'content="%s"' % M1n, 3),
        ('<b>Short answer:</b> For most injury firms, yes, as long as the firm can take more cases from its area and is willing to give it time.',
         '<b>Short answer:</b> Yes. Local SEO for personal injury lawyers is worth it for most injury firms, as long as the firm can take more cases from its area and is willing to give it time.', 1),
    ], 'B1')
    T2o = 'Is Super Lawyers Legit? What PI Lawyers Should Know | CaseAuthority'
    T2n = 'Is Super Lawyers Legit or Pay to Play? What PI Lawyers Should Know'
    M2o = 'Is Super Lawyers legit? How the selection process works, Super Lawyers vs Best Lawyers, and how personal injury firms can use recognition to win more cases from search.'
    M2n = 'Yes, Super Lawyers is a real rating service, and it says lawyers cannot pay to be selected. How selection works, what the paid extras are, and how PI firms should use the badge.'
    page_edit('/blog/is-super-lawyers-legit', [
        ('<title>%s</title>' % T2o, '<title>%s</title>' % T2n, 1),
        ('content="%s"' % T2o, 'content="%s"' % T2n, 2),
        ('content="%s"' % M2o, 'content="%s"' % M2n, 3),
        ('<b>Short answer:</b> Super Lawyers is a real, long running rating service, and it describes',
         '<b>Short answer:</b> Yes, Super Lawyers is legit. It is a real, long running rating service, and it describes', 1),
    ], 'B2')
    page_edit('/blog/personal-injury-lead-generation', [
        ('where you pay to be seen and the inquiries come to you directly.',
         'where you pay to be seen and the inquiries come to you directly. Our guide to <a class="in" href="%s">personal injury lawyer advertising</a> compares each paid channel.' % ADV, 1),
    ], 'C1')
    page_edit('/blog/law-firm-marketing-plan', [
        ('If you add them, give each one a clear way to be tracked.',
         'If you add them, give each one a clear way to be tracked. Our guide to <a class="in" href="%s">injury lawyer advertising</a> covers each channel and the bar rules.' % ADV, 1),
    ], 'C2')
    page_edit('/blog/personal-injury-marketing-ideas', [
        ('For ads and bought leads, see our guide on <a class="in" href="/blog/how-to-get-personal-injury-clients">how to get personal injury clients</a>.',
         'For ads and bought leads, see our guide on <a class="in" href="/blog/how-to-get-personal-injury-clients">how to get personal injury clients</a>. '
         'For TV, radio, billboards and Google Ads, see our guide to <a class="in" href="%s">personal injury law firm advertising</a>.' % ADV, 1),
    ], 'C3')
    for slug in ('/blog/personal-injury-lead-generation', '/blog/law-firm-marketing-plan', '/blog/personal-injury-marketing-ideas'):
        if os.path.isfile(path(slug)) and read(path(slug)).count('href="%s"' % ADV) != 1:
            errors.append('C: %s must have exactly 1 link to the advertising post' % slug)
    page_edit('/blog/seo-roi-case-studies-personal-injury-attorneys', [
        ('<b>Short answer:</b> It is the fee revenue from cases that came through search, compared with what the SEO cost, over a fixed period.',
         '<b>Short answer:</b> SEO for a personal injury firm with CaseAuthority costs $1,500 a month for one practice area and one city, '
         'or $2,500 a month for three practice areas in one state (prices as of December 2026). Its ROI is the fee revenue from cases '
         'that came through search, compared with what the SEO cost, over a fixed period.', 1),
    ], 'D1')
    page_edit('/blog/how-to-compare-seo-proposals-for-personal-injury-law-firms', [
        ('<b>Short answer:</b> Turn every proposal into the same scorecard, then compare scope, people, price, contract terms, ownership and reporting side by side.',
         '<b>Short answer:</b> Turn every proposal into the same scorecard, then compare scope, people, price, contract terms, ownership and reporting side by side. '
         'On pricing, look for a fee that names exactly what work it pays for, says whether it is a monthly retainer, a project, per page or tied to results, '
         'and states the contract length and how you can leave.', 1),
    ], 'D2')


if PROJ == 'blog':
    a1()
if PHASE == 'a2':
    a2()
    if PROJ == 'blog':
        bcd()
for p in text_files():
    if p.endswith('.html') and '—' in read(p) and any(k in p for k in ('why-seo-for', 'is-local-seo', 'is-super', 'lead-generation', 'marketing-plan', 'marketing-ideas', 'seo-roi', 'compare-seo')):
        errors.append('em dash in ' + p)
for line in log:
    print('merge1207:', line)
if errors:
    print('merge1207_patch FAILED:'); [print('  -', e) for e in errors]
    sys.exit(1)
print('merge1207_patch OK (%s %s)' % (PROJ, PHASE))
