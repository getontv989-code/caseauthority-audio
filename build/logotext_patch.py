#!/usr/bin/env python3
"""logotext_patch.py (Mash 17 Dec 2026): the header logo shows the brand name as real HTML text.

The CaseAuthority wordmark used to be drawn as SVG paths, so the page had no visible text
name next to the mark. This swaps the wordmark paths in the HEADER logo for an HTML span
"Case<span>Authority</span>" set in a 1 KB webfont built from those same outlines
(inlined as a data: URI), placed exactly where the paths were, so the logo looks identical.
On sister sites the niche ("Criminal Defense", ...) follows as a small text label, so the
visible text equals the site name. Footer and mobile-menu logos are left alone.

Usage: python3 logotext_patch.py public <pi|criminal|divorce|estate>
Runs LAST. Fails the build if a page with a header logo is left without the text.
"""
import os, re, sys

WOFF2_B64 = "d09GMgABAAAAAAQ0AAsAAAAABxgAAAPnAAEAAAAAAAAAAAAAAAAAAAAAAAAAAAAAG1YGYACBAAqHJIVdATYCJAM4Cx4ABCAFbAc+G24FQI7DuOGb4p0lTpTggf9O+3NnpppJQexzAaSMCnilNI/pCvp7tBIg/N+gUzUXij9RAGNB3DQ71rBQl+g2i3Yv8ILWp1WwIFzbbI+BuId0pIrpCtqzrkQAKjHchFRSVmPAbax74QRuKAB7Q8to/8wEznBkUZAIzkSHQnmpsQd0/f9JshQmNuGAAvgC5FPURrBMHvjvK+gBwg9UI5BgQq76ICMsojD2TQ9kFCIopJhu+hlmkkUs+3/iGKJnPng/+v0f+RD+34v/t63JUMcQcEGHhoIzTkBz0wgJe8I6CWImDopUQSCdJW0J/1ZEUIRLio+Ls+Lr7+vhoSmK2m03vSas5te1eaPhNdVe8ABrCx/U5s3GVwal3b7bYw322ldUu7DW3W82C2vSGdVuuMWUn9Lf2/UKixSOF4NXMjHH9o49bnw1917W1jyj2k1p5le1+fiTwhp3wvRa3n3CWvc8242pvenGV9SmtTbXecmge3XB+XjKbL3uAq2Vcs4gVrguU006Q6fFtWVUU1SRnJE1aS2nquMHVTsTuFszVxmad5+QVaEJDU1TnTTpHqqvIqlyvVhFTGfIt9ZQxm1t5vj1F0U3Z9YKB43XzbxiiJGcktIhNIy/vVlr1ZaqrerNumv5Pfm9n3xS0FXQeWV0bagyOuo1NjbZeflyXd3Y2ISnNLE8kA8PeAbd/cxWqWdoRWdy99X7W51/73Peo0u+oag4UT/j0qC0zoWNT7j9r/3d6NjUWJlT5GU6xP1vr/cuyN+wOjLi3Plej16P7ds6O565e1HlhLdRGdvoVZB/8UJMzPr93e7d7g+91Nb+zbc9+kmvMh4f9RbddwYN355ZkVlxOF/5x9upbSFVH/5kNHr+Yrl6paT4lU8wgO5qmovu4bTbUy5mp1w892j/Qae+g0ybrRZrrPnGqpWJhYlFJzNtWWO+PkWFZj9mPz/hXHnyZEqP7DBU75Y0UNs+56ef0l+wXjiBzdZoC7QkVy9NLk4u2ldky+vOqCjK3BJPrl+uftOmHH2uft++7Nrs2q3btOD9tIPpFxvq7784PvHMuzX6d5+ZGAfLXEV/Yb+XbdC7InzPUbDYLHP32m12LGvXfB6x+vM5t+IWa7kYBAABCLB89ryh0z3nV2dZuQTweeXoPbLWf/9Jh+RGQEYCQMBLew/pN+AjHUIAJzfJAiIFpPGJDiSjAb+xTSBeBWlo3Y0gTgKfgZQKCMCNlF6qcGErpCEAaE3NneSEhoxQXBD44eXZJdxIKC78O7q0YarfazuZYgqJwMwkM/QxTjczjNJIP4MsYizShgQ0t6eybBwlmKggBgtmqmnESA1tAAA="
NICHE = {'pi': '', 'criminal': 'Criminal Defense', 'divorce': 'Family Law', 'estate': 'Estate Planning'}

CSS = ("<style id=\"logotext\">@font-face{font-family:'CA Wordmark';src:url(data:font/woff2;base64," + WOFF2_B64 + ") format('woff2');font-display:block}"
       ".logo-lock{position:relative;display:block;flex:none}"
       ".logo-word{position:absolute;left:13.910%;top:.0242em;font:400 calc(26px*120/126)/1 'CA Wordmark';letter-spacing:0;white-space:nowrap;color:currentColor;text-transform:none;pointer-events:none}"
       ".logo-word .logo-au{color:#CEAA32}"
       "@media (min-width:1250px){.logo-word{font-size:calc(32px*120/126)}}"
       "@media (max-width:767px){.hdr .logo-word{font-size:calc(22px*120/126)}}"
       ".logo-niche{margin-left:12px;padding-left:12px;border-left:1px solid currentColor;font-size:13px;font-weight:500;letter-spacing:.02em;line-height:1.2;white-space:nowrap;opacity:.72}"
       "@media (max-width:767px){.logo-niche{display:none}}"
       "</style>")

# header logo: <a href="/" class="logo" ...><svg ... class="logo-svg" ...>MARK_G WORD_G</svg></a>
# the SVG is either inline (paths) or <use href="#ca-logo">
LOGO_RE = re.compile(r'(<a href="/" class="logo"[^>]*>)(<svg[^>]*class="logo-svg"[^>]*>)(.*?)(</svg>)(</a>)', re.S)


def mark_only_inline(inner):
    # keep the first <g> (the gold mark), drop the wordmark group
    m = re.match(r'(<g transform="translate\(-36\.36 -22\.73\) scale\(0\.5682\)">.*?</g>)', inner, re.S)
    return m.group(1) if m else None


def patch_html(h, brand, defs):
    m = LOGO_RE.search(h)
    if not m:
        return h, False
    a_open, svg_open, inner, svg_close, a_close = m.groups()
    if 'logo-word' in h[m.start():m.end() + 400]:
        return h, True
    mark = mark_only_inline(inner)
    if mark is None:
        if '#ca-logo' in inner and defs:
            mark = defs
        else:
            raise SystemExit('logotext_patch: unknown header logo markup')
    niche = NICHE[brand]
    word = '<span class="logo-word">Case<span class="logo-au">Authority</span></span>'
    lab = '<span class="logo-niche">%s</span>' % niche if niche else ''
    new = a_open + '<span class="logo-lock">' + svg_open + mark + svg_close + word + '</span>' + lab + a_close
    h = h[:m.start()] + new + h[m.end():]
    if 'id="logotext"' not in h:
        h = h.replace('</head>', CSS + '</head>', 1)
    return h, True


def main():
    root, brand = sys.argv[1], sys.argv[2]
    defs = None
    pages = done = 0
    for dp, _, fs in os.walk(root):
        for f in fs:
            if not f.endswith('.html'):
                continue
            p = os.path.join(dp, f)
            h = open(p, encoding='utf-8').read()
            if 'class="logo"' not in h:
                continue
            if defs is None:
                d = re.search(r'<symbol id="ca-logo"[^>]*>(<g transform="translate\(-36\.36 -22\.73\) scale\(0\.5682\)">.*?</g>)', h, re.S)
                defs = d.group(1) if d else None
            pages += 1
            h2, ok = patch_html(h, brand, defs)
            if ok:
                done += 1
                if h2 != h:
                    open(p, 'w', encoding='utf-8').write(h2)
            elif LOGO_RE.search(h) is None and '<a href="/" class="logo"' in h:
                raise SystemExit('logotext_patch: header logo not matched in ' + p)
    if done == 0:
        raise SystemExit('logotext_patch: no header logo patched')
    print('logotext_patch: %d pages, %d header logos with text (%s)' % (pages, done, brand))


if __name__ == '__main__':
    main()
