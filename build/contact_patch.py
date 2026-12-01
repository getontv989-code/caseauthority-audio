"""Contact page mobile fixes (Mash, 2026-12-01). Usage: python3 contact_patch.py public
- Phones: form moves up right under a compact heading; contact facts follow the form.
- Tap targets on the contact page are at least 44px tall on phones.
- Footer on phones: link groups fold into tap-to-open sections (open on desktop).
- Copy: no em dash; "Browse our services".
Fails the build if the contact page or an expected anchor is missing.
"""
import os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else 'public'
cands = [os.path.join(root, 'contact.html'), os.path.join(root, 'contact', 'index.html')]
path = next((p for p in cands if os.path.exists(p)), None)
if not path:
    sys.exit('contact_patch: contact page not found')
s = open(path, encoding='utf-8').read()

def need(cond, msg):
    if not cond:
        sys.exit('contact_patch: ' + msg)

# Copy fixes (PI page has both; sister pages have neither)
s = s.replace('read by a senior partner — not a BDR queue.', 'read by a senior partner, not a BDR queue.')
s = s.replace('>Our services <svg', '>our services <svg')
need('—' not in s and '&mdash;' not in s and '&#8212;' not in s, 'em dash still on contact page')
need('>Our services' not in s, '"Our services" typo still present')

# Footer: each link group becomes a <details> (folded on phones, opened on wider screens by script)
fi = s.find('<footer'); fj = s.find('</footer>')
need(fi > 0 and fj > fi, 'footer not found')
foot = s[fi:fj]
n0 = foot.count('<h3 aria-level="2">')
need(n0 >= 3, 'footer headings not found')
def fold(m):
    cls, title, body = m.group(1) or '', m.group(2), m.group(3)
    return '<details class="ftr-grp%s"><summary><h3 aria-level="2">%s</h3></summary>%s</details>' % (
        (' ' + cls) if cls else '', title, body)
foot2, n = re.subn(r'<div(?: class="([^"]*)")?><h3 aria-level="2">([^<]+)</h3>((?:<div[^>]*>.*?</div>|(?!</div>).)*?)</div>(?=\s*(?:<div(?: class="[^"]*")?><h3|</div>))',
                   fold, foot, flags=re.S)
need(n == n0, 'footer groups folded %d of %d' % (n, n0))
s = s[:fi] + foot2 + s[fj:]

css = '''<style id="contact-mobile-css">
.ftr details.ftr-grp>summary{list-style:none;cursor:pointer}
.ftr details.ftr-grp>summary::-webkit-details-marker{display:none}
@media (min-width:768px){.ftr details.ftr-grp>summary{cursor:default;pointer-events:none}}
@media (max-width:1023px){
.phero.contact{padding-top:4px}
.phero.contact .crumbs{margin-bottom:6px}
.phero.contact .ct-grid{display:flex;flex-direction:column;gap:0}
.phero.contact .ct-grid>div:first-child{display:contents}
.phero.contact .ct-grid .eyebrow{display:none}
.phero.contact .ct-grid .t-h1{order:1;margin-top:0;font-size:30px;line-height:1.15}
.phero.contact .ct-grid .t-lead{order:2;margin-top:10px!important;font-size:17px!important;line-height:1.45}
.phero.contact .ct-grid .lead-form{order:3;margin-top:18px;padding:22px 20px 24px}
.phero.contact .ct-grid .ct-facts{order:4;margin:32px 0 20px}
.phero.contact .ct-grid>div>p.t-small{order:5}
.phero.contact .lead-form .lf-k{display:none}
.phero.contact .lead-form label{margin-top:8px}
}
@media (max-width:767px){
.ftr details.ftr-grp>summary h3{margin:0}
.hdr .hdr-tel,.hdr .hdr-cta,.hdr .burger,.hdr .logo{min-height:44px;min-width:44px;display:inline-flex;align-items:center;justify-content:center}
.crumbs a{display:inline-flex;align-items:center;min-height:44px;padding-block:0}
.ct-facts a.in,.phero.contact .tlink{display:inline-flex;align-items:center;min-height:44px}
.ftr .ftr-logo{display:inline-flex;align-items:center;min-height:44px}
.ftr .ftr-links{display:block!important;gap:0!important}
.ftr details.ftr-grp{border-top:1px solid var(--color-gray-200,#e6e6e6)}
.ftr details.ftr-grp:last-of-type{border-bottom:1px solid var(--color-gray-200,#e6e6e6)}
.ftr details.ftr-grp>summary{display:flex;align-items:center;justify-content:space-between;min-height:52px}
.ftr details.ftr-grp>summary::after{content:"+";font-size:22px;line-height:1}
.ftr details.ftr-grp[open]>summary::after{content:"\\2212"}
.ftr details.ftr-grp .fl-cols{display:block!important;columns:auto!important}
.ftr details.ftr-grp a{display:flex!important;align-items:center;min-height:44px;padding:0!important;margin:0!important}
.ftr details.ftr-grp[open]{padding-bottom:10px}
.ftr .ftr-bot{margin-top:20px}
.ftr .ftr-bot a{display:inline-flex;align-items:center;min-height:44px}
.ftr .ftr-soc a.ftr-li{min-width:44px;min-height:44px;display:inline-flex;align-items:center;justify-content:center}
}
</style>'''
js = ('<script id="contact-ftr-js">(function(){var q=matchMedia("(min-width:768px)");function f(){'
      'document.querySelectorAll(".ftr details.ftr-grp").forEach(function(d){d.open=q.matches})}'
      'f();q.addEventListener&&q.addEventListener("change",f)})();</script>')
need('</head>' in s and '</body>' in s, 'head/body missing')
s = s.replace('</head>', css + '\n</head>', 1)
s = s.replace('</body>', js + '\n</body>', 1)
open(path, 'w', encoding='utf-8').write(s)
print('contact_patch: ok', path, 'footer groups', n)
