"""/contact form fixes (Mash, 2026-12-04). Runs after label_patch, last in every MAIN build.

Usage: python3 ctform_patch.py public
On the /contact page only (public/contact.html):
1. The form container gets no entrance animation (the caUp fade, 0.9s + 0.3s delay), so it is fully visible on
   first paint. Animations elsewhere stay.
2. Field underline colour #B2B8C2 (1.99:1 on white) -> #8A909C (3.21:1), same width and style, one rule for every
   field. Focus and error colours are unchanged.
3. Every optional field label gets " (optional)"; "Target market" -> "City or metro you want more cases from".
   Field names and ids, required flags and the submit target are unchanged.
Fails the build if the page or form is missing or a check does not hold. Idempotent.
"""
import re, sys

root = sys.argv[1].rstrip('/')
fp = root + '/contact.html'
h = open(fp, encoding='utf-8').read()
o = h
problems = []

STYLE = ('<style id="ctform-fix">html .ct-grid #ctForm.lead-form{animation:none}'
         '#ctForm.lead-form input:not(:focus):not([aria-invalid="true"]),'
         '#ctForm.lead-form textarea:not(:focus):not([aria-invalid="true"]){border-bottom-color:#8A909C}</style>')
if 'id="ctform-fix"' not in h:
    h = h.replace('</head>', STYLE + '</head>', 1)

i = h.find('<form class="lead-form" id="ctForm"')
j = h.find('</form>', i)
if i < 0 or j < 0:
    problems.append('contact: #ctForm not found')
else:
    form = h[i:j]
    form = form.replace('>Target market</label>', '>City or metro you want more cases from</label>')
    def lab(m):
        fid, text = m.group(1), m.group(2)
        inp = re.search(r'<(?:input|textarea|select)[^>]*\bid="%s"[^>]*>' % re.escape(fid), form)
        if not inp:
            problems.append('contact: no field for label ' + fid)
            return m.group(0)
        if ' required' in inp.group(0) or text.endswith('(optional)'):
            return m.group(0)
        return '<label for="%s">%s (optional)</label>' % (fid, text)
    form = re.sub(r'<label for="([^"]+)">([^<]+)</label>', lab, form)
    h = h[:i] + form + h[j:]
    # checks
    for m in re.finditer(r'<label for="([^"]+)">([^<]+)</label>', form):
        inp = re.search(r'<(?:input|textarea|select)[^>]*\bid="%s"[^>]*>' % re.escape(m.group(1)), form).group(0)
        if (' required' in inp) == m.group(2).endswith('(optional)'):
            problems.append('contact: label %r wrong optional marker' % m.group(2))
    if 'action="/api/contact"' not in form or 'name="market"' not in form:
        problems.append('contact: form action or field names changed')
if 'Target market' in h:
    problems.append('contact: "Target market" still present')
if '—' in h and '—' not in o:
    problems.append('contact: em dash introduced')
if problems:
    print('ctform_patch FAILED:\n' + '\n'.join(problems))
    sys.exit(1)
if h != o:
    open(fp, 'w', encoding='utf-8').write(h)
print('ctform_patch: contact.html %s' % ('updated' if h != o else 'already done'))
