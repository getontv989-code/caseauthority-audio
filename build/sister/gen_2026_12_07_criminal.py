#!/usr/bin/env python3
"""2026-12-07 criminal post: Call Tracking for Criminal Defense Lawyers (proving which SEO calls become cases). Semrush web UI (US, bulk) 2026-12-07: call tracking for law firms 50 KD1, call tracking for lawyers 40 KD6, law firm marketing attribution 20, how can i track seo results for law firms 20, how to attribute leads to seo efforts law firm 10 (~140). Mash approved 2026-12-07.
GEO query fan-out (Google AI Mode 2026-12-07): urgent lead capture and after-hours calls, emergency call routing, cost per signed case, missed-call recovery, dynamic number insertion, dedicated numbers per channel, keeping NAP consistent on Google Business Profile, call recording consent laws, AI call summaries and transcription, practice management integrations, what an SEO report should show about calls.
Nearest live page: blog/how-to-read-a-monthly-seo-report (mentions calls in passing), blog/what-access-to-give-your-seo-agency (access only). No page covers call tracking itself.
Facts used (sources_patch): Clio 2024 Legal Trends secret shopper (40% answered calls), Google Ads phone call conversion help, Google Analytics key events help, Google Business Profile guidelines (phone), 18 U.S.C. 2511 (Cornell LII), FCC recording guide, attorney-client privilege (Cornell LII). No prices, no vendor names."""
import json, os
P = {
 'slug': 'call-tracking-for-criminal-defense-lawyers',
 'keyword': 'call tracking for criminal defense lawyers',
 'title': 'Call Tracking for Criminal Defense Lawyers: Prove What Works',
 'meta': 'How criminal defense lawyers use call tracking to see which searches, pages and listings bring calls and cases, without breaking privacy or listing rules.',
 'h1': 'Call Tracking for Criminal Defense Lawyers: See Which Searches Turn Into Calls and Cases',
 'nav_label': 'Call Tracking',
 'tag': 'SEO Tactics',
 'date': '2026-12-07',
 'lead': "Most people who need a criminal defense lawyer do not fill in a form. They call. A father calls from the parking lot of the county jail at one in the morning. A nurse calls on her lunch break the day after a DUI stop, because she is worried about her license. Those calls are where a defense firm's cases begin, yet many firms cannot say which of them came from Google, which came from a directory listing and which came from a referral. Without that, every decision about SEO, ads and listings is a guess. Call tracking closes the gap. It shows which search, page or listing led to each call, so you can see what is actually bringing in clients and stop paying for what is not.",
 'quick_answer': "Call tracking for criminal defense lawyers means using different phone numbers, or numbers that change by visitor, to record where each call came from: organic search, Google Business Profile, ads, directories or offline marketing. Good setups show the source of every call, the page the caller saw, the time, whether it was answered and whether it became a consultation and a signed case. For defense firms, the most useful parts are seeing which practice pages bring calls, catching missed calls at night and on weekends, and measuring cost per signed case rather than cost per click. Keep your main number consistent on your Google Business Profile, check your state's consent law before recording calls, and treat recordings as confidential client information.",
 'takeaways': [
  ['Defense Clients Call.', 'After an arrest, people phone a lawyer rather than fill in a form.'],
  ['Every Call Has a Source.', 'Tracking shows whether it came from search, the map, ads or a directory.'],
  ['Missed Calls Are Lost Cases.', 'Tracking exposes the calls nobody answered, often at night.'],
  ['Track to the Signed Case.', 'Calls matter, but signed cases show what a channel is really worth.'],
  ['Protect Your Listing.', 'Keep your main number consistent on Google Business Profile.'],
  ['Recordings Are Sensitive.', 'Check consent laws and treat recordings as confidential.'],
 ],
 'sections': [
  {'h2': 'Why Calls Matter More in Criminal Defense',
   'answer': 'Criminal cases start under pressure, often outside office hours, and most start with a phone call. If you cannot see where those calls come from, you cannot tell what your marketing is doing.',
   'paras': [
    "Someone facing a charge, or a family member trying to help, usually wants to talk to a person straight away. They have questions about bail, the first court date, whether to talk to the police and what happens to their job. Typing those worries into a contact form and waiting feels too slow. So they search, open a page or two and tap the phone number.",
    "That makes the phone the most important conversion on a defense firm's website. A firm can have rising rankings and growing traffic and still not know whether any of it turned into clients. Call tracking connects the search activity you see in reports to the conversations your intake team has every day.",
    "It also shows how well calls are handled. In the secret-shopper study in its 2024 Legal Trends Report, Clio contacted law firms the way a new client would, and found that only 40% answered phone calls. In criminal defense, where people often call several firms in a row, an unanswered call can easily become another firm's client.",
   ]},
  {'h2': 'How Does Call Tracking Work?',
   'answer': 'Different phone numbers are assigned to different sources. When someone calls, the system records which number they dialed, then forwards the call to your office.',
   'paras': [
    "The simplest version uses one tracking number per marketing channel. One number appears on your website for visitors from organic search, another in your ads, another on a directory profile and another on a printed flyer. Every number rings through to the same phone at your office, but the system logs which one was dialed, when and for how long.",
    "Most firms with a website use dynamic number insertion. A short script on your site swaps the phone number shown to each visitor based on how they arrived. Someone who came from a Google search sees one number, someone who clicked an ad sees another, and the tracking system can match the call back to that visit, including the page they were on. Visitors who arrive directly still see your main number.",
    "The call itself still reaches your team in the normal way. Many systems can also play a short whisper message to the person answering, such as DUI page call, so intake knows the context before saying hello. Calls can be routed to an after-hours answering service or a lawyer's mobile phone at night, which matters when arrests happen around the clock.",
   ]},
  {'h2': 'Which Sources Should a Defense Firm Track?',
   'answer': 'Track each channel you spend time or money on separately: organic search, your Google Business Profile, paid ads, legal directories and offline marketing.',
   'paras': [
    "Organic search is usually the largest source for a firm investing in SEO, so split it as finely as your system allows. Knowing that a call came from organic search is useful. Knowing it came from your page about first DUI offenses in a named county is far more useful, because it tells you which pages are worth expanding.",
    "Your Google Business Profile deserves its own view. Many defense calls start in the map results, where someone taps call without ever visiting your website. Google's own profile performance reports show call clicks from your listing, and combining them with your tracking data gives a fuller picture of how much the map brings in.",
    "Ads, directories and offline marketing each get their own numbers too. For Google Ads, Google suggests that you use phone call conversion tracking to help you understand how effectively your ads lead to phone calls from your website. Directory listings, radio spots and jail release flyers can each carry a dedicated number, so you can compare them on the same footing as search.",
   ]},
  {'h2': 'Keep Your Google Business Profile Number Safe',
   'answer': 'Your listing should show a number that rings at your office. Be careful with tracking numbers there, and keep your main number consistent across the web.',
   'paras': [
    "Google's guidelines for representing your business say to provide a phone number that connects to your individual business location, to use a local number where possible, and not to provide numbers that redirect or refer people to other businesses. A tracking number that forwards straight to your own office is not the same as one that sends callers elsewhere, but changes to your listing should still be made with care.",
    "Your firm's name, address and main phone number also appear on directories, bar listings and other sites. Consistent details help search engines and people trust that every listing describes the same firm, so tracking numbers scattered across those listings can work against you. Keep your main local number as the number on your listings and on your contact page, and use tracking numbers mainly on your website, in ads and in campaigns you control.",
    "Before you change any listing, write down the current number and settings so you can switch back if something goes wrong. Our post on [[a:blog/google-business-profile-for-criminal-defense-lawyers|Google Business Profile for criminal defense lawyers]] covers the rest of the listing in detail.",
   ]},
  {'h2': 'From Call to Signed Case',
   'answer': 'A call is not a client. The real value comes from following each call through intake to a consultation and a signed case.',
   'paras': [
    "Call tracking reports can look impressive on their own: hundreds of calls a month, broken down by source and page. But some of those calls are existing clients, wrong numbers, other lawyers, sales calls or people who need a different kind of lawyer. Counting them all as leads makes every channel look better than it is.",
    "Ask intake to mark each new call with a simple outcome: not a case, case we do not take, consultation booked, retained. Many tracking systems let you tag calls or connect to your practice management or intake software, so the outcome sits next to the source. If the tools do not connect, a short weekly export and a spreadsheet still work.",
    "Once outcomes are attached, you can compare channels in a way that means something: calls, consultations and signed cases per source, and what each signed case cost. A directory that sends many calls but few retained clients may be worth less than a single practice page that brings a handful of serious callers each month.",
   ]},
  {'h2': 'What Missed Calls Tell You',
   'answer': 'Call tracking shows every call that rang out, went to voicemail or hung up, so you can see exactly when and where the firm is losing callers.',
   'paras': [
    "Many defense firms are surprised by their first missed call report. Calls cluster on Friday nights, weekends and early mornings after arrests, exactly when the office is closed. Others come in during the day while the front desk is on another line or the lawyer is in court.",
    "Use the pattern to make practical changes: extend live answering into the evening, route after-hours calls to an answering service, set up a quick text back when a call is missed, and agree how fast every missed caller gets a call back. Our article on [[a:blog/answering-services-and-live-chat-for-criminal-defense-lawyers|answering services and live chat for criminal defense lawyers]] covers the options for staffing those hours.",
    "Missed calls also explain SEO results that look strange. A page can bring more calls this month and still produce fewer cases if more of those calls went unanswered. Without call tracking, the marketing would get the blame for an intake problem.",
   ]},
  {'h2': 'Recording Calls, Consent and Confidentiality',
   'answer': 'Recording can help with training and quality, but it carries legal and ethical duties. Check your state law and treat recordings as confidential.',
   'paras': [
    "Federal law allows a call to be recorded where one of the parties to the communication has given prior consent to such interception, but that is not the end of the question. State laws differ, and the FCC notes that recording calls within a state may violate state laws, so check the rules in every state where you take calls. Many firms play a short notice at the start of calls to cover consent.",
    "Calls to a defense firm can include sensitive details about alleged crimes, which may be protected by attorney-client privilege and by your duty of confidentiality. Recordings, transcripts and AI call summaries are client information. Limit who can access them, check where your vendor stores them, set a retention period and make sure your agreement with the vendor covers confidentiality.",
    "Not every firm needs to record at all. Many get most of the benefit from source data and call outcomes alone, without keeping what was said. Decide what you actually need, and talk to your state bar's ethics resources if you are unsure.",
   ]},
  {'h2': 'Setting Up Call Tracking Without Breaking Your SEO',
   'answer': 'Install number swapping on your website carefully, keep your main number visible in the page code, and connect calls to your analytics.',
   'paras': [
    "Dynamic number insertion runs in the visitor's browser, so search engines usually still see the number written into your page. Make sure that number is your main local number, the same one on your Google Business Profile and in your structured data. Then the tracking script swaps it for visitors without changing what search engines read.",
    "Connect the tracking system to Google Analytics so calls appear as conversions. Google describes it this way: a key event is an event that measures an action that is particularly important to the success of your business. A phone call from a practice page is exactly that kind of action. Mark qualified calls, such as calls longer than a minute or calls tagged as new cases, so reports focus on real leads rather than every ring.",
    "Test the setup before you rely on it. Visit your site from a Google search, from an ad and directly, and check that the right number shows each time and that each call appears in the right place. Make sure the script does not slow the page down noticeably on a phone, and keep a simple list of which number belongs to which source.",
   ]},
  {'h2': 'What Your SEO Reports Should Show About Calls',
   'answer': 'Ask for calls, consultations and signed cases by source and by page, not just rankings and traffic.',
   'paras': [
    "A monthly SEO report for a defense firm should include organic calls and map calls alongside rankings and visits, with the pages that produced them. Over time, you should be able to see which practice and location pages bring the most serious callers, and whether new content is adding calls or only traffic.",
    "Use the call data to steer the work. If the DUI page brings steady calls but the domestic violence page brings none, look at its content, its rankings and the searches it appears for. If calls rise but signed cases do not, look at intake before blaming the marketing. Our post on [[a:blog/how-to-read-a-monthly-seo-report|how to read a monthly SEO report]] explains how to read these numbers together.",
    "CaseAuthority is an SEO agency that specializes in law firms, and for criminal defense firms we build reporting around calls and signed cases, so you can see which pages and listings bring in clients rather than just clicks.",
    "This article is general marketing information, not legal or ethics advice, and recording, consent and advertising rules vary by state and change over time. Google, Google Ads, Google Analytics and Google Business Profile are trademarks of Google LLC, and Clio is a trademark of its owner. CaseAuthority is not affiliated with either company, and descriptions of their tools and findings are based on what they publish on their own sites. No SEO agency can promise a ranking, a number of calls or a number of signed cases.",
   ]},
 ],
 'faq': [
  {'q': 'What Is Call Tracking for Lawyers?', 'a': 'A way to see where each phone call to your firm came from, such as organic search, your map listing, ads or a directory, using tracking numbers that forward to your office.'},
  {'q': 'Will Call Tracking Hurt My Local SEO?', 'a': 'Not when set up carefully. Keep your main local number on your Google Business Profile, directories and in your page code, and use number swapping only for website visitors.'},
  {'q': 'Can a Criminal Defense Firm Record Client Calls?', 'a': 'Sometimes, but consent laws vary by state and recordings may hold privileged information. Check your state law, give notice where needed and protect any recordings as confidential.'},
  {'q': 'How Do I Know Which Calls Became Cases?', 'a': 'Have intake tag each new call with an outcome, or connect call tracking to your intake or practice management software, then compare signed cases by source.'},
  {'q': 'Does Call Tracking Work for After-Hours Calls?', 'a': 'Yes. It records every call, including missed ones at night and on weekends, and can route calls to an answering service or a lawyer on call.'},
  {'q': 'Can CaseAuthority Set Up Call Tracking for Our Firm?', 'a': 'Yes. CaseAuthority is an SEO agency that specializes in law firms and can set up call tracking and reporting that ties your search results to calls and signed cases.'},
 ],
 'related': ['criminal-defense-law-firm-seo', 'local-seo-for-criminal-defense-lawyers', 'criminal-defense-marketing', 'criminal-law-seo'],
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(os.path.join(here, 'criminal', P['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', P['slug'])
