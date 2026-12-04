"""Header CTA label (Mash, 2026-12-04): "Book audit" -> "Get free audit". Runs LAST (after std_patch).

Usage: python3 label_patch.py public
The button opens /sales ("Claim your free audit"), a form, so nothing is booked. Only the label text and any
aria-label/title holding it change; the link target stays. Other CTAs are untouched.
Fails the build if any "Book audit" / "Book an audit" remains in an HTML page or the header CTA lacks the new label.
"""
import glob, re, sys

root = sys.argv[1].rstrip('/')
NEW = 'Get free audit'
OLD = re.compile(r'Book (?:an )?audit', re.I)
ATTR = re.compile(r'((?:aria-label|title)=")Book (?:an )?audit(")', re.I)
CTA = re.compile(r'(<a href="[^"]*" class="pill (?:hdr|mnav)-cta"[^>]*>)Book (?:an )?audit(</a>)', re.I)
problems, changed = [], 0
for fp in glob.glob(root + '/**/*.html', recursive=True):
    h = open(fp, encoding='utf-8').read()
    o = h
    h = CTA.sub(lambda m: m.group(1) + NEW + m.group(2), h)
    h = ATTR.sub(lambda m: m.group(1) + NEW + m.group(2), h)
    if OLD.search(h):
        problems.append('%s: "%s" still present' % (fp, OLD.search(h).group(0)))
    if 'class="pill hdr-cta"' in h and ('hdr-cta">%s</a>' % NEW) not in h:
        problems.append(fp + ': header CTA without the new label')
    if h != o:
        open(fp, 'w', encoding='utf-8').write(h)
        changed += 1
if problems:
    print('label_patch FAILED:\n' + '\n'.join(problems[:20]))
    sys.exit(1)
print('label_patch: %d pages updated' % changed)
