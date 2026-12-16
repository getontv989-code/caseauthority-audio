#!/usr/bin/env python3
"""2026-12-16 criminal post: Law Firm SEO Mistakes Criminal Defense Lawyers Make. Keyword approved by Mash 2026-12-16
(Semrush US, trial in Mash's Chrome: law firm marketing mistakes 70/KD0, law firm seo mistakes 40/5).
Mash: niche in the title, keyword first in slug, title, H1 and first sentence.
GEO query fan-out (Google SERP + PAA for law firm seo mistakes 2026-12-16 + Semrush cluster): PAA "What are some common SEO mistakes?", "Does SEO work for law firms?",
one page for every charge, copied city pages (doorways), keyword stuffing and meta keywords, keywords in the Google Business Profile name, ignoring reviews and the profile,
mobile problems, buying links, thin or mass-produced (AI) content, tracking rankings instead of calls, bar rule slips, expecting fast results, changing everything at once.
Nearest live: blog/questions-to-ask-when-hiring-an-seo-company (vetting an agency), blog/how-to-read-a-monthly-seo-report (reporting), PI blog/why-is-my-law-firm-website-not-ranking-on-google (other site, diagnosis).
Facts, all opened 2026-12-16: Google Search Central SEO starter guide; spam policies (doorway abuse, link spam, scaled content abuse); Google Business Profile guidelines (name);
Google Business Profile local ranking help; Google mobile-first indexing. No CaseAuthority prices, no ranking promises."""
import json, os
P = {
 'slug': 'law-firm-seo-mistakes-criminal-defense-lawyers-make',
 'keyword': 'law firm seo mistakes',
 'title': 'Law Firm SEO Mistakes Criminal Defense Lawyers Make',
 'meta': 'Law firm SEO mistakes criminal defense lawyers make, from one page for every charge to copied city pages, bought links and tracking rankings instead of calls.',
 'h1': 'Law Firm SEO Mistakes Criminal Defense Lawyers Make (and How to Fix Them)',
 'nav_label': 'SEO Mistakes',
 'tag': 'SEO Basics',
 'date': '2026-12-16',
 'lead': "Law firm SEO mistakes are rarely dramatic. A criminal defense site does not usually vanish from Google overnight. It slowly loses ground because the DUI page also tries to cover assault, theft and drug charges, because the twelve city pages say the same thing with a different town name, or because the firm's Google Business Profile has not been touched since it was set up. Each of these is easy to miss from the inside and easy to fix once you see it. People facing a charge search fast and often on their phones, so a site that is a little worse than the next firm's tends to lose the call.",
 'quick_answer': "The most common SEO mistakes criminal defense firms make are putting every charge on one page, publishing copied city pages, stuffing keywords into pages or the Google Business Profile name, neglecting the profile and reviews, running a site that works poorly on phones, buying links, publishing thin or mass-produced content, and judging SEO by rankings instead of calls and signed cases. Most of them are fixable without starting over. Give each important charge and location its own genuinely useful page, follow Google's rules for profiles and links, track calls by page, and allow months, not weeks, for changes to show.",
 'takeaways': [
  ['One Charge, One Strong Page.', 'DUI, assault and drug charges are different searches with different worries.'],
  ['Copied City Pages Can Backfire.', 'Google treats near-identical location pages as doorways.'],
  ['Keyword Stuffing Still Hurts.', 'In page text and in your Google Business Profile name.'],
  ['Your Profile Is Half of Local SEO.', 'Reviews, categories and accurate details matter in the map results.'],
  ['Bought Links Are a Risk, Not a Shortcut.', 'Google calls paid links for ranking link spam.'],
  ['Measure Calls, Not Just Rankings.', 'A top position that brings no calls is not a win.'],
 ],
 'sections': [
  {'h2': 'Why SEO Mistakes Cost Defense Firms More',
   'answer': 'People search for a defense lawyer quickly, locally and often on a phone. Small weaknesses in your site or profile send them to the next firm.',
   'paras': [
    "Most criminal defense searches are urgent and local. Someone was arrested last night, a family member got a court date, or a letter arrived from a prosecutor. They search for a lawyer near them, look at a few results and make a call. They do not read ten websites.",
    "That means the gap between being found and being skipped is narrow. A firm that ranks a few places lower, loads a little slower or has a profile with fewer recent reviews can lose most of those calls to a competitor, even if its lawyers are better.",
    "The good news is that most SEO problems on defense sites are basic, not technical secrets. Google's own SEO starter guide says plainly that there are no shortcuts that automatically rank a site first. What works is a clear site, useful pages for the charges you handle, an accurate Google Business Profile, and steady work over time. The mistakes below are the ones that most often stand in the way.",
   ]},
  {'h2': 'Putting Every Charge on One Page',
   'answer': 'A single criminal defense page cannot answer DUI, domestic violence, drug and theft questions well. Each important charge deserves its own page.',
   'paras': [
    "Many defense sites have one practice page called Criminal Defense with a list of charges in bullet points. It feels efficient, but it rarely ranks for the searches that bring cases, such as DUI lawyer in your city or drug possession attorney near me.",
    "Someone charged with a DUI wants to know about license suspension, breath tests and what happens at the first court date. Someone accused of domestic violence is worried about protective orders and contact with family. One page cannot speak directly to both, and Google tends to rank the page that best matches the search.",
    "Build a separate page for each charge you want more of, starting with the ones that make up most of your caseload. Each page should explain the charge in plain words, the common penalties in your state in general terms, what the process looks like locally and how your firm helps. Our guide to [[a:blog/seo-keywords-for-criminal-defense-lawyers|SEO keywords for criminal defense lawyers]] shows how to choose which charges to cover first.",
   ]},
  {'h2': 'Are Copied City Pages a Mistake?',
   'answer': 'Yes, when they are near-identical pages with only the town name changed. Google lists these as doorway pages. Location pages need real local content.',
   'paras': [
    "Defense firms that serve several counties often create a page for each town: DUI lawyer in Town A, DUI lawyer in Town B, and so on. When those pages share the same text with the name swapped, they create a problem.",
    "Google's spam policies describe doorway abuse, and one of the examples is having multiple domain names or pages targeted at specific regions or cities that funnel users to one page. Thin, copied location pages can be treated the same way, and they rarely rank well even when they are not penalized.",
    "A location page is worth building when it has something real to say about that place: the courthouse and how cases move through it, local procedures, the prosecutor's office, how to reach your nearest office, and reviews from clients in that area where they agree to share. If you cannot write something specific about a town, it may be better served by your main page and your Google Business Profile.",
   ]},
  {'h2': 'Stuffing Keywords Into Pages and Your Business Name',
   'answer': 'Repeating phrases unnaturally does not help, and adding keywords to your Google Business Profile name breaks Google\'s rules and can get the profile suspended.',
   'paras': [
    "Keyword stuffing still shows up on law firm sites: paragraphs that repeat best criminal defense lawyer in a city six times, footers with long lists of towns, and hidden blocks of text. Google's starter guide warns that excessively repeating the same words is tiring for users and against its spam policies. It also notes that Google Search doesn't use the keywords meta tag, so filling that tag does nothing.",
    "The business name on your Google Business Profile is a related trap. Some firms change their name to something like Smith Law DUI Lawyer Criminal Defense Attorney to rank higher in the map results. Google's guidelines say your name should reflect your real-world business name, and add that Including unnecessary information in your business name isn't permitted, and could result in the suspension of your Business Profile.",
    "Write for the person who was just charged. Use the words they use, such as DUI, drunk driving or arrested, where they fit naturally. Keep your profile name exactly as it appears on your sign and letterhead.",
   ]},
  {'h2': 'Neglecting Your Google Business Profile and Reviews',
   'answer': 'For local searches, the map results often appear before the regular results. An incomplete profile with few reviews loses calls to firms that keep theirs current.',
   'paras': [
    "For searches like criminal defense lawyer near me, the map results usually sit above the regular website results. Firms that treat their Google Business Profile as a one-time setup tend to fall behind there.",
    "Google says local results are mainly based on relevance, distance and popularity. Relevance comes from complete, accurate information and the right categories. Popularity includes reviews and how well known the firm is. Distance you cannot change, but the other two you can.",
    "Common profile mistakes include the wrong primary category, missing hours, an old phone number, no photos, no response to reviews, and a long gap since the last review. Reviews are harder for defense firms, because many clients do not want their case connected to their name. Ask anyway, explain that they can use initials or a first name, and never offer anything in return. When you reply, never confirm that the reviewer was a client or mention their case. Our guide to [[a:blog/google-business-profile-for-criminal-defense-lawyers|Google Business Profile for criminal defense lawyers]] covers setup and reviews in more detail.",
   ]},
  {'h2': 'Running a Site That Fails on Phones',
   'answer': 'Google ranks your site based on its mobile version, and most urgent defense searches happen on phones. Slow or cramped mobile pages hurt both rankings and calls.',
   'paras': [
    "Google uses the mobile version of a site's content, crawled with the smartphone agent, for indexing and ranking. If your mobile pages hide content, load slowly or are hard to use, that is the version Google judges.",
    "Typical mobile mistakes on defense sites include a phone number that is not tappable, a header that fills half the screen, pop-ups that cover the content, text too small to read without zooming, and large images or videos that slow the page down. Each one makes it harder for someone standing outside a police station to call you.",
    "Test your main pages on an ordinary phone using mobile data, not your office Wi-Fi. If anything is slow or awkward for you, it is worse for someone who is stressed and in a hurry. Hosting quality plays a part too, which we cover in our article on [[a:blog/law-firm-web-hosting-for-criminal-defense-lawyers|law firm web hosting for criminal defense lawyers]].",
   ]},
  {'h2': 'Buying Links or Joining Link Schemes',
   'answer': 'Paying for links to raise rankings breaks Google\'s spam policies. Real links come from local organizations, legal resources and genuine coverage.',
   'paras': [
    "Links from other websites still help pages rank, which is why defense firms receive offers to buy them. Guest posts on unrelated blogs, packages of directory links and sites that sell article placements are all common.",
    "Google's spam policies are direct about this. Link spam includes buying or selling links for ranking purposes, and the first example is Exchanging money for links, or posts that contain links. Sites built only to sell links tend to have little real value, and the risk is that Google ignores those links or takes action against the site.",
    "Better links for a defense firm come from real activity: local bar associations and legal aid groups, speaking at community events or law schools, quotes in local news about criminal justice topics, and useful resources that other sites want to cite, such as a clear guide to your county's court process. These take longer to earn, but they also tend to last.",
   ]},
  {'h2': 'Publishing Thin or Mass-Produced Content',
   'answer': 'Dozens of short, generic posts written for search engines rarely help. Fewer, more useful pages that answer real client questions usually do better.',
   'paras': [
    "Some firms publish a large number of short blog posts on generic topics, written quickly or produced by AI tools with little review. The idea is that more pages mean more rankings. In practice, those pages often get little traffic and can make the whole site look lower quality.",
    "Google's spam policies describe scaled content abuse: Scaled content abuse is when many pages are generated for the primary purpose of manipulating search rankings and not helping users. Google does not ban AI-assisted writing, but content made mainly to fill the site, however it was produced, is the problem.",
    "For a defense firm, useful content answers the questions clients and families actually ask: what happens after a first DUI arrest in your state, how bail works in your county, whether a charge can be sealed later. Written or reviewed by a lawyer, kept accurate and updated when the law changes, a small library of these pages can do more than a hundred thin posts.",
   ]},
  {'h2': 'Judging SEO by Rankings Instead of Calls',
   'answer': 'Rankings are a means, not the goal. Track calls, forms and signed cases by page and by source, or you cannot tell what SEO is worth to you.',
   'paras': [
    "A common reporting mistake is celebrating a top-three ranking for a phrase that brings few calls, while the pages that do bring cases get no attention. Rankings move every day, vary by location and device, and do not pay the bills.",
    "What matters for a defense firm is how many people called or filled in a form, which pages they came from, and how many became paying clients. Call tracking, form tracking in Google Analytics and a simple record in your intake system of where each case came from will answer that. Our article on [[a:blog/call-tracking-for-criminal-defense-lawyers|call tracking for criminal defense lawyers]] explains how to set it up without breaking your local listings.",
    "If you work with an agency, ask for reports that show calls, forms and cases alongside rankings and traffic. Our guide on [[a:blog/how-to-read-a-monthly-seo-report|how to read a monthly SEO report]] explains what to look for.",
   ]},
  {'h2': 'What Marketing Mistakes Hurt SEO Too?',
   'answer': 'Bar rule slips, ownership gaps and inconsistent details across the web all weaken a firm\'s search presence over time.',
   'paras': [
    "Some mistakes start in marketing but end up hurting SEO. Claims like specialist or expert can break your state's advertising rules unless you hold the certification your state requires. Case results posted without the disclaimers your bar expects can create problems you then have to remove. Review replies that confirm a person was a client can raise confidentiality issues.",
    "Ownership is another quiet problem. If a former vendor still controls your domain, hosting, Google Business Profile or Search Console, you can lose access or history when the relationship ends. The firm should own those accounts and add vendors as users.",
    "Finally, inconsistent details hurt. Different phone numbers, old addresses after a move and outdated attorney names across directories make it harder for Google and for people to trust the information. A yearly check of your main listings is a small job that prevents a lot of confusion.",
   ]},
  {'h2': 'Expecting Results in Weeks and Changing Everything at Once',
   'answer': 'SEO changes can take months to show. Redesigning, moving hosts and rewriting URLs in one go makes it hard to see what helped or hurt.',
   'paras': [
    "Google's starter guide says some changes might take effect in a few hours, others could take several months, and suggests waiting a few weeks before judging whether a change helped. Firms that expect new pages to bring calls within days often give up just before the work starts paying off.",
    "The opposite mistake is changing everything together: a new design, new URLs, a new host and new content in the same month. If calls drop afterward, nobody can tell why. Make big changes in stages, keep URLs the same where you can, and redirect any that must change.",
    "Patience does not mean waiting blindly. Check Search Console for errors, watch calls by page and look for early signs, such as new searches your pages appear for, while the bigger results build.",
   ]},
  {'h2': 'How to Check Your Own Site for These Mistakes',
   'answer': 'Review your charge pages, location pages, profile, mobile experience, links and tracking. Most issues are visible in an afternoon.',
   'paras': [
    "You do not need special tools to spot most of these problems. Set aside an afternoon and go through this list.",
    "Do your most important charges each have their own page with real information? Are your city pages specific to each place, or copies? Does any page repeat the same phrase unnaturally? Is your Google Business Profile name exactly your real firm name, with the right category, hours and a recent review? Do your pages load quickly and work well on a phone? Have you ever paid for links or joined a link package? Are calls and forms tracked by page? Does the firm own its domain, hosting, profile and Search Console?",
    "If you find several issues, start with the ones closest to calls: the profile, the mobile experience and the pages for your main charges.",
    "CaseAuthority is an SEO agency that specializes in law firms, including criminal defense firms. Our audits look for these mistakes and rank the fixes by how likely they are to bring more calls.",
    "This article is general marketing information, not legal or ethics advice. Lawyer advertising rules, including rules on specialist claims, case results and reviews, vary by state, so check your state bar's rules. Google and Google Business Profile are trademarks of Google LLC. CaseAuthority is not affiliated with Google. No firm or agency can promise a ranking, a number of calls or a result.",
   ]},
 ],
 'faq': [
  {'q': 'What Are the Most Common Law Firm SEO Mistakes?', 'a': 'Putting every practice area on one page, copied city pages, keyword stuffing, a neglected Google Business Profile, poor mobile pages, bought links, thin content and judging SEO by rankings instead of calls.'},
  {'q': 'Does SEO Work for Criminal Defense Lawyers?', 'a': 'It can, because many people facing a charge search for a local lawyer online. Results depend on your market, your competitors and the quality of your pages and profile, and take months to build.'},
  {'q': 'Are City Pages Bad for SEO?', 'a': 'Not if each one has real local content, such as the courthouse, local procedures and how to reach your office. Near-identical pages with only the town name changed can be treated as doorway pages.'},
  {'q': 'Can I Add Keywords to My Google Business Profile Name?', 'a': 'No. Google says your name should match your real-world business name, and adding unnecessary information can lead to the profile being suspended.'},
  {'q': 'Is It Safe to Buy Links for a Law Firm Website?', 'a': 'No. Google treats buying links for ranking purposes as link spam. Earn links through local organizations, legal resources, speaking and genuine news coverage instead.'},
  {'q': 'How Long Does It Take to Fix SEO Mistakes?', 'a': 'Some fixes show within weeks, others take months. Google says changes can take anywhere from a few hours to several months to be reflected in search.'},
  {'q': 'Can CaseAuthority Find SEO Mistakes on Our Site?', 'a': 'Yes. CaseAuthority is an SEO agency that specializes in law firms, and our audits check defense firm sites for these common mistakes and prioritize the fixes.'},
 ],
 'related': ['criminal-defense-law-firm-seo', 'local-seo-for-criminal-defense-lawyers', 'seo-for-criminal-lawyers', 'criminal-defense-marketing-agency'],
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(os.path.join(here, 'criminal', P['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', P['slug'])
