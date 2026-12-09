#!/usr/bin/env python3
"""2026-12-09 (Mash): cut the "What Is GEO" section of blog/is-seo-still-relevant to 2 lines that link to the new blog/geo-for-law-firms post."""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
f = os.path.join(here, 'divorce', 'is-seo-still-relevant.json')
d = json.load(open(f, encoding='utf-8'))
s = [x for x in d['sections'] if x['h2'].startswith('What Is GEO')][0]
s['answer'] = 'GEO, or generative engine optimization, means helping your firm get cited in AI answers such as Google AI Overviews and ChatGPT.'
s['paras'] = ["It builds on the same foundations as SEO. Our full guide to [[a:blog/geo-for-law-firms|GEO for law firms]] explains how it works and where to start."]
json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
