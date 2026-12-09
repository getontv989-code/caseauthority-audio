#!/usr/bin/env python3
"""2026-12-09 criminal post: Law Firm Marketing Statistics (criminal defense angle). Keyword picked by Mash 2026-12-09: "law firm marketing statistics" 180/mo KD28-30. Goal: a dated, sourced stats page that AI answers can cite. Keyword first in slug, title, H1 and first sentence (Mash). Mash: no AI slop, no hallucinations, simple; every stat from a source that was opened.
GEO query fan-out (Google SERP 2026-12-09 + AI answers): how people find a lawyer, online search vs referrals, reviews, AI use by consumers, AI use by firms, zero-click / AI summaries, mobile, search demand and click costs for criminal terms, what firms should do with the numbers.
Nearest live: blog/how-to-get-criminal-defense-clients, blog/criminal-defense-leads, blog/seo-keywords-for-criminal-defense-lawyers (keywords, not stats). No live page is a statistics page.
Every figure below was read on its source page on 2026-12-09: Clio 2025 Legal Trends Report (read online), Clio 2025 solo and small firm highlights, BrightLocal Local Consumer Review Survey 2026, Pew Research 2025 AI summaries study, Pew Research Americans and AI 2026, Pew mobile fact sheet 2026, FBI UCR Summary of Reported Crimes in the Nation 2025 (released Aug 2026), Aggarwal et al. GEO paper. Search volumes and CPCs: Semrush Keyword Overview bulk, US database, read in the CaseAuthority Semrush account 2026-12-09 (estimates). americanbar.org was offline (ABA outage since 2026-11-24), so no ABA figures."""
import json, os
P = {
 'slug': 'law-firm-marketing-statistics',
 'keyword': 'law firm marketing statistics',
 'title': 'Law Firm Marketing Statistics for Criminal Defense (2026)',
 'meta': 'Law firm marketing statistics for criminal defense lawyers in 2026: how people find lawyers, reviews, AI search, mobile and what DUI searches cost.',
 'h1': 'Law Firm Marketing Statistics for 2026: What Criminal Defense Lawyers Should Know',
 'nav_label': 'Marketing Statistics',
 'tag': 'Marketing Data',
 'date': '2026-12-09',
 'lead': "Law firm marketing statistics are easy to find and hard to trust. Many lists repeat the same numbers for years, often without a date or a working source. This page is different in one simple way: every figure below comes from a named source that we opened and read in December 2026, and each one carries its date. We picked the numbers that matter most to criminal defense firms, from how people look for a lawyer to how often they click when an AI answer appears, and we added a short note on what each one means for a defense practice.",
 'quick_answer': "Key law firm marketing statistics for 2026: Clio's 2025 Legal Trends Report says more than half of people would turn to the internet to find a lawyer, and more than half of consumers have or would consider using AI for legal questions. BrightLocal's 2026 survey found 97% of consumers read reviews for local businesses. Pew Research found Google users clicked a result in 8% of visits when an AI summary appeared, versus 15% without one, and that about half of U.S. adults now use AI chatbots. In Semrush data for December 2026, dui lawyer has an estimated 450,000 US searches a month. Referrals still lead for small firms: 59% name them as their top source of leads.",
 'takeaways': [
  ['People Search Online Too.', 'More than half would turn to the internet to find a lawyer (Clio, 2025).'],
  ['Reviews Are Read.', '97% of consumers read reviews for local businesses (BrightLocal, 2026).'],
  ['AI Is Now Part of the Search.', 'About half of U.S. adults use AI chatbots (Pew, 2026).'],
  ['AI Summaries Cut Clicks.', '8% of visits clicked a link with a summary, 15% without (Pew, 2025).'],
  ['Demand Is Large.', 'dui lawyer: about 450,000 US searches a month (Semrush, Dec 2026).'],
  ['Referrals Still Lead.', '59% of solo and small firms rank referrals first (Clio, 2025).'],
 ],
 'sections': [
  {'h2': 'How We Chose and Checked These Numbers',
   'answer': 'Each figure was read on its original source page in December 2026. We give the year, the source and a link for each one.',
   'paras': [
    "Many marketing statistics pages copy each other. A figure from 2019 gets repeated in 2026 without anyone checking it. To avoid that, we only used sources we could open and read, and we quote their numbers as they wrote them.",
    "Some of these studies cover all local businesses or all legal clients, not criminal defense alone. Where that is the case, we say so. Search volume and cost per click figures come from Semrush, a keyword research tool, for the US in December 2026. Those are estimates, and they change from month to month.",
    "We left out figures we could not verify. The American Bar Association website was offline when we checked, so this page does not include ABA survey figures.",
   ]},
  {'h2': 'How People Find a Lawyer in 2026',
   'answer': 'Referrals still matter most, but the internet sits right next to them, and most recent hirers found the process easy.',
   'paras': [
    "Clio's 2025 Legal Trends Report found that of those who have hired a lawyer recently, 70% say they had an easy time finding and hiring one, largely thanks to referrals and online searches. Looking ahead, the same report says that while most would still look for a referral, more than half would also turn to the internet.",
    "For a defense firm, this matches what many lawyers see: a family member hears a name from a friend, then searches it. Your website, Google listing and reviews need to back up the referral.",
    "The report also found that 24% said they would be unlikely to rehire the lawyer they last worked with. Repeat business is uncommon in criminal defense anyway, but the people a client tells about you are not. How a client feels at the end of a case shapes your referrals.",
   ]},
  {'h2': 'Referral and Lead Source Statistics for Small Firms',
   'answer': 'Most solo and small firms say referrals bring the most leads. Firms that make contact and paperwork easy online report more leads.',
   'paras': [
    "Clio's 2025 highlights for solo and small firms report that 59% of solo and small firms report that referrals are their highest source of leads. Only 27% of larger firms said the same.",
    "The same highlights found that solo firms using e-signatures, online search ads, online schedulers, online intake forms or text messaging reported 48% more client leads and 53% higher revenue. That is a link, not proof that the tools caused the growth, but it is a useful signal for defense firms where speed matters.",
    "What it means for you: protect your referral sources, and make it easy for anyone who finds you online to reach you, book a time and sign papers without a trip to the office.",
   ]},
  {'h2': 'Online Review Statistics',
   'answer': 'Nearly everyone reads reviews, and many people set a minimum rating or review count before they will call.',
   'paras': [
    "BrightLocal's Local Consumer Review Survey 2026 found that 97% of consumers read reviews for local businesses. In 2026, 41% of consumers always read reviews when browsing for businesses, up from 29% the year before. Trust in reviews sits at 49%.",
    "The survey also found that 31% of consumers will only use a business with 4.5 stars or more, and 47% of consumers won't use a business with fewer than 20 reviews. These are figures for local businesses in general, not law firms only.",
    "Clio's 2025 report notes that online reviews also make up a significant focus for nearly two-thirds of firms compared to last year. For defense firms, reviews are harder to collect, because many clients want privacy. That makes a steady, respectful way of asking even more important. Our article on [[a:blog/how-to-improve-avvo-rating|how to improve your Avvo rating]] covers one directory where reviews show.",
   ]},
  {'h2': 'AI and Legal Search Statistics',
   'answer': 'AI tools are now a normal part of how people look into legal problems, and they sometimes send people to a lawyer and sometimes away.',
   'paras': [
    "Pew Research Center's 2026 survey found that about half of U.S. adults now use AI chatbots, up from a third in 2024. It also found that 44% report using ChatGPT, and about four-in-ten say they use chatbots for information searching.",
    "On legal questions specifically, Clio's 2025 report says more than half of consumers have or would consider using AI to answer their legal questions. It found that 28% of consumers were directed by their AI to contact a lawyer, and that in 12% of cases consumers were convinced by an AI that their legal problems were not worth pursuing.",
    "BrightLocal's 2026 survey adds that 40% of consumers trust AI platforms to provide business recommendations. For a defense firm, that means the way AI tools describe your firm and your practice areas is now part of your marketing. Our guide on [[a:blog/how-to-rank-in-ai-overviews|how to rank in AI Overviews]] covers the practical side.",
   ]},
  {'h2': 'Zero-Click and AI Summary Statistics',
   'answer': 'When Google shows an AI summary, people click fewer links. Being cited inside the answer matters more than it used to.',
   'paras': [
    "Pew Research Center studied real Google searches in 2025 and found that 18% of all the Google searches in its study generated an AI summary. Users who saw an AI summary clicked on a traditional search result link in 8% of all visits, while those who did not see one clicked nearly twice as often, in 15% of visits.",
    "Clicks on the links inside the summary itself were rare, at 1% of visits to pages with a summary. Pew also found that people ended their browsing session on 26% of pages with an AI summary, compared with 16% of pages with only traditional results.",
    "A 2023 research paper that introduced the term generative engine optimization reported that GEO can boost visibility by up to 40% in generative engine responses. That was tested on a research benchmark, not on law firm sites, but it supports writing clear, quotable answers on your practice pages.",
   ]},
  {'h2': 'Mobile Statistics',
   'answer': 'Almost every adult has a smartphone, and urgent legal searches often happen on one.',
   'paras': [
    "Pew Research Center's mobile fact sheet, based on a survey conducted from January to June 2026, reports that about nine-in-ten (91%) U.S. adults own a smartphone.",
    "For criminal defense, the search often starts on a phone, at night, right after an arrest or a call from jail. A page that loads slowly, hides the phone number or needs pinching and zooming can lose that person. Our article on [[a:blog/criminal-defense-attorney-website-design|criminal defense attorney website design]] covers what a defense site needs on mobile.",
   ]},
  {'h2': 'Search Demand for Criminal Defense Lawyers',
   'answer': 'Searches for DUI and criminal defense lawyers run into the hundreds of thousands a month in the US, with very different costs per click.',
   'paras': [
    "The table below shows Semrush estimates for US monthly searches and average cost per click for common criminal defense searches, read on 9 December 2026. Cost per click is what advertisers pay on average for one click in Google Ads.",
    "{{table:criminal-search-demand}}",
    "Two things stand out. First, DUI searches are much larger than most other charge types, and dui lawyer clicks cost more than criminal defense attorney clicks in this data. Second, criminal defense clicks are far cheaper than personal injury clicks: Semrush shows personal injury lawyer at about $102 per click, against about $20 for criminal defense attorney. That gap is one reason defense firms can still compete with ads, but it also means many firms bid on the same searches.",
    "Searches with near me, such as criminal defense attorney near me, show how local these decisions are. Those searches lean on your Google Business Profile and reviews as much as your website. Our list of [[a:blog/seo-keywords-for-criminal-defense-lawyers|SEO keywords for criminal defense lawyers]] goes deeper on which searches to target.",
   ]},
  {'h2': 'Arrest Statistics That Shape Demand',
   'answer': 'Arrests drive demand for defense lawyers. FBI data for 2025 counts hundreds of thousands of arrests for violent and property crimes alone.',
   'paras': [
    "The FBI's Summary of Reported Crimes in the Nation 2025, released in August 2026, reports that in 2025 law enforcement agencies made an estimated 413,991 arrests for violent crime offenses and an estimated 868,330 arrests for property crime offenses.",
    "Those two groups are only part of the picture. They do not include arrests for driving under the influence, drug offenses and many other charges that make up much of a defense practice. Treat them as a floor, not a total.",
    "Demand also varies by place. Arrest patterns, local enforcement and court practices differ by state and county, so national figures are a starting point. Your own intake data tells you more about your market.",
   ]},
  {'h2': 'What Criminal Defense Firms Should Do With These Numbers',
   'answer': 'Make sure the people who search, read reviews and ask AI tools can find accurate, reassuring information about your firm, fast.',
   'paras': [
    "Put the statistics together and a simple picture appears. People still ask friends, but they also search, read reviews and, more and more, ask AI tools. When an AI answer appears, fewer of them click. Many of them are on a phone, often in a hurry.",
    "That points to a short list. Keep your Google Business Profile complete and your reviews coming. Build a clear page for each charge you handle, with a direct answer at the top. Make your phone number easy to tap and your forms short. Check how AI tools describe your firm, and fix the sources they draw on. Track where every new client came from, so you know which of these numbers holds true in your market.",
    "If you want a fuller plan, our guide on [[a:blog/how-to-get-criminal-defense-clients|how to get criminal defense clients]] walks through it.",
   ]},
  {'h2': 'Using These Statistics Responsibly',
   'answer': 'Quote the source and the year, and do not present general consumer figures as law firm results.',
   'paras': [
    "If you cite any of these figures in your own marketing or in a presentation, name the source and the year, and link to the original page. Do not turn a survey of local businesses into a claim about law firms, and do not use any figure to promise outcomes to clients.",
    "We will update this page as new editions of these studies are published. If a source changes its numbers, the source is right and this page is out of date.",
    "CaseAuthority is an SEO agency that specializes in law firms. For criminal defense firms, our work focuses on the search, review and local visibility that these numbers point to.",
    "This article is general marketing information, not legal or ethics advice. Lawyer advertising rules vary by state. Figures come from the named sources as published at the time of writing, and Semrush figures are estimates that change over time. Google and Google Ads are trademarks of Google LLC, ChatGPT is a trademark of OpenAI, and Clio, BrightLocal, Semrush and Avvo are trademarks of their owners. CaseAuthority is not affiliated with any of these companies. No agency can promise a ranking, a number of calls or a number of new clients.",
   ]},
 ],
 'faq': [
  {'q': 'What Percentage of People Look for a Lawyer Online?', 'a': 'Clio\'s 2025 Legal Trends Report says more than half would turn to the internet to find a lawyer, while most would still look for a referral.'},
  {'q': 'How Important Are Reviews for Law Firms?', 'a': 'They matter to most buyers. BrightLocal\'s 2026 survey found 97% of consumers read reviews for local businesses and 47% won\'t use a business with fewer than 20 reviews.'},
  {'q': 'Do People Use AI to Find a Lawyer?', 'a': 'Many do. Clio\'s 2025 report says more than half of consumers have or would consider using AI for legal questions, and 28% were directed by AI to contact a lawyer.'},
  {'q': 'How Many People Search for a DUI Lawyer?', 'a': 'Semrush estimates about 450,000 US searches a month for dui lawyer and 18,100 for dui lawyer near me, as of December 2026.'},
  {'q': 'What Is the Top Source of Leads for Small Law Firms?', 'a': 'Referrals. Clio reports 59% of solo and small firms say referrals are their highest source of leads.'},
  {'q': 'Do AI Overviews Reduce Clicks to Law Firm Websites?', 'a': 'Pew found Google users clicked a result in 8% of visits when an AI summary appeared, versus 15% without one, across all kinds of searches.'},
  {'q': 'Can CaseAuthority Help a Defense Firm Act on These Numbers?', 'a': 'Yes. CaseAuthority is an SEO agency that specializes in law firms, including criminal defense search, reviews and local visibility.'},
 ],
 'related': ['criminal-defense-marketing', 'criminal-defense-law-firm-seo', 'local-seo-for-criminal-defense-lawyers', 'digital-marketing-for-criminal-defense-attorneys'],
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(os.path.join(here, 'criminal', P['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', P['slug'])
