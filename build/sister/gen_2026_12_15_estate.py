#!/usr/bin/env python3
"""2026-12-15 estate post: Estate Planning Attorney Bio. Replaces the first pick (practice area pages), which the cannibalization re-check found overlaps
blog/estate-planning-website-design (section "Page by Page: What the Site Needs"). Mash's go 2026-12-15 covers the swap via the coordinator.
Semrush US (trial in Mash's Chrome 2026-12-15): attorney bio 90/KD12, lawyer bio 50/2, attorney biography 40/0, attorney bio examples 30, how to write an attorney bio 20,
lawyer bio examples 20, legal bio 20 (estate planning attorney bio itself shows 0). Keyword first in slug, title, H1 and first sentence; title names the niche.
GEO query fan-out (Google SERP for attorney bio 2026-12-15: PAA "How to write a lawyer bio?", "What is a good bio example?", "What is the best bio for a lawyer on Instagram?"; top results are bio best-practice guides + Semrush cluster):
what to include, opening line, credentials and bar admissions, certifications and the word specialist, photo and video, length, first person vs third person,
bio examples / template, linking bios to practice pages and article bylines, E-E-A-T, ProfilePage / Person markup, bios on directories and social profiles, AI answers, updating.
Nearest live: blog/estate-planning-website-design (one paragraph on attorney bios inside a page-by-page section), blog/legal-content-writing-for-estate-planning-firms (author bylines), blog/linkedin-for-estate-planning-lawyers (LinkedIn profile).
Facts, opened 2026-12-15: Google Search Central Creating helpful content (Who / bylines question, E-E-A-T, trust most important); Google Search Central ProfilePage structured data
(primary focus must be a single person or organization affiliated with the site); catalog: Caring.com 2025 wills study (24%), Clio solo/small 2025 referrals (59%)."""
import json, os
P = {
 'slug': 'estate-planning-attorney-bio',
 'keyword': 'attorney bio',
 'title': 'Estate Planning Attorney Bio: How to Write One That Ranks',
 'meta': 'How to write an estate planning attorney bio that builds trust and helps SEO: what to include, a simple structure, credentials, photos, schema and common mistakes.',
 'h1': 'Estate Planning Attorney Bio: How to Write One That Builds Trust and Helps You Rank',
 'nav_label': 'Attorney Bio',
 'tag': 'Website Content',
 'date': '2026-12-15',
 'lead': "An estate planning attorney bio is often the second page a future client reads, right after the page about wills or trusts that brought them in. They are deciding something personal: who will help them plan for their death, their children's future or a parent's care. They want to know who you are, how you work and whether they will feel comfortable sitting across the table from you. Most bios answer none of that. They list a law school, a bar admission and a few associations, and leave the reader to guess the rest.",
 'quick_answer': "A good estate planning attorney bio opens with who you help and how, then shows your experience in wills, trusts, probate or elder law, your bar admissions and any relevant training, and what a first meeting with you looks like. Use a real, recent photo, write in plain language and keep it scannable. Link the bio to the practice pages and articles you wrote, and mark it up so search engines understand who you are. A clear bio helps visitors trust you, and it supports the expertise and trust signals Google looks for on legal topics.",
 'takeaways': [
  ['Lead With Who You Help.', 'Open with clients and outcomes, not your law school.'],
  ['Show Estate Planning Experience.', 'Wills, trusts, probate, elder law: say what you actually do.'],
  ['Describe the First Meeting.', 'People want to know what working with you feels like.'],
  ['Credentials Still Matter.', 'Bar admissions and real training back up the story.'],
  ['Connect the Bio to Your Content.', 'Bylines and practice pages should link to it.'],
  ['Keep It Current.', 'Update it when your practice, credentials or photo change.'],
 ],
 'sections': [
  {'h2': 'Why the Bio Page Matters So Much in Estate Planning',
   'answer': 'Estate planning is personal and often put off for years. People choose a lawyer they feel they can trust, and the bio is where they decide.',
   'paras': [
    "Many people delay estate planning for a long time. A Caring.com study found that only 24% of respondents said they have a will. When someone finally starts, they usually compare a few firms, read slowly and look for signs that the lawyer will be patient, clear and easy to talk to.",
    "That makes the bio unusually important. A practice page explains what a revocable trust is. The bio explains why this particular lawyer is the right person to set one up for this particular family. Referrals work the same way: even a client sent by a financial advisor will usually look up the attorney before calling, and in Clio's 2025 research, 59% of solo and small firms report that referrals are their highest source of leads.",
    "Bios also matter to search engines and AI tools, which try to understand who is behind the advice on a site. A clear bio helps them connect your articles, your practice pages and your profiles across the web to one real, qualified person.",
   ]},
  {'h2': 'What to Include in an Estate Planning Attorney Bio',
   'answer': 'Who you help, the estate planning work you do, your credentials, how you work with clients, where you practice, and a way to get in touch.',
   'paras': [
    "A complete bio usually covers six things. Who you help, such as young families, business owners, retirees or adult children caring for a parent. What you do, naming the specific work: wills, revocable trusts, special needs trusts, powers of attorney, probate, trust administration or Medicaid planning. Your credentials, including bar admissions, any advanced degree such as an LL.M. in taxation, and relevant training. How you work with clients, including what a first meeting involves. Where you practice, with the counties or cities you serve. And a clear next step, such as a phone number or booking link.",
    "Add a little about you as a person, if you are comfortable with it. Why you chose estate planning, a family experience that shaped how you work, or what you do outside the office. One or two sentences is enough. It gives the reader something human to connect with.",
    "Leave out long lists of every association you have joined and every seminar you have attended. Keep the ones that a client would recognize or that show real estate planning knowledge.",
   ]},
  {'h2': 'A Simple Structure You Can Follow',
   'answer': 'Open with a client-focused sentence, then experience, then how you work, then credentials, then a personal note and a call to action.',
   'paras': [
    "Here is a structure that works for most estate planning attorneys. Adapt it to your voice and practice.",
    "First line: who you help and what you help them do. For example, a sentence saying you help families in a named county create wills and trusts that keep decisions out of court and make things easier for the people they leave behind. Second, two or three sentences on your estate planning experience: the types of plans you build, the kinds of families you work with, and any focus such as blended families, business succession or special needs planning. Third, how you work: what happens at the first meeting, how you explain options and how you keep plans up to date. Fourth, credentials: bar admissions, education and relevant training. Fifth, a short personal note. Last, how to reach you.",
    "Write it in the first person or the third person, but be consistent across the firm. First person often feels warmer for a solo or small firm. Third person can work better for larger firms with many attorneys. Either way, use plain words. Your reader is not a lawyer.",
   ]},
  {'h2': 'Credentials, Certifications and the Word Specialist',
   'answer': 'List real credentials accurately. Be careful with words like specialist, expert or certified, which many state bars restrict.',
   'paras': [
    "Credentials reassure people, as long as they are clear and accurate. List your bar admissions, your law degree and any advanced degree, and certifications that relate to estate planning or elder law.",
    "Be careful with the words specialist, expert and certified. Many states limit when a lawyer may say they specialize or are certified in an area, and some only allow it for certifications approved by the state bar or a recognized board. Check your state's rules before using those words in your bio, your headline or your page title.",
    "Ratings and awards need the same care. If you mention a peer rating or listing, describe it accurately and follow your state's rules on comparisons. Our article on the [[a:blog/martindale-av-rating|Martindale AV rating]] explains how one common rating works.",
   ]},
  {'h2': 'Photos, Video and the Details That Build Trust',
   'answer': 'Use a recent, professional photo that looks like you. A short video introduction can help nervous clients feel they already know you.',
   'paras': [
    "Your photo should look like the person a client will meet. A recent, well-lit, professional photo with a friendly expression works better than an old studio portrait or a heavily edited image. Use the same photo, or a similar one, on your Google Business Profile, LinkedIn and directory profiles, so people recognize you.",
    "A short video, one or two minutes, can do a lot for estate planning clients. Talk about who you help and what a first meeting is like. Keep it simple and unscripted enough to sound natural. Add captions, because many people watch without sound.",
    "Small details also help: the languages you speak, whether you offer home or hospital visits, whether you meet by video, and whether you work with clients' adult children. These answer real questions families have and can set you apart.",
   ]},
  {'h2': 'How a Bio Helps SEO and AI Answers',
   'answer': 'Bios support trust signals Google values on legal topics, connect your content to a real expert, and give search engines and AI tools clear facts about you.',
   'paras': [
    "Google's guidance on helpful content describes experience, expertise, authoritativeness and trust, and says that of these, trust is most important. It also asks site owners to consider: Is it self-evident to your visitors who authored your content? On a law firm site, the attorney bio is the clearest answer to that question.",
    "Connect your bio to the rest of the site. Put a byline on every article you write and link it to your bio. Link the bio to the practice pages for the work you do, and link those pages back to you. Our guide to [[a:blog/legal-content-writing-for-estate-planning-firms|legal content writing for estate planning firms]] covers bylines in more detail.",
    "Structured data can help search engines read the page. Google documents ProfilePage markup, and says the primary focus of the page must be a single person or organization that is affiliated with the overall website, which fits an attorney bio. Your developer can add it, along with Person details such as your name, job title, the firm you work for and links to your official profiles.",
    "AI tools such as ChatGPT and Google's AI features pull together what is published about a lawyer across the web. Consistent facts on your bio, your Google Business Profile, LinkedIn and directories make it more likely that what they say about you is accurate. Our article on [[a:blog/linkedin-for-estate-planning-lawyers|LinkedIn for estate planning lawyers]] covers the LinkedIn side.",
   ]},
  {'h2': 'How Long Should an Attorney Bio Be?',
   'answer': 'Long enough to answer who, what, how and why, usually a few short paragraphs plus a credentials list. Make it easy to scan.',
   'paras': [
    "Most good bios run a few hundred words. Shorter than that, and they usually leave out how you work. Much longer, and the important parts get lost.",
    "Make it scannable. Use short paragraphs, a clear opening line and a separate list for bar admissions, education and memberships. Put the most important information near the top, because many readers will not scroll far on a phone.",
    "For shorter versions, such as a speaker bio or a directory profile, start from the same opening line and trim. Keeping one core version makes it easier to stay consistent everywhere.",
   ]},
  {'h2': 'Common Bio Mistakes Estate Planning Firms Make',
   'answer': 'Starting with law school, using jargon, listing every association, using old photos, making unchecked claims, and never updating the page.',
   'paras': [
    "These are the problems that show up most often on estate planning bios.",
    "Opening with education instead of clients. Legal terms with no explanation. Lists of every committee and association. A photo that is ten years old. Claims like best or top estate planning lawyer with nothing to support them. Specialist language that your state may not allow. No link from articles or practice pages. A bio that still lists a practice area the attorney stopped handling years ago.",
    "Each of these is easy to fix in an afternoon. Read your bio as a nervous first-time client would, and ask whether it tells them who you are and what working with you will be like.",
    "CaseAuthority is an SEO agency that specializes in law firms, including estate planning firms. We review bios, practice pages and the signals that connect them as part of our SEO work for estate planning practices.",
    "This article is general marketing information, not legal or ethics advice. Rules on specialization, certification, ratings and lawyer advertising vary by state, so check your state bar's rules before publishing. Statistics are as published by the sources linked above. Google is a trademark of Google LLC, ChatGPT is a trademark of OpenAI, and LinkedIn is a trademark of LinkedIn Corporation. CaseAuthority is not affiliated with Google, OpenAI, LinkedIn or any source cited. No agency can promise rankings or a number of clients.",
   ]},
 ],
 'faq': [
  {'q': 'How Do You Write an Attorney Bio?', 'a': 'Start with who you help and how, then describe your experience, how you work with clients, your credentials and a short personal note. End with a clear way to get in touch.'},
  {'q': 'What Should an Estate Planning Attorney Bio Include?', 'a': 'The clients you serve, the estate planning work you do, your bar admissions and relevant training, what a first meeting looks like, where you practice and how to contact you.'},
  {'q': 'Should an Attorney Bio Be in First or Third Person?', 'a': 'Either works. First person often feels warmer for small firms, third person suits larger firms. Pick one and use it across the firm.'},
  {'q': 'How Long Should a Lawyer Bio Be?', 'a': 'Usually a few hundred words, plus a short list of credentials. Keep paragraphs short and put the most important points first.'},
  {'q': 'Can I Call Myself an Estate Planning Specialist?', 'a': 'Only if your state\'s rules allow it. Many states limit the words specialist and certified to approved certifications, so check your state bar first.'},
  {'q': 'Does an Attorney Bio Help SEO?', 'a': 'It helps indirectly. A clear bio linked from your articles and practice pages supports the trust and expertise signals Google looks for on legal topics.'},
  {'q': 'Can CaseAuthority Review Our Attorney Bios?', 'a': 'Yes. CaseAuthority is an SEO agency that specializes in law firms, and bio and practice page reviews are part of our work with estate planning firms.'},
 ],
 'related': ['estate-planning-marketing', 'estate-planning-attorney-marketing', 'digital-marketing-for-estate-planning-lawyers', 'estate-planning-seo-company'],
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(os.path.join(here, 'estate', P['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', P['slug'])
