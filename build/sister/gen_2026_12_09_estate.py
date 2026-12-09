#!/usr/bin/env python3
"""2026-12-09 estate post: Small Law Firm Marketing (estate planning angle). Keyword picked by Mash 2026-12-09: "small law firm marketing" 880/mo KD24, ~1,790 with close variants. Keyword first in slug, title, H1 and first sentence (Mash).
GEO query fan-out (Google PAA + top results 2026-12-09): how to do marketing for a law firm, marketing plan for a small firm, budget friendly marketing, the 80/20 rule for attorneys, referrals, website, Google Business Profile, reviews, content, email, AI answers, tracking, time.
Nearest live: blog/estate-planning-marketing-ideas (list of 17 ideas), estate-planning-marketing (service page, keyword estate planning marketing), blog/seo-vs-ppc-for-estate-planning-attorneys. Angle here = a small firm's plan and priorities with limited time and budget.
Facts used (sources_patch): Clio 2025 solo and small firm highlights (59% referrals, 48% leads / 53% revenue for solos using listed tools), Clio 2025 Legal Trends Report (more than half would turn to the internet; 28% directed by AI to contact a lawyer), Google local ranking help, BrightLocal 2026 (47% / 20 reviews). No prices."""
import json, os
P = {
 'slug': 'small-law-firm-marketing',
 'keyword': 'small law firm marketing',
 'title': 'Small Law Firm Marketing: A Plan for Estate Planning Firms',
 'meta': 'Small law firm marketing for estate planning attorneys: where to spend limited time and money, from referrals and Google to reviews, content and tracking.',
 'h1': 'Small Law Firm Marketing: How Estate Planning Firms Win Clients Without a Big Budget',
 'nav_label': 'Small Law Firm Marketing',
 'tag': 'Marketing Basics',
 'date': '2026-12-09',
 'lead': "Small law firm marketing looks very different from what big firms do. There is no marketing department, no ad agency on retainer and no spare afternoon. In a two-lawyer estate planning practice, the person who drafts the trust is often the same person who answers the website form at 9 PM. That is not a weakness. A small firm can be more personal, more local and quicker to answer than a large one. The trick is to spend your limited time on the few things that bring in clients, and to stop doing the things that only look busy.",
 'quick_answer': "Small law firm marketing works best when you focus on a few channels and do them well. For an estate planning firm, that usually means keeping referral sources warm, making sure your Google Business Profile is complete and gathering reviews, building a clear website with a page for each service such as wills, trusts and probate, publishing helpful answers to the questions families ask, and tracking where every new client came from. Start with what you already have, such as past clients and professional contacts, then add search. Pick one or two goals, set aside a fixed weekly time block, and review the results every month before adding anything new.",
 'takeaways': [
  ['Do Fewer Things Better.', 'Two or three channels done well beat ten done halfway.'],
  ['Referrals Come First.', 'Past clients and advisors are a small firm\'s strongest source.'],
  ['Google Is the Second Door.', 'Many families check you online even after a referral.'],
  ['Your Profile and Reviews Matter.', 'A complete Google Business Profile and steady reviews build trust.'],
  ['Answer Real Questions.', 'Plain answers about wills, trusts and probate bring the right people.'],
  ['Track Every New Client.', 'Ask how they found you, so you know what to keep doing.'],
 ],
 'sections': [
  {'h2': 'What Is Small Law Firm Marketing?',
   'answer': 'It is how a solo or small firm gets found, trusted and chosen, using the limited time and budget it actually has.',
   'paras': [
    "Marketing for a small firm covers everything that leads a new client to your door: referrals, your website, your Google listing, reviews, the talks you give at the library, and the follow-up emails you send to past clients. The difference from a large firm is not the list of options. It is how few of them you can do at once.",
    "Estate planning has a few features that shape the plan. Clients often take their time before acting. They may be prompted by a life event, such as a new grandchild, a diagnosis or the death of a parent. Many are older, and many are helped by an adult son or daughter who does the research online. Your marketing needs to reach both the person signing the documents and the person searching on their behalf.",
    "If you want a longer list of ideas to pick from, our article on [[a:blog/estate-planning-marketing-ideas|estate planning marketing ideas]] has seventeen of them. This article is about choosing, so a busy small firm can focus.",
   ]},
  {'h2': 'Start With the 80/20 Rule',
   'answer': 'In most small firms a few sources bring in most new clients. Find yours, and protect your time for them.',
   'paras': [
    "The 80/20 rule is a rough idea that a small share of your efforts produces most of your results. For a law firm it often means that two or three sources bring in most of the new matters. It is a rule of thumb, not a law, but it is a useful way to look at your own numbers.",
    "Look back at the last year of new estate planning clients. Where did each one come from? A financial advisor, a past client, a Google search, a seminar, a directory? If you do not know, that is the first thing to fix, and we come back to it at the end of this article.",
    "Once you can see the pattern, spend most of your marketing time on the sources that already work, and test one new channel at a time. Small firms that try everything at once usually end up doing nothing well.",
   ]},
  {'h2': 'Referrals: Your Strongest Channel',
   'answer': 'Most small firms get most of their leads from referrals. Keep advisors, past clients and other lawyers in touch with you.',
   'paras': [
    "Clio reports that 59% of solo and small firms report that referrals are their highest source of leads. For estate planning, the referral network is wide: financial advisors, accountants, insurance agents, elder law and family lawyers, bankers and, above all, past clients who tell friends about the peace of mind they got.",
    "Referrals do not need a big budget, but they do need regular contact. Meet one referral partner a month. Send a short, useful update when tax or trust rules change. Thank people when they send a client, within the limits your state bar sets on what you can give in return.",
    "Remember that a referral is rarely the end of the decision. A family that hears your name will usually look you up before calling. That is why search and reviews matter even for firms that get most of their work by word of mouth.",
   ]},
  {'h2': 'Why Google Still Matters When Most Work Comes From Referrals',
   'answer': 'People check you online before they call. A weak or empty listing can lose a client someone already recommended.',
   'paras': [
    "Clio's 2025 Legal Trends Report says that while most people would still look for a referral, more than half would also turn to the internet. For a small estate planning firm, that search is often your second chance to make a first impression.",
    "Start with your Google Business Profile, because it is free and it shows on the map. Google says local results are mainly based on relevance, distance, and popularity, and that businesses with complete and accurate info are more likely to show up in local search results. Fill in every field, choose the right categories, add real photos of your office and team, and list your services in plain words: wills, revocable living trusts, powers of attorney, probate.",
    "Make sure your firm's name, address and phone number match everywhere they appear. Our guide to [[a:blog/local-citations-for-estate-planning-attorneys|local citations for estate planning attorneys]] covers the directories worth claiming.",
   ]},
  {'h2': 'Reviews: Small Effort, Lasting Value',
   'answer': 'Ask every satisfied client for a review, at the right moment, in a way your bar rules allow.',
   'paras': [
    "Reviews help families choose between two firms they have never met. BrightLocal's 2026 consumer survey found that 47% of consumers won’t use a business with fewer than 20 reviews. That is a survey of local businesses in general, not law firms only, but the lesson carries over.",
    "The best time to ask is right after signing, when a client feels relief that the plan is done. Send a short email or text with a direct link to your Google review page. Never pay for reviews or offer anything in return, and do not ask only the happy clients while filtering out the rest.",
    "Reply to reviews politely and without confirming private details. A short thank you is enough. Replies show future clients that you read what people say.",
   ]},
  {'h2': 'A Website That Does Its Job',
   'answer': 'Your site needs one clear page per service, plain answers, real attorney bios and an easy way to book a consultation.',
   'paras': [
    "A small firm does not need a large website. It needs the right pages. That usually means a home page, a page for each main service such as wills, trusts, powers of attorney, probate and trust administration, an about page with real bios and photos, and a contact page that works well on a phone.",
    "Each service page should answer the questions people ask before they call: what it is, who needs it, what the process looks like, how long it takes, and what to bring. Write for the adult child reading on a phone as much as for the parent. Use larger text, clear headings and a phone number that is easy to tap.",
    "Clio's solo and small firm highlights found that solo firms that used e-signatures, online search ads, online schedulers, online intake forms or text messaging reported 48% more client leads and 53% higher revenue. That does not prove those tools caused the growth, but it is a good reason to make booking and paperwork easy online.",
   ]},
  {'h2': 'Content That Answers What Families Ask',
   'answer': 'Write short, clear answers to real questions. One useful article a month is better than four thin ones.',
   'paras': [
    "Families search with plain questions: Do I need a trust or is a will enough? What happens if my mother dies without a will? How much does probate take in our state? Each of those questions can become a page or an article that brings the right person to your site.",
    "Keep your answers direct. Put a short answer near the top, then explain. Mention your state when the law differs. Our article on [[a:blog/estate-planning-keywords|estate planning keywords]] shows how to find the questions worth answering.",
    "This kind of content also helps with AI search. Clio's 2025 report says 28% of consumers were directed by their AI to contact a lawyer. Clear, well organized answers on your own site give AI tools and Google something accurate to draw from when people ask about estate planning near them.",
   ]},
  {'h2': 'Keep Past Clients and Your Community Close',
   'answer': 'An occasional email and a local talk or two keep you in mind for updates, referrals and family members.',
   'paras': [
    "Estate plans need updating after marriages, divorces, births, deaths and moves. A short email two to four times a year reminds clients to check in and gives them something easy to forward to a friend.",
    "Local talks still work for estate planning, especially at libraries, senior centers, churches and employer lunch sessions. Keep them educational, follow your bar's rules on solicitation, and collect email addresses only with permission.",
    "If you serve many older clients, our article on [[a:blog/marketing-to-seniors-for-estate-planning-attorneys|marketing to seniors]] covers how older adults and their families look for help.",
   ]},
  {'h2': 'Paid Ads: Use Them Carefully',
   'answer': 'Ads can bring calls quickly, but they cost money every month. Small firms should test them small and track them closely.',
   'paras': [
    "Search ads can put your firm at the top of Google the day you start. They can be useful for a new firm or a new office. They also stop the moment you stop paying, and estate planning clicks are not free.",
    "If you try ads, start with a small budget, a few tightly matched searches and one landing page per service. Check every week which searches you paid for and whether any led to a consultation. Our comparison of [[a:blog/seo-vs-ppc-for-estate-planning-attorneys|SEO vs PPC for estate planning attorneys]] explains when each makes more sense.",
   ]},
  {'h2': 'A Simple Weekly Marketing Routine',
   'answer': 'Block two or three hours a week. Spend them on the same few jobs, every week, and review results monthly.',
   'paras': [
    "Here is a routine many small firms can keep. Each week, ask every new signed client for a review, contact one referral source, and answer any new reviews. Each month, publish or update one helpful page, post one update on your Google Business Profile, and send a short email to past clients if it is due.",
    "Once a month, look at the numbers: new consultations, where each came from, how many signed, and which pages and searches brought visitors. Our article on [[a:blog/how-to-get-estate-planning-clients|how to get estate planning clients]] covers the search side in more detail.",
    "If even three hours a week is too much, that is when outside help can make sense. A good agency can take over the search and content work while you keep the referral relationships that only you can build.",
   ]},
  {'h2': 'Track Where Every Client Comes From',
   'answer': 'Ask every caller how they found you, and write it down. It costs nothing and tells you where to spend next year.',
   'paras': [
    "The simplest tracking is a question on your intake form or call script: How did you hear about us? Add a dropdown with your main sources and an option for other. Then count the answers each month.",
    "Add free tools on top: Google Business Profile shows calls and direction requests, and website analytics shows which pages people read before they contact you. Together they tell you which work is paying off and which can stop.",
    "When you know where clients come from, small firm marketing gets easier. You stop guessing, you put your hours where they pay off, and you can say no to the next shiny idea without worrying you are missing out.",

    "CaseAuthority is an SEO agency that specializes in law firms. For small estate planning firms, we focus on the search work, such as the Google Business Profile, service pages and helpful content, so the attorneys can keep their time for clients and referral partners.",
    "This article is general marketing information, not legal or ethics advice. Advertising, solicitation and referral rules vary by state and change over time, so check your state bar's rules before you start a new channel. Figures come from the named reports as published at the time of writing. Google and Google Business Profile are trademarks of Google LLC, and Clio and BrightLocal are trademarks of their owners. CaseAuthority is not affiliated with any of these companies. No marketing agency can promise a ranking, a number of calls or a number of new clients.",
   ]},
 ],
 'faq': [
  {'q': 'How Do You Market a Small Law Firm?', 'a': 'Focus on a few channels: referrals, a complete Google Business Profile, reviews, a clear website with one page per service, helpful answers to common questions, and tracking.'},
  {'q': 'What Is the Best Marketing for an Estate Planning Firm?', 'a': 'Usually a mix of referral relationships and local search. Families often hear your name from someone, then check your website, Google listing and reviews before calling.'},
  {'q': 'What Is the 80/20 Rule for Attorneys?', 'a': 'A rule of thumb that a small share of efforts brings most results. In marketing, it means finding the few sources that bring most clients and focusing on them.'},
  {'q': 'How Much Time Should a Small Firm Spend on Marketing?', 'a': 'There is no set number, but a fixed block of two or three hours a week, used on the same few jobs, is more useful than occasional bursts.'},
  {'q': 'Do Small Law Firms Need a Website?', 'a': 'Yes in most cases. Many people look a firm up online even after a referral, and a clear site with service pages helps them decide to call.'},
  {'q': 'Can CaseAuthority Help a Small Estate Planning Firm?', 'a': 'Yes. CaseAuthority is an SEO agency that specializes in law firms and handles search work for small estate planning practices.'},
 ],
 'related': ['estate-planning-marketing', 'estate-planning-attorney-marketing', 'estate-planning-seo-company', 'digital-marketing-for-estate-planning-lawyers'],
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(os.path.join(here, 'estate', P['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', P['slug'])
