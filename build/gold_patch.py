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

CSS = (
    ':root{--cta:#CEAA32;--cta-hover:#B8952A;--cta-ink:#0E0E0F}'
    '.pill.hdr-cta,.hdr.dark .pill.hdr-cta,.pill[href="#audit"],.pill.hf-btn,.hero-form .pill.hf-btn,.mnav .pill.mnav-cta'
    '{background:var(--cta);color:var(--cta-ink);border-color:var(--cta)}'
    '.pill.hdr-cta *,.pill[href="#audit"] *,.pill.hf-btn *,.mnav .pill.mnav-cta *{color:var(--cta-ink)}'
    '.pill.hdr-cta:hover,.hdr.dark .pill.hdr-cta:hover,.pill[href="#audit"]:hover,.pill.hf-btn:hover,.hero-form .pill.hf-btn:hover,.mnav .pill.mnav-cta:hover'
    '{background:var(--cta-hover);border-color:var(--cta-hover);color:var(--cta-ink)}'
    '.pill.hdr-cta:focus-visible,.pill[href="#audit"]:focus-visible,.pill.hf-btn:focus-visible'
    '{outline:2px solid var(--cta-ink);outline-offset:3px}'
    '.hdr.dark .pill.hdr-cta:focus-visible,.mnav .pill.mnav-cta:focus-visible'
    '{outline:2px solid #fff;outline-offset:3px}'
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
                continue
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
