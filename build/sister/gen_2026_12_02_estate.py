#!/usr/bin/env python3
"""2026-12-02 estate post: Estate Planning Website Design (SEO-centric, Mash 2026-12-02 "make em seo centric"). Semrush web UI (US, bulk) 2026-12-02: estate planning website design 170 KD3 ($13.51), estate planning attorney website design 110 KD22, estate planning website 90 KD19, best estate planning websites 30 (~400).
Nearest live page: blog/website-redesign-seo-for-estate-planning-firms (keeping rankings during a redesign, different intent). Facts used (sources_patch): Caring.com 2025 wills study, Core Web Vitals (targets), Google title links, WCAG 2 overview, Google local ranking, ABA Model Rule 7.1. No pricing.
Rewritten 2026-12-02 to Mash's brief: page-by-page outline, Caring.com and Core Web Vitals figures. No "From our audits" box (no estate audits yet)."""
import json, os
P = {
 'slug': 'estate-planning-website-design',
 'keyword': 'estate planning website design',
 'title': 'Estate Planning Website Design: Build a Site That Ranks',
 'meta': 'What an estate planning attorney website needs to rank on Google and turn visitors into consultations: pages, speed, mobile design, trust signals and SEO basics.',
 'h1': 'Estate Planning Website Design: How to Build an Attorney Website That Ranks and Converts',
 'nav_label': 'Estate Planning Website Design',
 'tag': 'Website Design',
 'date': '2026-12-02',
 'lead': "People rarely hire an estate planning attorney on impulse. They think about it for months, often after a health scare, a new grandchild or a parent's passing. When they finally search for help, they compare a few firms side by side, and the website does much of the talking. A clear, calm, easy to use site makes a firm feel trustworthy. A slow, dated or confusing one sends people back to the search results. Design and SEO are closely tied here: the same choices that help visitors, such as clear pages for each service, fast loading and plain language, also help Google understand and rank the site. In the end, a family often sits with three firm websites open side by side and asks a simple question: which of these feels clear, current and easy to call? The site that wins that comparison usually gets the consultation.",
 'quick_answer': "Good estate planning website design combines a calm, trustworthy look with a structure Google can read. The site needs a clear page for each main service, such as wills, trusts, powers of attorney, probate and elder law, plus a page for each real office location. It should load fast, work well on phones, be easy to read for older visitors and make booking a consultation simple. Each page needs a clear title and heading, helpful content written for your state, and trust signals such as attorney bios, credentials and reviews. Built this way, the website becomes the base for all your SEO, so every service page has a fair chance to rank and every visitor has an easy path to call.",
 'takeaways': [
  ['Design Is Part of SEO.', 'Structure, speed and clear pages help both visitors and Google.'],
  ['One Service, One Page.', 'Wills, trusts, probate and elder law each need their own page.'],
  ['Design for Older Readers.', 'Large text, strong contrast and simple menus help everyone.'],
  ['Fast and Mobile First.', 'Many visitors read on phones, so the site must load quickly there.'],
  ['Show Real People.', 'Attorney bios, photos and credentials build trust for a long decision.'],
  ['Make Booking Easy.', 'Clear calls to action and short forms turn readers into consultations.'],
 ],
 'sections': [
  {'h2': 'How Estate Planning Clients Choose a Firm',
   'answer': 'Slowly, and by comparison. People put off estate planning for years, then read several firm websites side by side before they book.',
   'paras': [
    "Delay is the starting point. In the Caring.com 2025 Wills and Estate Planning Study, \"Only 24% of wills survey respondents said they have a will\", and 43% of respondents without a will said they \"just haven't gotten around to it\". The people who reach your website have often been meaning to do this for years. Something finally moved them: a diagnosis, a new grandchild, a parent's estate stuck in probate.",
    "That shapes how they decide. They are not choosing in a panic, so they read carefully, compare firms and often come back several times before booking. A site that feels calm, clear and current keeps them reading. A slow, dated or confusing one gives a person who has already delayed for years another reason to close the tab and put it off again.",
    "Design and SEO are tied together here. Google looks at what each page is about, how useful it is and how well it works for visitors. The same choices that help a careful reader, such as one clear page per service, fast loading and plain language, also help Google match each page to the right searches.",
   ]},
  {'h2': 'Page by Page: What the Site Needs',
   'answer': 'A homepage, then pages for wills, trusts, probate and elder law, plus attorney bios, a fees page and a contact page for each real office.',
   'paras': [
    "Home. Say who you help, where you practice and what to do next, in the first screen. Each page on the site should target one main search, so put that idea in the page title and main heading in natural words. Google says title links are generated automatically, but a clear, accurate title tag is one of the main things it looks at.",
    "Wills. Explain what a will does and does not do in your state, who needs one, what happens without one and how your process works. Link to powers of attorney and health care directives, which most clients need alongside a will.",
    "Trusts. Give revocable living trusts their own page, and special needs or other trusts their own pages if you handle them. Readers here are comparing a will with a trust, so answer that comparison plainly for your state.",
    "Probate. Many visitors arrive because a parent died and they are now the executor. Explain the probate steps in your state and your county courts, typical timelines in general terms and how you help. Trust administration can live here or on its own page.",
    "Elder law. If you offer Medicaid planning, long term care planning or guardianship, give each its own page. These visitors are often adult children planning for a parent, so write to them as well as to the parent.",
    "Attorney bios. Real photos, the attorney's path into estate planning, bar admissions and what a first meeting with them looks like. For a personal decision, the bio page is often the second page people read.",
    "Fees. If you offer flat fees, say so and explain what a plan includes. Even a page that only explains how fees work and what affects the price answers a question every visitor has.",
    "Contact and locations. Give each real office a page with the same firm name, address and phone number used on your Google Business Profile. Google says local results are mainly based on relevance, distance and popularity, and accurate location pages support all three. Avoid copying pages for nearby towns where you have no office. Our guide to [[a:blog/estate-planning-keywords|estate planning keywords]] shows the searches each of these pages can target.",
   ]},
  {'h2': 'Speed and the Core Web Vitals Targets',
   'answer': 'Aim for the targets Google publishes: LCP within 2.5 seconds, INP under 200 milliseconds and CLS under 0.1, measured on real phones.',
   'paras': [
    "Google's Core Web Vitals measure real-world user experience for loading performance, interactivity and visual stability, and Google publishes a target for each. Largest Contentful Paint (LCP), the time until the main content shows, should be within 2.5 seconds. Interaction to Next Paint (INP), how quickly the page responds to a tap or click, should be under 200 milliseconds. Cumulative Layout Shift (CLS), how much the page jumps around while it loads, should be under 0.1.",
    "On law firm sites, the usual causes of a slow LCP are oversized photos, background videos and sliders at the top of the page. A poor INP often comes from chat widgets and tracking scripts that load before the content. A high CLS often comes from banners and images that load without reserved space and push the text down just as someone starts reading.",
    "Check these numbers for your own pages in Search Console and PageSpeed Insights, on a phone with an ordinary connection rather than on an office computer. Then check again after every new plugin, photo or tracking tag, because sites tend to slow down over time.",
   ]},
  {'h2': 'Designing for Older Visitors and Accessibility',
   'answer': 'Use large readable text, strong contrast, short menus, tappable phone numbers and the accessibility standards in WCAG 2.',
   'paras': [
    "Many estate planning clients are in their fifties, sixties and older, and many are planning for parents who are older still. Design choices that help them also help everyone else. Use a comfortable text size, strong color contrast between text and background, and plenty of space between lines and buttons.",
    "Keep menus short and labels plain. Wills and Trusts is clearer than Legacy Solutions. Make phone numbers tappable and easy to see, because many older visitors prefer to call. Avoid tiny links, moving text and pop ups that are hard to close.",
    "Accessibility guidelines give a useful checklist. The Web Content Accessibility Guidelines, known as WCAG 2, set out standards for making web content usable by people with disabilities, such as text alternatives for images, keyboard access and readable contrast. Following them makes your site easier for every visitor and reduces the risk of accessibility complaints. Requirements can vary, so consider an accessibility review for your most important pages.",
   ]},
  {'h2': 'Trust Signals and the Bar Rules on Ratings and Testimonials',
   'answer': 'Show real attorneys, real credentials and honest reviews, and keep every rating, testimonial and claim inside your state bar rules.',
   'paras': [
    "Estate planning is personal. People are sharing details about their family, health and money, so they want to know who they will be working with. Real photos, short bios, credentials that matter, such as bar admissions and certifications your state recognizes, and a clear description of how the work is done all build trust.",
    "Reviews and ratings help, but they are attorney advertising. ABA Model Rule 7.1 says a lawyer shall not make a false or misleading communication about the lawyer's services, and the comments to that rule warn that even a truthful report of past results can mislead if it creates unjustified expectations. Many states go further, with specific rules on testimonials, endorsements, third party ratings and words like specialist or expert, and some require disclaimers next to them.",
    "Before you add a testimonial, a ratings badge or an award logo, check your state bar's current rules and have an attorney review the page. Link to your Google reviews rather than copying selected ones without context, and make sure any rating you show is current and explains who gave it.",
   ]},
  {'h2': 'Turning Visits Into Booked Consultations',
   'answer': 'Make the next step obvious on every page, keep forms short, offer more than one way to book and follow up the same day.',
   'paras': [
    "Every page should answer the question what do I do next. Use a clear button, such as Book a Consultation or Call Us, near the top and again near the end of each page. Make the phone number visible and tappable on phones.",
    "Keep forms short. Ask for a name, a way to contact the person and a short note about what they need. Long forms with detailed questions about assets put people off before they have even met you. Some firms add online scheduling so visitors can pick a time themselves, which suits people who have delayed and want to act while the decision feels fresh.",
    "A simple checklist of documents to gather before a first meeting can help too. But the biggest gains usually come from the basics: a clear call to action, a short form and someone who answers and follows up the same day. Track which pages produce calls, forms and booked consultations, so you know which pages to improve first.",
   ]},
  {'h2': 'Redesign Versus Start Fresh',
   'answer': 'Keep and improve a site that already ranks, protecting its addresses and links. Start fresh only when the current site cannot be fixed.',
   'paras': [
    "If your current site already ranks for some searches and has links from other sites, a redesign should keep that value. Changing page addresses without redirects, removing pages that bring traffic or cutting helpful content can cost rankings that took years to earn. Our guide to [[a:blog/website-redesign-seo-for-estate-planning-firms|website redesign SEO for estate planning firms]] walks through how to protect them.",
    "If your current site is very small, very slow or built on a platform that cannot be fixed, starting fresh may be simpler. Even then, map your old pages to new ones and redirect each address, so visitors and Google land in the right place.",
    "Either way, plan the structure before the look: the page list above, the search each page targets and how the pages link together. CaseAuthority is an SEO agency that specializes in law firms, and this is the order we work in for estate planning firms: page plan first, then a fast, accessible design, then tracking of which pages book consultations after launch.",
    "Google, Google Business Profile and Google Search Console are trademarks of Google LLC, and Caring.com is a trademark of its owner. CaseAuthority is not affiliated with either. This article is general marketing information, not legal or ethics advice, and no SEO agency or designer can promise a ranking, a number of visitors or a number of new clients.",
   ]},
 ],
 'faq': [
  {'q': 'What Makes a Good Estate Planning Website?', 'a': 'A calm, trustworthy design, one clear page per service and office, fast loading, easy reading for older visitors, real attorney bios and a simple way to book.'},
  {'q': 'How Many Pages Does an Estate Planning Website Need?', 'a': 'Enough to give each main service and each real office its own page, plus a homepage, attorney bios, contact page and a resources section.'},
  {'q': 'Does Website Design Affect Google Rankings?', 'a': 'Yes. Structure, speed, mobile layout and clear content all affect how well Google can understand and rank your pages.'},
  {'q': 'Will a Redesign Hurt My Rankings?', 'a': 'It can if page addresses change without redirects or helpful pages are removed. Plan the redesign with SEO in mind to protect what you have built.'},
  {'q': 'Does an Estate Planning Website Need to Be Accessible?', 'a': 'Yes. Following accessibility guidelines like WCAG 2 makes your site easier for every visitor, especially older clients, and lowers the risk of complaints.'},
  {'q': 'Can CaseAuthority Help With Our Estate Planning Website?', 'a': 'Yes. CaseAuthority is an SEO agency that specializes in law firms and can plan, build or improve estate planning websites built to rank.'},
 ],
 'related': ['estate-planning-seo-company', 'estate-planning-marketing', 'digital-marketing-for-estate-planning-lawyers', 'estate-planning-attorney-marketing'],
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(os.path.join(here, 'estate', P['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', P['slug'])
