#!/usr/bin/env python3
"""2026-12-07 divorce post: Landing Pages for Divorce Lawyers (SEO-first: pages that rank and convert). Semrush web UI (US, bulk) 2026-12-07: law firm landing page 210 KD20 $15.30, landing pages for lawyers 170 KD20, lawyer landing page 170 KD25 $18.17, attorney landing page 140 KD17, law firm landing pages 90 KD19, landing page for lawyers 30 (~810). Mash approved 2026-12-07.
GEO query fan-out (Google AI Mode 2026-12-07): what a family law landing page needs (calm hero, credibility, situation-specific sections: contested and uncontested, custody and support, high-asset), real attorney profiles, a simple three-step process, privacy signals and low-friction intake, message match with the search or ad, mobile-first layout; plus landing page vs practice page vs home page, one page per keyword, area pages without doorway pages, testing and tracking.
Nearest live pages: blog/family-law-ppc (one ads-only section on landing pages), blog/website-content-for-divorce-attorneys (what pages say), local-seo-for-divorce-lawyers ("Area pages" block). This post stays SEO-led and points to the PPC post for ad-only pages.
Facts used (sources_patch): Google doorway abuse policy, Google helpful content, Google Ads landing page experience, Clio 2024 Legal Trends secret shopper (rate info / process), ABA Model Rule 7.1, WCAG 2. No prices."""
import json, os
P = {
 'slug': 'landing-pages-for-divorce-lawyers',
 'keyword': 'landing pages for divorce lawyers',
 'title': 'Landing Pages for Divorce Lawyers That Rank and Convert',
 'meta': 'How divorce and family law firms build landing pages that rank on Google and turn visitors into consultations: structure, copy, privacy and area pages.',
 'h1': 'Landing Pages for Divorce Lawyers: Pages That Rank on Google and Turn Visitors Into Consultations',
 'nav_label': 'Landing Pages',
 'tag': 'SEO Tactics',
 'date': '2026-12-07',
 'lead': "A woman sits in her car outside her children's school and searches how to file for divorce with kids in her county. She taps a result. If the page she lands on is a general homepage about every kind of family law, with a stock photo and a form asking for ten details, she goes back and tries the next firm. If it is a page about exactly her situation, written calmly, showing who she would speak to and what happens after she calls, she stays. That page is a landing page, and for a family law firm it does two jobs at once: it gives Google a clear page to rank for a specific search, and it gives a stressed parent a reason to reach out.",
 'quick_answer': "Landing pages for divorce lawyers are focused pages built around one situation or search, such as contested divorce, child custody or divorce in a named county, with one clear next step: book a consultation. For SEO, each landing page should target one group of similar searches, answer the questions behind them in plain language, show real attorneys, explain the process in a few steps, and make contact easy and private on a phone. Avoid near copies that only swap a city name, which Google can treat as doorway pages. Keep paid ad landing pages separate where they need different wording, and track calls and forms from each page so you know which ones bring consultations.",
 'takeaways': [
  ['One Situation per Page.', 'Contested divorce, custody and support each deserve their own page.'],
  ['Rank and Convert.', 'A good landing page answers the search and makes the next step easy.'],
  ['Show Real People.', 'Attorney photos and names build trust a stock photo cannot.'],
  ['Privacy Is Part of the Design.', 'Short forms, discreet contact options and no pressure.'],
  ['No Copy and Paste City Pages.', 'Area pages need real local detail or they can hurt you.'],
  ['Track Each Page.', 'Measure calls and forms per page to see what earns consultations.'],
 ],
 'sections': [
  {'h2': 'What Is a Landing Page for a Family Law Firm?',
   'answer': 'It is a page built around one situation or search, with one main goal: helping the right visitor contact the firm. Many of your practice pages can work as landing pages if they are built that way.',
   'paras': [
    "In marketing, a landing page is simply the page someone lands on after a search, an ad or a link. In practice, the term usually means a page with a single focus and a single next step. For a divorce firm, that focus might be uncontested divorce, child custody, spousal support, high asset divorce, divorce for military families or divorce in a specific county.",
    "This is different from your homepage, which has to introduce the whole firm, and from a blog post, which answers a question for someone still researching. A landing page sits in the middle. It speaks to a person who knows their situation and is deciding who to call.",
    "For SEO, the important point is that each landing page should be the one page on your site that targets its group of searches. If your homepage, a custody page and a custody blog post all try to rank for child custody lawyer in your city, they compete with each other. Give the search one clear home and let the other pages link to it.",
   ]},
  {'h2': 'Landing Pages for Search Versus Landing Pages for Ads',
   'answer': 'Pages built to rank need depth and answers. Pages built only for ads can be shorter and tightly matched to the ad. Many firms need both.',
   'paras': [
    "A page that ranks in organic search has to earn its place. It needs enough useful content to answer the questions behind the search, clear headings, links from the rest of your site and the trust signals Google looks for. These pages are usually your practice area pages and situation pages, built to stay and grow over time.",
    "A page built for paid ads has a different job. It can be shorter, often hidden from search, and written to match a specific ad and keyword exactly. In Google Ads, landing page experience is described as how relevant and useful your landing page is to people who click your ad, and it is one of the parts of how ads are judged. Our article on [[a:blog/family-law-ppc|family law PPC]] covers ad landing pages in detail.",
    "The two kinds can share design, trust elements and intake forms. What they should not do is duplicate each other in search. If you build short ad pages with near identical wording to your practice pages, keep them out of search with a noindex tag so they do not compete with the pages you want to rank.",
   ]},
  {'h2': 'Which Landing Pages Should a Divorce Firm Build?',
   'answer': 'Start with the situations you most want to take on and the searches people really use, then build one strong page for each.',
   'paras': [
    "Most family law firms start with a core set: divorce, contested divorce, uncontested divorce, child custody, child support, spousal support or alimony, property division, modifications and enforcement, and protective orders if you handle them. Then add pages for situations that set your firm apart, such as high asset divorce, business owners, military families, same sex couples or grandparents seeking custody.",
    "Check the searches before you build. Your Search Console data, your intake notes and the questions callers ask will show which situations people actually look for in your area. A page for a situation nobody searches for may still help visitors who arrive from elsewhere on your site, but it will not bring much search traffic on its own.",
    "Build the pages you can make genuinely useful first. One well written custody page, with real detail about how custody is decided and what your firm does, will usually do more than five thin pages on custody variations.",
   ]},
  {'h2': 'What Should a Divorce Landing Page Include?',
   'answer': 'A calm headline that names the situation, a short direct answer, real attorneys, a simple process, proof you can be trusted and an easy, private way to get in touch.',
   'paras': [
    "Open with a headline that names the visitor's situation in their own words, such as Child Custody Lawyer in a named county, and one or two sentences that tell them they are in the right place. Put the phone number and a short form or booking link where they can be reached without scrolling on a phone.",
    "Then answer the questions behind the search. For a custody page, that might be how courts decide custody in your state, the difference between legal and physical custody, what happens at the first hearing and what a parent can do right now. Plain language matters. When secret shoppers contacted law firms for Clio's 2024 Legal Trends Report, Clio found that in phone conversations \"just 41% offered rate information, only 12% could provide an estimate of total cost, and only 36% could explain the process and next steps.\" A landing page that explains the process before the first call fills that gap.",
    "Show the people. Use real photos and short bios of the attorneys who handle these cases, not stock images of couples arguing. Add a simple three step outline of what happens next, for example a private consultation, a clear plan and ongoing representation. Include genuine reviews and any results you are allowed to share under your state's rules, without promising outcomes.",
    "Finish with a short frequently asked questions section and a closing call to action. Each element should help the visitor decide, and nothing should distract from the next step.",
   ]},
  {'h2': 'Writing Landing Page Copy That Ranks and Reassures',
   'answer': 'Write for the person first, using the words they search with, and let the page cover the topic fully enough for Google to see it as the best answer.',
   'paras': [
    "Google asks for helpful, reliable, people-first content, and a divorce landing page is a good test of that idea. The reader is often frightened, angry or exhausted. Short paragraphs, clear headings and a calm tone help more than legal jargon or aggressive slogans such as we fight dirty.",
    "Use the words people actually type. Parents search for custody, not conservatorship, even in states that use the formal term, so use the everyday word in headings and explain the legal term once. Include the place you serve naturally, in the headline, the opening and the details about local courts, without repeating the city in every sentence.",
    "Keep claims honest. ABA Model Rule 7.1 says a lawyer shall not make a false or misleading communication about the lawyer or the lawyer's services, and many states have their own rules on words like specialist and on past results and testimonials. Check your state rules before using awards, ratings or case outcomes on a landing page. Our article on [[a:blog/website-content-for-divorce-attorneys|website content for divorce attorneys]] covers how to write each type of page.",
   ]},
  {'h2': 'Privacy and Safety on Family Law Landing Pages',
   'answer': 'People researching divorce may share devices or be in unsafe homes. Design contact options and forms with that in mind.',
   'paras': [
    "Keep forms short. A name, a phone number or email, a safe time to contact and a short message box are usually enough to start. Ask for case details later, in a private conversation. Long forms on a phone lose people, and they ask for sensitive details before any trust exists.",
    "Add a line about privacy near the form: who will see the message, that contacting the firm does not create a public record and how the firm will reach out. Offer a choice of contact method and ask whether it is safe to leave a message. For pages that cover domestic violence or protective orders, consider a quick exit button and a link to the National Domestic Violence Hotline.",
    "Make the page easy for everyone to use. The Web Content Accessibility Guidelines, known as WCAG 2, set out how to make pages readable and usable for people with disabilities, including clear contrast, readable text and forms that work with a keyboard and screen readers.",
   ]},
  {'h2': 'Area Landing Pages Without Doorway Pages',
   'answer': 'Pages for the counties or cities you serve can help, but only when each one has real local value. Near copies that swap a city name can hurt.',
   'paras': [
    "Family law is local. People search for divorce lawyers in their county, and courts, filing steps and local practices differ from place to place. A page for each county or city where you genuinely work, with details about that court, local procedures, where you meet clients and how to reach you, can help both visitors and search engines.",
    "Google warns against the opposite approach. Google says doorway abuse is when sites or pages are created to rank for specific, similar search queries, and one of its examples is having multiple domain names or pages targeted at specific regions or cities that funnel users to one page. Twenty pages that only change the city name are a common example on law firm sites.",
    "If you serve many places, start with your main offices and the counties where most clients come from, and make each page genuinely different. Link each area page to your main practice pages and back. Our page on [[a:local-seo-for-divorce-lawyers|local SEO for divorce lawyers]] covers the map side of local search.",
   ]},
  {'h2': 'Speed, Mobile Layout and Technical Basics',
   'answer': 'Most visitors arrive on a phone. A landing page has to load quickly and work with one thumb.',
   'paras': [
    "Check every landing page on a phone, on mobile data. The headline, phone number and first answer should appear quickly, without a pop up covering them. Large images and video backgrounds often slow pages down, so compress them or drop them.",
    "Give each landing page a clear title and description that match the search, one main heading, a short readable web address and links to and from related pages. Make sure it is in your sitemap and not accidentally blocked from search. A page nobody can find cannot bring in consultations, however well it is written.",
   ]},
  {'h2': 'Measuring Which Landing Pages Bring Consultations',
   'answer': 'Track calls, forms and booked consultations from each page, then improve or merge the pages that do not perform.',
   'paras': [
    "Set up tracking so every call and form shows the page it came from. Over a few months you will see which pages rank, which bring visits and which turn those visits into consultations. A page with good traffic and few contacts usually needs a clearer next step or a better answer near the top. A page with few visits may need more depth, better internal links or a different focus.",
    "Test one change at a time, such as a shorter form, a new headline or moving the attorney bio higher, and give it enough time to judge. Keep notes of what you changed and when, so you can match changes to results.",
    "CaseAuthority is an SEO agency that specializes in law firms. For divorce and family law firms, we plan landing pages around real searches, write and build them to rank and convert, and track the consultations each page brings in.",
    "This article is general marketing information, not legal or ethics advice, and advertising rules vary by state and change over time. Google and Google Ads are trademarks of Google LLC, and Clio is a trademark of its owner. CaseAuthority is not affiliated with either company, and descriptions of their tools and findings are based on what they publish on their own sites. No SEO agency can promise a ranking, a number of calls or a number of new clients.",
   ]},
 ],
 'faq': [
  {'q': 'What Is a Landing Page for a Divorce Lawyer?', 'a': 'A page focused on one situation or search, such as child custody or contested divorce, with one main goal: helping the right visitor contact the firm.'},
  {'q': 'How Many Landing Pages Should a Family Law Firm Have?', 'a': 'One for each main situation you handle and each place you genuinely serve, as long as every page is useful on its own. Quality matters more than count.'},
  {'q': 'Should Landing Pages Be Different for Google Ads?', 'a': 'Often, yes. Ad pages can be shorter and closely matched to the ad. If they repeat your practice pages, keep them out of search so they do not compete.'},
  {'q': 'Can City Landing Pages Hurt My SEO?', 'a': 'They can if they are near copies that only change the city name. Google treats that as doorway abuse. Each area page needs real local detail.'},
  {'q': 'What Is the Most Important Part of a Divorce Landing Page?', 'a': 'A clear answer to the visitor’s situation near the top, real attorneys, and an easy, private way to get in touch on a phone.'},
  {'q': 'Can CaseAuthority Build Landing Pages for Our Firm?', 'a': 'Yes. CaseAuthority is an SEO agency that specializes in law firms and builds family law landing pages designed to rank on Google and turn visits into consultations.'},
 ],
 'related': ['family-law-seo', 'family-law-website-design', 'local-seo-for-divorce-lawyers', 'divorce-attorney-content-marketing'],
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(os.path.join(here, 'divorce', P['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', P['slug'])
