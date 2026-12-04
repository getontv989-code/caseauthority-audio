#!/usr/bin/env python3
"""Gold primary CTA (Mash, 2026-12-04). CSS only.

Makes the free-audit buttons brand gold with dark ink:
  header "Get free audit"  a.pill.hdr-cta  (+ phone menu a.pill.mnav-cta)
  hero/lower "Claim your free audit"  a.pill[href="#audit"]
  form submit "Get my free audit"  button.pill.hf-btn
Pricing buttons (a.pill[href^="/sales?package="]) stay black.

Injects one <style id="cta-gold"> right before </body>, after every other
style block, so it wins on source order; selectors are raised where the
existing CSS uses higher specificity (.hdr.dark, .hero-form, .mnav).
Usage: python3 gold_patch.py public
Fails the build if a page with a header CTA does not get the block.
"""
import os, sys

# v2 (Mash chose "all free-audit buttons", 2026-12-04): every free-audit CTA site-wide.
# Excluded: pricing (/sales?package=...) and the /contact form (#ctForm). !important because the
# existing CSS reaches these buttons through many higher-specificity rules (.ftr .form, .post-cta, .caxbar, .xcta).
SEL = '.pill[href^="/sales"]:not([href^="/sales?package="]),.pill[href="#audit"],.pill.hf-btn,#auForm .pill,.ftr .form button.pill,.ftr form button.pill,.pill[data-cta],.xcta'
def _s(suf): return ','.join(x + suf for x in SEL.split(','))
CSS = (
    ':root{--cta:#CEAA32;--cta-hover:#B8952A;--cta-ink:#0E0E0F}'
    + _s('') + '{background:var(--cta)!important;color:var(--cta-ink)!important;border-color:var(--cta)!important}'
    + _s(' *') + '{color:var(--cta-ink)!important}'
    + _s(':hover') + '{background:var(--cta-hover)!important;border-color:var(--cta-hover)!important;color:var(--cta-ink)!important}'
    + _s(':focus-visible') + '{outline:2px solid var(--cta-ink)!important;outline-offset:3px!important}'
    + '.hdr.dark .pill.hdr-cta:focus-visible,.mnav .pill.mnav-cta:focus-visible{outline-color:#fff!important}'
)
TAG = '<style id="cta-gold">' + CSS + '</style>'

def main(root):
    n = bad = 0
    for d, _, fs in os.walk(root):
        for f in fs:
            if not f.endswith('.html'):
                continue
            p = os.path.join(d, f)
            h = open(p, encoding='utf-8').read()
            if 'id="cta-gold"' in h:
                import re as _re
                h = _re.sub(r'<style id="cta-gold">.*?</style>', '', h, flags=_re.S)
            i = h.rfind('</body>')
            if i < 0:
                if 'hdr-cta' in h:
                    print('gold_patch: no </body> in', p); bad += 1
                continue
            h = h[:i] + TAG + h[i:]
            open(p, 'w', encoding='utf-8').write(h)
            n += 1
    print('gold_patch: patched', n, 'pages')
    if bad or n == 0:
        sys.exit(1)

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'public')
