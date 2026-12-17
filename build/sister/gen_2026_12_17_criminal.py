#!/usr/bin/env python3
"""2026-12-17 criminal post: How Long Does SEO Take for Criminal Defense Lawyers? Keyword, H1, slug, title and outline from Mash's brief (17 Dec).
Our research: the 180-day timeline is built from Google primary sources only, all opened 17 Dec 2026: Do you need an SEO (updated 2026-06-05,
which no longer states a timeframe: it says to ask the SEO), SEO starter guide (few hours to several months; wait a few weeks to assess),
Get on Google (a few weeks to notice changes), Ask Google to recrawl (a few days to a few weeks), Business Profile local ranking
(relevance, distance, prominence; reviews and links), Business Profile verification (reviews up to 5 business days; codes within 14 days),
Search Console Performance report and URL Inspection. No results, case studies or client numbers.
GEO query fan-out: ChatGPT (search on, temporary chat, 17 Dec) search_queries read from the response stream for 3 buyer questions; Google PAA
(How long does SEO take for law firms? How long does SEO really take?) and autocomplete (how long does seo take to work / to see results / for a new website); seeds from the brief.
"law firm" kept out of title and slug (the PI flagship owns the general law firm version)."""
import json, os
P = {
 'slug': 'how-long-does-seo-take-for-criminal-defense-lawyers',
 'keyword': 'how long does SEO take for criminal defense lawyers',
 'title': 'How Long Does SEO Take for Criminal Defense Lawyers?',
 'meta': 'How long does SEO take for criminal defense lawyers? A 180-day timeline built from Google\'s own guidance, with what to check each month.',
 'h1': 'How Long Does SEO Take for Criminal Defense Lawyers? The First 180 Days Explained',
 'nav_label': 'How Long SEO Takes',
 'tag': 'SEO Basics',
 'date': '2026-12-17',
 'lead': "How long does SEO take for criminal defense lawyers is the first question most firm owners ask, and the honest answer is that nobody can give you a date. Google's own guidance does not promise one either. What Google does publish is how long its systems take to notice changes, how local results are chosen and how to check progress. We used only those primary sources to build a realistic plan for the first 180 days, with what should happen in each month and what you can check yourself.",
 'quick_answer': "There is no fixed timeline. Google says some changes take effect in a few hours and others could take several months, and suggests waiting a few weeks before judging any change. For a criminal defense firm, the first month usually goes to tracking, access and fixing problems, months two and three to stronger practice and charge pages and the Google Business Profile, and months four to six to reviews, links and refining what is working. Early signs are impressions and clicks in Search Console. Calls and consultations from search tend to follow, and a fair review point is around six months, judged against where you started.",
 'takeaways': [
  ['Nobody Can Promise a Date.', 'Google tells you to ask any SEO what timeframe they expect.'],
  ['Changes Take Weeks to Show.', 'Google says to wait a few weeks to assess a change.'],
  ['Impressions Come Before Calls.', 'Search Console shows early movement first.'],
  ['Local Results Have Their Own Rules.', 'Relevance, distance and prominence, including reviews.'],
  ['Charge Pages Can Move Sooner.', 'Specific pages often face less competition than broad terms.'],
  ['Review at Six Months.', 'Compare calls and consultations against your starting point.'],
 ],
 'sections': [
  {'h2': 'Is There a Standard Timeline for Criminal Defense SEO?',
   'answer': 'No. Google does not publish one, and it tells firms to ask any SEO what results to expect and in what timeframe.',
   'paras': [
    "Many articles quote a single number of months. We could not find one from Google. Its page on hiring an SEO, last updated in June 2026, does not give a timeframe. Instead it lists questions to ask, including What kind of results do you expect to see, and in what timeframe?",
    "The same page is just as clear about promises. It says no one can guarantee a #1 ranking on Google. If an agency gives you a date for page one, that is a reason to ask more questions, not a reason to sign.",
    "What Google does describe is how long its systems take to react. In its SEO starter guide it says some changes might take effect in a few hours, others could take several months, and that you likely want to wait a few weeks to assess whether a change helped. That is the most honest starting point for any timeline: weeks to see a single change, months to see a pattern.",
   ]},
  {'h2': 'The First 180 Days at a Glance',
   'answer': 'Month one sets up tracking and fixes problems, months two and three build pages and the local profile, and months four to six add reviews and links and refine what works.',
   'paras': [
    "The table below is a working plan, not a promise. Each step is based on what Google says about crawling, indexing and local results. The checks are things you can look at yourself in Google Search Console and your Google Business Profile, or ask your agency to show you.",
    "{{table:criminal-seo-180-days}}",
    "Every firm starts from a different place. A site that is already indexed, with a verified profile and good reviews, can move faster than a brand new domain. The order of the work still holds for most firms: measure, fix, build, then grow.",
   ]},
  {'h2': 'Days 1 to 30: Access, Tracking and Fixing What Blocks Google',
   'answer': 'Get Search Console, analytics, call tracking and the Google Business Profile in your name, then find and fix anything that stops pages from being crawled or indexed.',
   'paras': [
    "The first month is mostly invisible, and that is normal. Before anything can be measured, the firm needs Google Search Console verified, analytics recording calls and forms, and call tracking that shows which page a caller came from. Without those, you will never know what the later months produced.",
    "The Google Business Profile needs to be verified and accurate. Google says verification reviews take up to 5 business days, and that most mailed codes arrive within 14 days. If your profile is not verified yet, start that on day one.",
    "Then check what Google can see. Search Console's URL Inspection tool shows whether a page is indexed and lets you request indexing for a page you have changed. Fixing indexing problems, broken pages and slow mobile pages in month one means the content you add later has a fair chance to be found.",
   ]},
  {'h2': 'Days 31 to 90: Practice Pages, Charge Pages and the Local Profile',
   'answer': 'Build or improve the pages people search for, such as DUI, drug charges and assault in your city, and complete the Google Business Profile.',
   'paras': [
    "People rarely search for criminal defense lawyer and nothing else. They search for their situation: a DUI arrest, a drug possession charge, a domestic violence accusation, an expungement. Each of those deserves its own clear page that explains the charge, the local process and how your firm helps. Our guide to [[a:blog/dui-lawyer-seo|DUI lawyer SEO]] shows how that works for drunk driving cases.",
    "Do not expect these pages to rank the day they go live. Google says it can take a few weeks for Google to notice a new site, or any changes in your existing site, and that crawling can take anywhere from a few days to a few weeks. Pages published in month two often start to show impressions in month three.",
    "In the same months, complete the Google Business Profile: correct categories, hours, services and photos. Google's local ranking help page says businesses with complete and accurate info are more likely to show up in local search results. For a criminal defense firm, the map results often sit right at the top of searches like DUI lawyer near me.",
   ]},
  {'h2': 'Days 91 to 180: Reviews, Links and Refining What Works',
   'answer': 'Grow reviews and earn local mentions and links, then use Search Console data to improve the pages that are getting impressions but few clicks.',
   'paras': [
    "By month four, the foundation should be in place. The work shifts to the signals that take longer to build. Google says local results are mainly based on relevance, distance, and popularity, and that prominence is also based on info like how many websites link to your business and how many reviews you have. Neither reviews nor links appear overnight.",
    "Reviews need a steady, ethical process for asking clients after a matter closes. Links usually come from real local activity: bar association pages, community involvement, local news, legal directories and other sites that mention your firm.",
    "Search Console becomes your main guide here. Its Performance report shows click and impression data for your site in Google Search results. Pages with plenty of impressions and few clicks often need a clearer title or a better answer to the search. Pages with no impressions at all may need more work or a different focus.",
   ]},
  {'h2': 'When Do Impressions, Calls and Signed Cases Usually Show?',
   'answer': 'Impressions usually move first, then clicks, then calls and forms, then signed cases. Each step tends to lag the one before it.',
   'paras': [
    "Progress shows up in a predictable order. First, Search Console shows more impressions as Google starts to show your pages for more searches. Then clicks rise as pages climb or get better titles. Calls and form fills follow clicks, and signed cases follow consultations.",
    "Because each step lags the one before, the first months can show rising impressions while calls look flat. That is not proof that SEO is failing. It is the pattern you would expect while pages are still climbing.",
    "Google Business Profile has its own numbers. The profile's performance view shows calls, website clicks and direction requests from the profile. For many criminal defense firms, profile calls are among the first real leads to move, because the map results sit so high on local searches.",
    "Signed cases are the number that matters most, and they need your intake records. Our guide on [[a:blog/how-to-read-a-monthly-seo-report|how to read a monthly SEO report]] explains how to connect the agency's numbers to the cases you sign.",
   ]},
  {'h2': 'Is SEO Faster for Criminal Defense Than Other Practice Areas?',
   'answer': 'It can be, for specific charge and city searches, because they are narrow and local. Broad terms in big cities are usually slower.',
   'paras': [
    "We found no Google data that compares practice areas, so be wary of anyone who quotes a precise difference. What we can say comes from how local search works.",
    "Criminal defense searches are often local and specific. Someone charged with a DUI in one county is looking for a lawyer near that court, and Google says distance is one of the main factors in local results. A firm close to the courthouse with a strong profile and a clear DUI page competes with a smaller group of firms than a statewide personal injury practice chasing car accident searches.",
    "The other side is competition. In a large city, dozens of firms target the same DUI and criminal defense lawyer searches, and the strongest of them have years of reviews and links. In that market, broad terms can take much longer than six months. Specific pages, such as a particular charge in a particular suburb, are often where the earliest wins come from.",
   ]},
  {'h2': 'What Speeds SEO Up for a Criminal Defense Firm?',
   'answer': 'A verified, complete Google Business Profile, clear pages for each charge you handle, a fast mobile site, steady reviews and an existing domain with some history.',
   'paras': [
    "A complete and verified profile helps from the first weeks, because it feeds the map results that dominate local criminal defense searches.",
    "Specific charge pages help because each one can match a real search. A page that clearly explains DUI penalties, the license process and the local court gives Google something precise to show for precise searches.",
    "A fast mobile site helps because many people search on a phone, often soon after something has happened. Steady reviews help because Google names reviews as part of prominence. And an older domain with a clean history usually reacts faster than a brand new one, because Google already crawls and trusts it to some degree.",
   ]},
  {'h2': 'What Slows It Down?',
   'answer': 'A new domain, technical problems that block indexing, thin or duplicate pages, a crowded local market and an unverified or inaccurate profile.',
   'paras': [
    "A new domain starts with no history, so Google needs time to find, crawl and trust it. Moving to a new domain without proper redirects can throw away the history the old site had built.",
    "Technical problems slow everything: pages blocked from indexing, slow mobile load times or a site Google struggles to crawl. Thin pages slow things too. Ten near-identical city pages that each say the same thing about DUI defense give Google little reason to rank any of them.",
    "A crowded local market is the factor you cannot change. If many strong firms already rank for your city, expect broad searches to take longer, and put early effort into specific charges, nearby suburbs and the profile.",
   ]},
  {'h2': 'How to Measure Progress Month by Month',
   'answer': 'Track impressions and clicks in Search Console, calls and direction requests from the profile, calls and forms by page, and consultations and signed cases by source.',
   'paras': [
    "Write down your starting numbers before the work begins: Search Console impressions and clicks, profile calls, website calls and forms, consultations and signed cases from search. Without a baseline, month six is impossible to judge.",
    "Each month, look at the same numbers in the same way. Search Console's Performance report shows clicks, impressions, average click-through rate and average position. Compare the same date ranges, and remember that criminal defense demand can move with weekends and holidays.",
    "Use the checklist column in the table above as your monthly review. If the agency's report does not include those numbers, ask for them. Our [[a:seo-for-criminal-lawyers|SEO for criminal lawyers]] page explains how we report on calls and consultations, not just rankings.",
   ]},
  {'h2': 'When Should You Worry That SEO Is Not Working?',
   'answer': 'If key pages are still not indexed after the first couple of months, if impressions are flat by month four, or if calls are flat at six months with no clear reason.',
   'paras': [
    "Some warning signs are early. If your main practice and charge pages are still not indexed after the first couple of months, something is wrong with the site or the work. URL Inspection will usually show why.",
    "Others take longer. If Search Console impressions are flat by month four, despite new pages and profile work, the pages may be targeting the wrong searches or may not be strong enough to compete. Ask what the agency has changed in response.",
    "At six months, look at calls and consultations from search and maps against your baseline. Flat numbers do not always mean failure in a very competitive city, but you should get a clear explanation and a plan, not a list of rankings for searches nobody uses.",
    "CaseAuthority is an SEO agency that specializes in law firms, including criminal defense firms. Our free audit shows what is blocking your site and profile now, so the first 180 days start from a clear picture.",
   ]},
  {'h2': 'A Note on the Timeline',
   'answer': 'The 180-day plan is built from Google\'s published guidance as read on 17 December 2026. It is a planning guide, not a forecast of results for any firm.',
   'paras': [
    "We did not use client results, case studies or surveys to build this timeline. Every timing in it comes from a Google page linked in this article. Your own timeline depends on your site, your city, your competition and the work done.",
    "This article is general marketing information, not legal advice. Google is a trademark of Google LLC. No firm or agency can promise a ranking, a timeframe or a result.",
   ]},
 ],
 'faq': [
  {'q': 'How Long Does SEO Take for Criminal Defense Lawyers?', 'a': 'There is no fixed answer. Google says some changes take hours and others several months, and suggests waiting a few weeks to judge a change. Plan for a six month review against your starting numbers.'},
  {'q': 'What Should Happen in the First 30 Days of SEO?', 'a': 'Access and tracking, Google Business Profile verification and fixing anything that blocks Google from crawling and indexing your pages.'},
  {'q': 'When Will My Firm Get Calls From SEO?', 'a': 'Calls usually follow impressions and clicks. Profile calls can move early. Many firms judge website calls and consultations from search at around six months.'},
  {'q': 'Does a DUI Page Rank Faster Than a General Criminal Defense Page?', 'a': 'Often, because it matches a narrower search with fewer competing pages. Broad terms in big cities usually take longer.'},
  {'q': 'Can an SEO Agency Guarantee Page One in 90 Days?', 'a': 'No. Google says no one can guarantee a #1 ranking on Google, and suggests asking any SEO what results to expect and in what timeframe.'},
  {'q': 'How Do I Check Whether Google Has Indexed My New Pages?', 'a': 'Use the URL Inspection tool in Google Search Console. It shows whether a page is indexed and lets you request indexing after you change it.'},
 ],
 'related': ['seo-for-criminal-lawyers', 'local-seo-for-criminal-defense-lawyers', 'criminal-defense-law-firm-seo', 'criminal-law-seo'],
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(os.path.join(here, 'criminal', P['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', P['slug'])
