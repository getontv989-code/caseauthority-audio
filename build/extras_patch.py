#!/usr/bin/env python3
"""In-article extras for blog posts (added 2026-12-02 for Mash's rewrite brief).

usage: extras_patch.py <public dir>

1. "From our audits" box: a paragraph that starts with "From our audits. " becomes
   <aside class="ca-audit">, titled by its bold lead. Allowed only on AUDIT_SLUGS;
   the build fails if the box text shows up on any other post.
2. Tables: a paragraph holding only {{table:<name>}} is replaced by TABLES[<name>].
   The build fails if a marker is left or a table is unknown.
Runs after sources_patch and before cta_patch. Idempotent.
"""
import sys, os, re, html

PUB = sys.argv[1]
AUDIT_SLUGS = {'workers-comp-lawyer-marketing', 'criminal-defense-leads'}
MARK = 'data-ca-extras'

TABLES = {
    'pi-chatgpt-ads-vs': {
        'caption': 'ChatGPT ads, Google search ads and SEO compared',
        'head': ['', 'ChatGPT ads', 'Google search ads', 'SEO'],
        'rows': [
            ['Where it shows', "Below ChatGPT's answer, labeled sponsored", 'In Google results, labeled sponsored', 'Organic results, maps and AI answers'],
            ['How it is matched', 'The conversation, plus context hints you write', 'Keywords you choose', 'How relevant and trusted your pages are'],
            ['Who sees it', 'Logged-in adults on ChatGPT Free and Go', 'People searching on Google', 'Everyone, including paid ChatGPT users'],
            ['How you pay', 'Per impression or per click', 'Mostly per click', 'For the work, not per click'],
            ['When it stops', 'When spending stops', 'When spending stops', 'Can keep working after the work is done'],
        ],
        'note': "Based on OpenAI's published ad policies and help pages as read on 14 December 2026. ChatGPT Ads is in beta and may change.",
    },
    'criminal-social-platforms': {
        'caption': 'Share of U.S. adults who say they ever use each platform (Pew Research Center, 2026)',
        'head': ['Platform', 'All adults', 'Ages 30 to 49', 'Ages 50 to 64', 'College graduates'],
        'rows': [
            ['YouTube', '84%', '91%', '85%', '90%'],
            ['Facebook', '70%', '78%', '71%', '70%'],
            ['Instagram', '51%', '64%', '41%', '59%'],
            ['TikTok', '37%', '45%', '31%', '28%'],
            ['LinkedIn', '31%', '37%', '32%', '51%'],
        ],
        'note': 'Pew Research Center survey of 5,511 U.S. adults, conducted 30 January to 18 June 2026.',
    },
    'divorce-plan-channels': {
        'caption': 'The channels in a typical divorce firm marketing plan',
        'head': ['Channel', 'Role in the plan', 'Typical timeline', 'What to measure'],
        'rows': [
            ['SEO and case type pages', 'Steady visibility for the searches you want', 'Months to build', 'Calls and forms from organic search'],
            ['Google Business Profile', 'Local and map visibility, reviews', 'Weeks to set up, then ongoing', 'Calls, direction requests, reviews'],
            ['Referral partners', 'Introductions from therapists, advisors and lawyers', 'Months of relationship building', 'Referred consultations'],
            ['Paid search ads', 'Fast visibility where you do not rank yet', 'Days to weeks', 'Cost per consultation'],
            ['Email and past clients', 'Staying in mind for referrals and modifications', 'Ongoing', 'Repeat and referred clients'],
        ],
        'note': 'Illustrative plan structure. Timelines and results vary by market and firm.',
    },
    'pi-vet-questions': {
        'caption': 'Questions to ask a law firm marketing agency before you sign',
        'head': ['Question', 'A reassuring answer', 'A reason to pause'],
        'rows': [
            ['Which injury firms do you work with now, and where?', 'Named case types and markets, with references you can call', 'Vague talk about law firms in general'],
            ['What will you do in the first 90 days?', 'A specific plan built from your site and market', 'A standard package that could fit any firm'],
            ['How will you measure success?', 'Calls, consultations and signed cases, against a baseline', 'Rankings, traffic and impressions only'],
            ['Who will own the domain, website and Google accounts?', 'Your firm owns them and adds the agency as a user', 'The agency holds them in its own name'],
            ['How do you earn links and reviews?', 'Genuine mentions and asking real clients', 'Bulk links, paid reviews or written reviews'],
            ['Can you guarantee page one?', 'No, and here is what we can commit to', 'Yes, by a set date'],
        ],
        'note': 'General guidance for illustration. Every agency and contract is different.',
    },
    'criminal-seo-pricing': {
        'caption': 'How SEO providers price their work (Ahrefs survey of 439 providers, updated August 2024)',
        'head': ['Pricing model', 'Share of providers using it', 'What the survey found'],
        'rows': [
            ['Monthly retainer', '78.2%', 'Most popular: $501 to $1,000 a month. Agencies averaged $3,209 a month'],
            ['Hourly', '34.8%', 'Most popular: $75 to $100 an hour'],
            ['Per project', '48.9%', 'Most popular: $2,501 to $5,000 per project'],
            ['Local SEO (any model)', 'Not stated', 'Averaged $1,557 a month'],
        ],
        'note': 'Ahrefs survey of SEO providers across all industries, not law firms alone. Averages were calculated from price bands, so treat them as estimates. Many providers use more than one model.',
    },
    'criminal-click-costs': {
        'caption': 'Average cost per click for common criminal defense searches, US (Semrush, read 9 December 2026)',
        'head': ['Search term', 'Est. monthly US searches', 'Avg. cost per click (USD)'],
        'rows': [
            ['dui lawyer', '450,000', '$38.83'],
            ['dui attorney', '22,200', '$38.39'],
            ['criminal defense attorney', '90,500', '$20.12'],
            ['criminal defense attorney near me', '22,200', '$17.00'],
            ['expungement lawyer', '5,400', '$7.66'],
        ],
        'note': 'Semrush Keyword Overview, US database, read 9 December 2026. Estimates that change month to month and vary by city.',
    },
    'divorce-website-costs': {
        'caption': 'Published cost estimates for attorney websites (Clio, September 2024)',
        'head': ['Route', 'Estimated cost', 'What you are paying for'],
        'rows': [
            ['Do-it-yourself website builder', '$15 to $100+ a month', 'The platform and hosting. You supply the time, writing and setup'],
            ['Freelance web designer', '$1,000 to $5,000+', 'One person to design and build the site'],
            ['Professional web design agency', '$5,000 to $20,000+', 'A team for design, build and often writing and search'],
            ['Fully custom design', '$3,000 to $20,000+', 'Unique layouts and features built for your firm'],
            ['Hosting and domain after launch', 'A few dollars to $250 a month, plus about $20 a year for the domain', 'Keeping the site online under your own name'],
        ],
        'note': 'Clio, How Much Are Attorney Websites? (2024). Estimates for attorney websites in general, not quotes. Prices vary by provider and may have changed.',
    },
    'estate-budget-channels': {
        'caption': 'Common marketing channels for estate planning firms compared',
        'head': ['Channel', 'Main cost', 'What it buys'],
        'rows': [
            ['Google Business Profile', 'Free to create. Your time', 'Visibility on Google Maps and in local results'],
            ['Website and SEO', 'Build cost plus ongoing work', 'Being found when families search for wills, trusts and probate help'],
            ['Helpful content', 'Writing and attorney review time', 'Answers that keep your name in front of people for months'],
            ['Referral partners', 'Time, meals and events', 'Introductions from advisors, accountants and past clients'],
            ['Seminars and webinars', 'Venue, invitations and preparation', 'Direct contact with people ready to plan'],
            ['Google Ads', 'A daily budget you set, paid per click', 'Visibility now, which stops when spending stops'],
        ],
        'note': 'General comparison for illustration. Costs and results vary by firm and market.',
    },
    'pi-inhouse-agency': {
        'caption': 'In-house, agency and hybrid marketing compared',
        'head': ['', 'In-house team', 'Agency', 'Hybrid'],
        'rows': [
            ['Knows your firm', 'Best. Works inside the firm every day', 'Needs your input and access', 'Good. The in-house lead brings the context'],
            ['Range of skills', 'Limited to the people you hire', 'Wide. Several specialists', 'Wide, with one owner inside'],
            ['Speed of small changes', 'Fast', 'Depends on the agreement', 'Fast for small jobs, planned for big ones'],
            ['Costs to plan for', 'Salary, benefits, tools, training, management time', 'Monthly fee and your staff time', 'One salary plus a smaller outside fee'],
            ['If someone leaves', 'Knowledge can leave with them', 'The agency covers the gap', 'The firm keeps the plan and the accounts'],
            ['Best fit', 'Larger firms with steady, varied work', 'Smaller firms that need several skills', 'Growing firms with several offices'],
        ],
        'note': 'General comparison for illustration. Costs, quality and fit vary by firm, market and provider.',
    },
    'criminal-search-demand': {
        'caption': 'Estimated US monthly searches and cost per click, criminal defense searches (Semrush, 9 December 2026)',
        'head': ['Search term', 'Est. monthly US searches', 'Avg. cost per click (USD)'],
        'rows': [
            ['dui lawyer', '450,000', '$38.83'],
            ['criminal defense attorney', '90,500', '$20.12'],
            ['criminal defense attorney near me', '22,200', '$17.00'],
            ['dui attorney', '22,200', '$38.39'],
            ['dui lawyer near me', '18,100', '$25.05'],
            ['dwi lawyer', '18,100', '$38.83'],
            ['domestic violence lawyer', '12,100', '$19.96'],
            ['federal criminal defense attorney', '6,600', '$23.06'],
            ['sex crimes lawyer', '6,600', '$24.18'],
            ['assault lawyer', '6,600', '$23.80'],
            ['expungement lawyer', '5,400', '$7.66'],
            ['theft lawyer', '2,900', '$14.31'],
            ['drug lawyer', '2,900', '$14.19'],
            ['how much does a criminal lawyer cost', '720', '$5.11'],
            ['do i need a lawyer for a dui', '140', '$16.31'],
        ],
        'note': 'Semrush Keyword Overview, US database, read 9 December 2026. Figures are estimates and change month to month.',
    },
    'criminal-lead-sources': {
        'caption': 'Criminal defense lead sources compared',
        'head': ['Source', 'Cost', 'Speed', 'Is the lead shared?', 'Who owns it'],
        'rows': [
            ['Google search and maps (SEO)', 'Time and work to build pages and reviews, with no fee per lead', 'Slow to start, then steady', 'No. The person contacts your firm directly', 'Your firm'],
            ['Referrals', 'Time spent on relationships. Bar rules limit paying for them', 'Slow to build', 'Rarely', 'Your firm, through the referrer\'s trust'],
            ['Legal directories', 'Listing or upgrade fees', 'Weeks', 'Yes. Your profile sits beside rival firms', 'The directory owns the page and its traffic'],
            ['Paid search ads', 'A charge for each click, whether or not the person calls', 'Days', 'No, but the flow stops when spending stops', 'You keep the contact. The ad platform controls the traffic'],
            ['Lead vendors', 'A fee per lead or per call', 'Days', 'Often, depending on the vendor', 'The vendor controls the source'],
        ],
        'note': 'General comparison. Terms, prices and rules vary by vendor, market and state.',
    },
}

CSS = ('<style id="ca-extras-css">'
       '.ca-audit{margin:28px 0;padding:20px 22px;border:1px solid #e6dfd2;border-left:4px solid var(--ca-gold,#CEAA32);'
       'background:var(--ca-cream,#F5F1EA);border-radius:4px}'
       '.ca-audit p{margin:0}.ca-audit strong{display:block;margin-bottom:6px;font-size:.82em;letter-spacing:.06em;text-transform:uppercase}'
       '.ca-tbl{margin:24px 0;overflow-x:auto;-webkit-overflow-scrolling:touch}'
       '.ca-tbl table{width:100%;min-width:620px;border-collapse:collapse;font-size:.92em;line-height:1.45}'
       '.ca-tbl caption{text-align:left;font-weight:600;padding:0 0 10px}'
       '.ca-tbl th,.ca-tbl td{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid #e4e4e7}'
       '.ca-tbl thead th{background:#0E0E0F;color:#fff;font-weight:600}'
       '.ca-tbl tbody th{font-weight:600}'
       '.ca-tbl-note{font-size:.85em;color:#45454b;margin:8px 0 0}'
       '</style>')


def table_html(t):
    e = lambda x: html.escape(x, quote=False)
    head = ''.join(f'<th scope="col">{e(c)}</th>' for c in t['head'])
    rows = ''.join('<tr><th scope="row">' + e(r[0]) + '</th>' + ''.join(f'<td>{e(c)}</td>' for c in r[1:]) + '</tr>'
                   for r in t['rows'])
    return (f'<div class="ca-tbl" {MARK}="table" role="region" aria-label="{html.escape(t["caption"])}" tabindex="0">'
            f'<table><caption>{e(t["caption"])}</caption><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>'
            f'<p class="ca-tbl-note">{e(t["note"])}</p></div>')


def patch(path):
    h = open(path, encoding='utf-8').read()
    if '<article class="post"' not in h or MARK in h:
        return 0
    slug = os.path.basename(os.path.dirname(path)) if os.path.basename(path) == 'index.html' else os.path.splitext(os.path.basename(path))[0]
    n = 0
    boxes = re.findall(r'<p>From our audits\. ', h)
    if boxes:
        if slug not in AUDIT_SLUGS:
            raise SystemExit(f'extras_patch: "From our audits" box not allowed on {slug}')
        if len(boxes) != 1:
            raise SystemExit(f'extras_patch: {slug} has {len(boxes)} audit boxes, expected 1')
        h, k = re.subn(r'<p>From our audits\. (.*?)</p>',
                       lambda m: f'<aside class="ca-audit" {MARK}="audit" aria-label="From our audits"><p><strong>From our audits.</strong> {m.group(1)}</p></aside>',
                       h, count=1, flags=re.S)
        n += k
    elif slug in AUDIT_SLUGS:
        raise SystemExit(f'extras_patch: {slug} is missing its "From our audits" box')

    def tab(m):
        name = m.group(1)
        if name not in TABLES:
            raise SystemExit(f'extras_patch: unknown table {name} in {slug}')
        return table_html(TABLES[name])
    h, k = re.subn(r'<p>\{\{table:([a-z0-9-]+)\}\}</p>', tab, h)
    n += k
    if '{{table:' in h:
        raise SystemExit(f'extras_patch: table marker left in {slug}')
    if n:
        if '—' in h or '&mdash;' in h:
            raise SystemExit(f'extras_patch: em dash in {slug}')
        h = h.replace('</head>', CSS + '</head>', 1)
        open(path, 'w', encoding='utf-8').write(h)
    return n


done = 0
for root, _, files in os.walk(os.path.join(PUB, 'blog')):
    for fn in files:
        if fn.endswith('.html'):
            done += patch(os.path.join(root, fn))
print(f'extras_patch: {done} extras')
