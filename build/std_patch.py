"""Company name, description and dated prices standard (Mash, 2026-12-04). Runs LAST in every build
(after schema_patch, sitename2_patch and, on sister builds, sitename3_patch).

Usage: python3 std_patch.py public <pi|criminal|divorce|estate> <main|blog>

- #org node (ProfessionalService), every page: description = the site's standard description,
  legalName = "CaseAuthority LLC", no alternateName (it duplicated legalName). WebSite alternateName untouched.
- Each Offer under #org (makesOffer / hasOfferCatalog.itemListElement) gets
  description "Monthly retainer. Prices as of December 2026."
- llms.txt: spaced "Case Authority LLC" -> "CaseAuthority LLC", standard summary, Office and Plans lines.
- main builds only, outside /blog: dated price wording next to every $1,500 / $2,500 (tier cards get a muted
  "Prices as of December 2026" line), PI why-us positioning line.
Fails the build if anything it is meant to guarantee does not hold. Idempotent.
"""
import glob, json, os, re, sys

root, brand, mode = sys.argv[1].rstrip('/'), sys.argv[2], sys.argv[3]
LEGAL = 'CaseAuthority LLC'
S1 = 'CaseAuthority (CaseAuthority LLC) is an SEO and marketing agency that specializes in law firms in the United States.'
S2 = {
    'pi': "Its personal injury team ranks PI firms in Google's Map Pack, organic search and AI answers, and reports results as calls, intake and signed cases.",
    'criminal': 'Its criminal defense team gets defense firms to the top of Google and Google Maps when people search for a criminal lawyer, and reports results as calls and signed clients.',
    'divorce': 'Its family law team gets family law firms to the top of Google and Google Maps when people search for a divorce or custody lawyer, and reports results as calls and signed clients.',
    'estate': 'Its estate planning team gets estate planning, probate and elder law firms to the top of Google and Google Maps when families search for a will, trust or probate lawyer, and reports results as calls and signed clients.',
}
DESC = S1 + ' ' + S2[brand]
OFFER_DESC = 'Monthly retainer. Prices as of December 2026.'
DATED = ' (prices as of December 2026)'
PLANS = '- Plans (prices as of December 2026): Standard $1,500/month (one practice area and one city); Growth $2,500/month (three practice areas, one state); Partner: Speak to us (multi-office firms)'
OFFICE = '- Office: CaseAuthority LLC. 30 N Gould St, STE R, Sheridan, WY 82801, USA'
LD = re.compile(r'(<script[^>]*application/ld\+json[^>]*>)(.*?)(</script>)', re.S)
ORG_TYPES = ('Organization', 'ProfessionalService', 'LocalBusiness')

# (old, new): plain sentence-level edits on main pages (visible text, meta and FAQ JSON-LD alike)
TEXT = [
    ('a month for three practice areas across one state.', 'a month for three practice areas across one state%s.' % DATED),
    ('start at $1,500 a month for one practice area and one city.', 'start at $1,500 a month for one practice area and one city%s.' % DATED),
    ('start at $1,500 a month. ', 'start at $1,500 a month%s. ' % DATED),
    # PI
    ('plans from $1,500 a month.', 'plans from $1,500 a month%s.' % DATED),
    ('Growth is $2,500 a month for three primary practices in one state.', 'Growth is $2,500 a month for three primary practices in one state%s.' % DATED),
    ('CaseAuthority specializes in personal injury firms', 'CaseAuthority specializes in law firms, with a dedicated personal injury team'),
    ('the number of case types and cities you want to cover.', 'the number of case types and cities you want to cover%s.' % DATED),
    ('Our Standard plan is $1,500/month and Growth is $2,500/month.', 'Our Standard plan is $1,500/month and Growth is $2,500/month%s.' % DATED),
    ('and the Partner plan is quoted per market.', 'and the Partner plan is quoted per market%s.' % DATED),
    ('Standard plan from $1,500/month.', 'Standard plan from $1,500/month%s.' % DATED),
    ("whether that's enough in your market.", "whether that's enough in your market%s." % DATED),
    ('whether that&#x27;s enough in your market.', 'whether that&#x27;s enough in your market%s.' % DATED),
    ('whether that&#39;s enough in your market.', 'whether that&#39;s enough in your market%s.' % DATED),
    ('<p class="t-small muted">per month, Standard plan</p>', '<p class="t-small muted">per month, Standard plan%s</p>' % DATED),
    ('Standard plan at $1,500/month</td>', 'Standard plan at $1,500/month%s</td>' % DATED),
]
TIER = re.compile(r'(<div class="amt">\$(?:1,500|2,500)<small>/month</small></div>)(?!<p class="t-small muted">Prices as of)')
TIER_LINE = '<p class="t-small muted">Prices as of December 2026</p>'

problems = []


def is_org(o):
    return isinstance(o, dict) and str(o.get('@id', '')).endswith('#org') and o.get('@type') in ORG_TYPES and 'name' in o


def fix(o):
    if isinstance(o, dict):
        if is_org(o):
            o['description'] = DESC
            o['legalName'] = LEGAL
            o.pop('alternateName', None)
            offers = []
            if isinstance(o.get('makesOffer'), list):
                offers += o['makesOffer']
            cat = o.get('hasOfferCatalog')
            if isinstance(cat, dict) and isinstance(cat.get('itemListElement'), list):
                offers += cat['itemListElement']
            for of in offers:
                if isinstance(of, dict) and of.get('@type') == 'Offer':
                    of['description'] = OFFER_DESC
        for v in o.values():
            fix(v)
    elif isinstance(o, list):
        for v in o:
            fix(v)
    return o


def fix_ld(m):
    raw = m.group(2)
    try:
        j = json.loads(raw)
    except ValueError:
        return m.group(0)
    spaced = '": "' in raw or '", "' in raw
    out = json.dumps(fix(j), ensure_ascii=False, separators=((', ', ': ') if spaced else (',', ':')))
    return m.group(1) + out.replace('</', '<\\/') + m.group(3)


def check_ld(fp, h):
    orgs = []
    for m in LD.finditer(h):
        try:
            j = json.loads(m.group(2))
        except ValueError:
            problems.append(fp + ': unparsable JSON-LD')
            continue
        def walk(x):
            if isinstance(x, dict):
                if is_org(x):
                    orgs.append(x)
                for v in x.values():
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
        walk(j)
    for o in orgs:
        if o.get('description') != DESC or o.get('legalName') != LEGAL or 'alternateName' in o:
            problems.append(fp + ': #org node not standard')
        for of in (o.get('makesOffer') or []) + ((o.get('hasOfferCatalog') or {}).get('itemListElement') or []):
            if of.get('@type') == 'Offer' and of.get('description') != OFFER_DESC:
                problems.append(fp + ': Offer without dated description')
    return orgs


def price_ok(fp, h):
    # every $1,500 / $2,500 on a main page must carry the December 2026 date close after it
    for m in re.finditer(r'\$(?:1,500|2,500)', h):
        if 'December 2026' not in h[m.end():m.end() + 260]:
            problems.append('%s: undated price ...%s...' % (fp, h[max(0, m.start() - 60):m.end() + 60].replace('\n', ' ')))


changed = 0
home_orgs = None
for fp in sorted(glob.glob(root + '/**/*.html', recursive=True)):
    rel = os.path.relpath(fp, root)
    h = open(fp, encoding='utf-8').read()
    o = h
    h = LD.sub(fix_ld, h)
    in_blog = rel.startswith('blog/') or mode == 'blog'
    if not in_blog:
        for old, new in TEXT:
            h = h.replace(old, new)
        h = TIER.sub(lambda m: m.group(1) + TIER_LINE, h)
        price_ok(rel, h)
    if 'Case Authority' in h:
        problems.append(rel + ': spaced "Case Authority" still present')
    orgs = check_ld(rel, h)
    if rel == 'index.html' and mode == 'main':
        home_orgs = orgs
        n = h.count('Prices as of December 2026')
        if n != 4:
            problems.append('home: "Prices as of December 2026" x%d, expected 4 (2 cards + 2 offers)' % n)
    if '—' in h and '—' not in o:
        problems.append(rel + ': em dash introduced')
    if h != o:
        open(fp, 'w', encoding='utf-8').write(h)
        changed += 1

if mode == 'main' and not home_orgs:
    problems.append('home: no #org node')

# llms.txt (main site root, and the PI blog's own copy)
for fp in glob.glob(root + '/**/llms.txt', recursive=True):
    rel = os.path.relpath(fp, root)
    t = open(fp, encoding='utf-8').read()
    o = t
    t = t.replace('Case Authority LLC', LEGAL)
    lines = t.split('\n')
    for i, ln in enumerate(lines):
        if ln.startswith('> CaseAuthority'):
            lines[i] = '> ' + DESC
        elif ln.startswith('- Office: CaseAuthority LLC'):
            lines[i] = OFFICE
        elif ln.startswith('- Plans'):
            lines[i] = PLANS
    t = '\n'.join(lines)
    if not rel.startswith('blog/') and mode == 'main':
        for old, new in TEXT:
            t = t.replace(old, new)
        price_ok(rel, t.replace(PLANS, ''))
        if ('> ' + DESC) not in t or OFFICE not in t or PLANS not in t:
            problems.append(rel + ': summary / Office / Plans line not standard')
    if 'Case Authority' in t:
        problems.append(rel + ': spaced "Case Authority" still present')
    if t != o:
        open(fp, 'w', encoding='utf-8').write(t)
        changed += 1

if problems:
    print('std_patch FAILED:\n' + '\n'.join(problems[:30]))
    sys.exit(1)
print('std_patch: %d files updated (%s %s)' % (changed, brand, mode))
