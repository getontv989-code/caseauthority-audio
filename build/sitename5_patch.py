"""Site name patch v5 (2026-12-10). Runs LAST, after sitename4_patch (and anything after it).

Usage: python3 sitename5_patch.py public <pi|criminal|divorce|estate>

Adds Google's documented backup name: WebSite JSON-LD alternateName = "<site name> SEO"
(never the bare domain). Everything sitename4 set stays. Fails the build if the homepage
WebSite node is missing or the alternateName is not set.
"""
import glob, json, os, re, sys

SITES = {'pi': 'CaseAuthority', 'criminal': 'CaseAuthority Criminal Defense',
         'divorce': 'CaseAuthority Family Law', 'estate': 'CaseAuthority Estate Planning'}
ALT = {'pi': 'CaseAuthority SEO'}
root, brand = sys.argv[1].rstrip('/'), sys.argv[2]
SITE, NEW_ALT = SITES[brand], ALT[brand]
LD = re.compile(r'(<script[^>]*application/ld\+json[^>]*>)(.*?)(</script>)', re.S)
hits = 0


def fix(o):
    global hits
    if isinstance(o, dict):
        t = o.get('@type'); t = t if isinstance(t, list) else [t]
        if 'WebSite' in t and o.get('name') == SITE:
            o['alternateName'] = NEW_ALT
            hits += 1
        for v in o.values():
            fix(v)
    elif isinstance(o, list):
        for v in o:
            fix(v)
    return o


def sub(m):
    raw = m.group(2)
    try:
        j = json.loads(raw)
    except ValueError:
        return m.group(0)
    spaced = '": "' in raw or '", "' in raw
    out = json.dumps(fix(j), ensure_ascii=False, separators=((', ', ': ') if spaced else (',', ':')))
    return m.group(1) + out.replace('</', '<\\/') + m.group(3)


changed = 0
for fp in glob.glob(root + '/**/*.html', recursive=True):
    h = open(fp, encoding='utf-8').read()
    n = LD.sub(sub, h)
    if n != h:
        open(fp, 'w', encoding='utf-8').write(n)
        changed += 1
home = open(os.path.join(root, 'index.html'), encoding='utf-8').read()
if ('"alternateName":"%s"' % NEW_ALT) not in home.replace('": "', '":"'):
    print('sitename5_patch FAILED: homepage WebSite alternateName missing')
    sys.exit(1)
print('sitename5_patch: %d pages, %d WebSite nodes, alternateName "%s"' % (changed, hits, NEW_ALT))
