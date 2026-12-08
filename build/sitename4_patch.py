"""Site name patch v4 (2026-12-08). Runs LAST in every build, after every other patch.

Usage: python3 sitename4_patch.py public <pi|criminal|divorce|estate> <main|blog>

Copies the cinesync.io technique (one brand string, used the same way everywhere):
- WebSite JSON-LD: name = the site's own name and NO alternateName. Until now we offered
  the bare domain (and "CaseAuthority LLC" on PI) as alternateName, which told Google the
  domain is an accepted name for the site.
- Sister sites: Organization / ProfessionalService name = the site's own name
  (legalName stays "CaseAuthority LLC"), so the org and the site carry the same name, as
  cinesync.io does ("CINEsync" in title and Organization).
- Every <title> ends "| <site name>"; og:title and twitter:title = the <title> text.
- og:site_name = the site's own name on every page.
- Sister logo links: aria-label "<site name> home".
Fails the build if any check does not hold.
"""
import glob, html as H, json, os, re, sys

SITES = {
    'pi': ('seopersonalinjurylawyer.com', 'CaseAuthority'),
    'criminal': ('seocriminaldefenselawyer.com', 'CaseAuthority Criminal Defense'),
    'divorce': ('seodivorcelawyer.com', 'CaseAuthority Family Law'),
    'estate': ('seoestatelawyer.com', 'CaseAuthority Estate Planning'),
}
root, brand, mode = sys.argv[1].rstrip('/'), sys.argv[2], sys.argv[3]
DOMAIN, SITE = SITES[brand]
SISTER = brand != 'pi'
ORG_TYPES = ('Organization', 'ProfessionalService', 'LocalBusiness')
ORG_OLD = ('CaseAuthority', 'CaseAuthority LLC', 'Case Authority', 'Case Authority LLC')
LD = re.compile(r'(<script[^>]*application/ld\+json[^>]*>)(.*?)(</script>)', re.S)
TITLE = re.compile(r'<title>([^<]*)</title>')
SUFFIX = re.compile(r'\s*[|\-–—]\s*Case ?Authority[^|<]*$')
DOMAINISH = re.compile(r'^[a-z0-9.-]+\.(com|net|org|io)$', re.I)


def is_type(o, types):
    t = o.get('@type')
    t = t if isinstance(t, list) else [t]
    return any(x in types for x in t)


def fix_node(o):
    if isinstance(o, dict):
        if is_type(o, ('WebSite',)):
            o['name'] = SITE
            o.pop('alternateName', None)
        elif SISTER and is_type(o, ORG_TYPES) and (o.get('name') in ORG_OLD or str(o.get('@id', '')).endswith('#org')):
            o['name'] = SITE
            if 'legalName' in o or str(o.get('@id', '')).endswith('#org'):
                o['legalName'] = 'CaseAuthority LLC'
        alt = o.get('alternateName')
        if isinstance(alt, str) and DOMAINISH.match(alt):
            o.pop('alternateName')
        elif isinstance(alt, list):
            alt = [a for a in alt if not (isinstance(a, str) and DOMAINISH.match(a))]
            if alt:
                o['alternateName'] = alt
            else:
                o.pop('alternateName')
        for v in list(o.values()):
            fix_node(v)
    elif isinstance(o, list):
        for v in o:
            fix_node(v)
    return o


def fix_ld(m):
    raw = m.group(2)
    try:
        j = json.loads(raw)
    except ValueError:
        return m.group(0)
    spaced = '": "' in raw or '", "' in raw
    out = json.dumps(fix_node(j), ensure_ascii=False, separators=((', ', ': ') if spaced else (',', ':')))
    return m.group(1) + out.replace('</', '<\\/') + m.group(3)


def set_meta(h, attr, key, value):
    pat = re.compile(r'<meta (?:property|name)="%s" content="[^"]*"\s*/?>' % re.escape(key))
    tag = '<meta %s="%s" content="%s">' % (attr, key, value)
    if pat.search(h):
        return pat.sub(lambda m: tag, h, count=1)
    return h.replace('</head>', tag + '\n</head>', 1)


def walk(h):
    h = LD.sub(fix_ld, h)
    m = TITLE.search(h)
    if m:
        text = H.unescape(m.group(1)).strip()
        base = SUFFIX.sub('', text).strip()
        new = '%s | %s' % (base, SITE) if base and base != SITE else SITE
        esc = H.escape(new, quote=False)
        h = h[:m.start()] + '<title>' + esc + '</title>' + h[m.end():]
        content = H.escape(new, quote=True).replace('&#x27;', "'")
        h = set_meta(h, 'property', 'og:title', content)
        h = set_meta(h, 'name', 'twitter:title', content)
    h = set_meta(h, 'property', 'og:site_name', H.escape(SITE))
    if SISTER:
        h = h.replace('aria-label="CaseAuthority home"', 'aria-label="%s home"' % SITE)
    return h


changed, bad, pages = 0, [], 0
for fp in sorted(glob.glob(root + '/**/*.html', recursive=True)):
    h = open(fp, encoding='utf-8').read()
    if '<head' not in h or '</head>' not in h:
        continue
    pages += 1
    o = h
    h = walk(h)
    rel = os.path.relpath(fp, root)
    # checks
    m = TITLE.search(h)
    if not m or not H.unescape(m.group(1)).endswith(SITE):
        bad.append('%s: title does not end with %s' % (rel, SITE))
    for key in ('og:title', 'twitter:title'):
        mm = re.search(r'<meta (?:property|name)="%s" content="([^"]*)"' % key, h)
        if m and (not mm or H.unescape(mm.group(1)) != H.unescape(m.group(1))):
            bad.append('%s: %s != title' % (rel, key))
    sn = re.findall(r'<meta property="og:site_name" content="([^"]*)"', h)
    if sn != [H.escape(SITE)]:
        bad.append('%s: og:site_name %r' % (rel, sn))
    for raw in (x[1] for x in LD.findall(h)):
        try:
            j = json.loads(raw)
        except ValueError:
            continue
        stack = [j]
        while stack:
            o2 = stack.pop()
            if isinstance(o2, dict):
                if is_type(o2, ('WebSite',)) and (o2.get('name') != SITE or 'alternateName' in o2):
                    bad.append('%s: WebSite node %r' % (rel, o2.get('name')))
                if SISTER and is_type(o2, ORG_TYPES) and o2.get('name') in ORG_OLD:
                    bad.append('%s: org still named %r' % (rel, o2.get('name')))
                a = o2.get('alternateName')
                for x in (a if isinstance(a, list) else [a]):
                    if isinstance(x, str) and DOMAINISH.match(x):
                        bad.append('%s: domain alternateName %r' % (rel, x))
                stack.extend(o2.values())
            elif isinstance(o2, list):
                stack.extend(o2)
    if h != o:
        open(fp, 'w', encoding='utf-8').write(h)
        changed += 1

home = os.path.join(root, 'index.html')
if mode == 'main':
    hh = open(home, encoding='utf-8').read()
    sites = [x for x in re.findall(r'"@type":\s*"WebSite"', hh)]
    if len(sites) != 1:
        bad.append('index.html: expected 1 WebSite node, found %d' % len(sites))
if bad:
    print('sitename4_patch FAILED:\n' + '\n'.join(bad[:30]))
    sys.exit(1)
print('sitename4_patch: %d/%d pages updated, site name "%s"' % (changed, pages, SITE))
