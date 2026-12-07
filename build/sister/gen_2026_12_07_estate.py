#!/usr/bin/env python3
"""2026-12-07 estate post: Local Citations for Estate Planning Attorneys. Semrush web UI (US, bulk) 2026-12-07: how to build local citations for law firm seo 50 KD7, law firm directories 50 KD54, lawyer citations 20, attorney citations 10, local citations for law firms 10 (~140; legal directories 320 KD53 mixed intent, not counted). Mash approved 2026-12-07.
GEO query fan-out (Google AI Mode 2026-12-07): what a citation is (exact firm name, address format, local phone, website), legal directories (Avvo, Justia, FindLaw, Martindale-Hubbell, Lawyers.com, Nolo, Super Lawyers), state and local bar and chamber listings, core profiles (Google Business Profile, Apple Business Connect, Bing Places, Yelp), data aggregators, niche estate citations (elder care, senior living, financial and wealth groups), audit existing listings first, complete every field, avoid low-quality bulk submissions, moved offices, multiple locations.
Nearest live: blog/link-building-for-law-firms (editorial links, no citation content), blog/martindale-av-rating (one directory). The estate site has no local SEO page, so nothing competes.
Facts used (sources_patch): Google local ranking help (relevance, distance, prominence), Google Business Profile guidelines (name), Apple Business, Whitespark Local Search Ranking Factors 2026 (citation signals), ABA Model Rule 7.2. No prices."""
import json, os
P = {
 'slug': 'local-citations-for-estate-planning-attorneys',
 'keyword': 'local citations for estate planning attorneys',
 'title': 'Local Citations for Estate Planning Attorneys: A Simple Guide',
 'meta': 'How estate planning attorneys build and clean up local citations: which directories matter, keeping your name, address and phone consistent, and what to skip.',
 'h1': 'Local Citations for Estate Planning Attorneys: Get Your Firm Listed Right Everywhere Clients Look',
 'nav_label': 'Local Citations',
 'tag': 'Local SEO',
 'date': '2026-12-07',
 'lead': "A daughter is helping her father find an estate planning lawyer near his home. She searches, sees three firms on the map, and opens the first one. The listing says the office is on Main Street. A directory page says it moved to Oak Avenue two years ago. The phone number on the bar association site is disconnected. She does not know which is right, so she calls the next firm instead. Each of those listings is a citation: a mention of your firm's name, address and phone number somewhere on the web. When they agree, they help people and search engines trust that your firm is real, local and easy to reach. When they do not, they quietly cost you calls.",
 'quick_answer': "Local citations are online mentions of your estate planning firm's name, address and phone number, usually on directories and business listings such as Google Business Profile, Apple Maps, Bing Places, Yelp, legal directories and your state and local bar. They help search engines confirm where your firm is and help families find you in more places. Build them by first choosing one exact version of your name, address and phone, then auditing and fixing the listings you already have, then claiming the core profiles and a short list of trusted legal and local directories. Complete every field, add estate planning and probate as services where allowed, and avoid cheap bulk submission services. Update every listing when you move or change your number.",
 'takeaways': [
  ['A Citation Is a Mention.', 'Your firm name, address and phone, listed on another site.'],
  ['Consistency Beats Volume.', 'One correct, matching set of details everywhere matters most.'],
  ['Fix Before You Add.', 'Audit old and wrong listings before building new ones.'],
  ['Start With the Core.', 'Google, Apple, Bing, Yelp, legal directories and your bar.'],
  ['Go Local and Relevant.', 'Chambers, senior groups and professional partners fit estate firms.'],
  ['Skip the Bulk Blasts.', 'Hundreds of low-quality listings rarely help and are hard to fix.'],
 ],
 'sections': [
  {'h2': 'What Is a Local Citation?',
   'answer': 'A citation is any online mention of your firm\'s name, address and phone number, often shortened to NAP. Some sit in directories, others in articles or local websites.',
   'paras': [
    "The most common citations are structured listings: profiles on business directories, maps apps and legal directories, where your details sit in set fields. Others are unstructured, such as a mention of your firm and address in a local news story, a community event page or a partner's website.",
    "For an estate planning firm, citations do two jobs. They are places where people can find you, which matters because many families check more than one source before calling about a will, a trust or a parent's estate. They also give search engines more evidence about where your firm is and what it does, which supports how you show up in local results.",
    "Citations are different from links, although a listing can include a link to your website. Earning links from other websites is its own subject, which we cover in our guide to [[a:blog/link-building-for-law-firms|link building for law firms]]. Citations are mostly about accuracy and presence: being listed correctly in the places that matter.",
   ]},
  {'h2': 'Why Citations Matter for Estate Planning Firms',
   'answer': 'They support your map rankings, help families confirm you are real and current, and keep wrong details from sending callers elsewhere.',
   'paras': [
    "Google says local results are mainly based on relevance, distance and popularity, and it explains that prominence means how well-known a business is, a factor also based on info like how many websites link to your business and how many reviews you have. Consistent listings across trusted sites are part of that wider picture of a firm.",
    "Industry surveys point the same way. Whitespark's Local Search Ranking Factors study groups citation signals as \"Location data, NAP consistency, citation volume, etc.\" and lists factors such as the quality and authority of structured citations among those it asks local search experts to rank. No single listing will move you to the top of the map, but a messy listing history can hold a firm back.",
    "Estate planning clients are also cautious. Older adults and their families often look a firm up in several places before trusting it with family finances. A firm that appears with the same details, photos and hours on Google, Apple Maps, the bar directory and a respected legal directory looks established. A firm with conflicting addresses looks careless, or worse.",
   ]},
  {'h2': 'Choose One Exact Name, Address and Phone',
   'answer': 'Before building or fixing anything, write down the single version of your firm details that will appear everywhere.',
   'paras': [
    "Start with your name. Google's guidelines say Your name should reflect your business's real-world name, as used consistently on your storefront, website, stationery, and as known to customers. Do not add keywords such as best estate planning lawyer to the name. Use the same form everywhere, for example deciding once whether to include LLP or PLLC and sticking to it.",
    "Next, the address. Pick one format, including suite numbers, and use it consistently. If you meet clients at a shared office or by appointment only, follow each platform's rules on how that should be listed rather than inventing an address. Then the phone: use a local number that rings at the office as the main number on every listing.",
    "Write these details, plus your website address, opening hours, short description and main services, into a simple document. Everyone who updates a listing, inside the firm or at an agency, should copy from that document rather than typing from memory.",
   ]},
  {'h2': 'Audit and Fix the Listings You Already Have',
   'answer': 'Most firms already have citations, some created automatically. Find them and correct them before adding new ones.',
   'paras': [
    "Search for your firm name, your old firm names, your phone numbers and your addresses, past and present. Note every listing you find, what it says and whether you control it. Pay particular attention to old offices, former partners' names and numbers from a previous phone system.",
    "Then work through the list. Claim the listings you can claim and correct them. Ask directories you cannot edit to update or remove outdated entries. Mark duplicates for removal, because two listings for one office split your reviews and confuse people. Keep a spreadsheet of each listing, its login, the date it was fixed and who has access.",
    "This clean up step is often where the real gains are, especially for firms that have moved, merged or changed names. It is slower than creating new profiles, but adding fresh listings while old wrong ones stay live only adds to the confusion.",
   ]},
  {'h2': 'The Core Listings Every Estate Firm Needs',
   'answer': 'Start with the major maps and business platforms, then the leading legal directories and your bar association.',
   'paras': [
    "Your Google Business Profile comes first, since it drives the map results on Google. Next come the other maps that phones and voice assistants use. Apple invites businesses to claim your location on Maps so millions of customers can connect with your business, which matters because many older clients use an iPhone or iPad. Add Bing Places and Yelp as well, since their data feeds other services.",
    "Then the legal directories. Common ones include Avvo, Justia, FindLaw, Martindale-Hubbell, Lawyers.com, Nolo and Super Lawyers. Each has different free and paid options. Claim the free profiles first, complete them fully and list estate planning, trusts, probate, elder law or guardianship as practice areas where they apply. Our article on [[a:blog/martindale-av-rating|the Martindale AV rating]] explains one of these directories in more detail.",
    "Finally, your state bar's lawyer directory and any local bar association listing. These are trusted sources that families sometimes use to check that a lawyer is licensed, so make sure your details there are current.",
   ]},
  {'h2': 'Local and Niche Citations That Fit Estate Planning',
   'answer': 'Look for listings where your clients and referral partners already spend time: local business groups, senior resources and professional networks.',
   'paras': [
    "Local citations include your chamber of commerce, local business associations, community foundations and the directories of groups you belong to. These often come with a real local link and show that the firm is part of the community.",
    "Estate planning has its own niche sources. Think of senior centers and aging resource directories, local estate planning councils that bring together lawyers, financial advisors, accountants and trust officers, and professional groups for elder law or special needs planning. A listing with a group whose members refer clients to you is worth more than dozens of generic directories.",
    "Be careful with paid listings and referral arrangements. ABA Model Rule 7.2 says a lawyer shall not compensate, give or promise anything of value to a person for recommending the lawyer's services, with limited exceptions such as paying the reasonable costs of advertising. Paying for a directory listing is usually treated as advertising, but check your state rules, especially for anything sold as a referral service.",
   ]},
  {'h2': 'Complete Every Field and Keep It Current',
   'answer': 'A full profile with services, hours, photos and a clear description helps more than a bare name and phone number.',
   'paras': [
    "On each listing, fill in the categories, services, practice areas, hours, website, photos, attorney names and a short description written for families. Use the plain words people search for, such as wills, living trusts, power of attorney and probate, rather than only legal terms. Where a directory allows a link to a specific page, point it to the most relevant page on your site.",
    "Keep the details current. Holiday hours, a new attorney, a new office or a new phone system should be updated across your listings, starting with Google, Apple and the legal directories. Set a reminder to check your main listings every few months, because some directories accept suggested edits from the public.",
   ]},
  {'h2': 'Moving Offices or Opening a Second Location',
   'answer': 'A move is the most common reason citations go wrong. Plan the update before the move, not after.',
   'paras': [
    "When you move, update your Google Business Profile address first, following Google's process, then your website, then Apple Maps, Bing, Yelp and the legal directories, then everything else on your list. Keep the same phone number if you can, because it is a strong link between old and new listings.",
    "A second office should have its own listings only if it is a real, staffed location that meets each platform's rules. Each office gets its own address and phone, and its own page on your website with matching details. Do not create listings for virtual offices or addresses where you do not meet clients, which can lead to suspensions and wasted work.",
   ]},
  {'h2': 'What to Avoid When Building Citations',
   'answer': 'Avoid bulk submission blasts, keyword stuffed names, fake addresses and listings you cannot control.',
   'paras': [
    "Services that promise hundreds of listings for a small fee usually create low-quality profiles on sites nobody visits. Many are hard to edit later, and when your details change, you are left with hundreds of wrong mentions. A smaller set of accurate, complete, trusted listings tends to be worth far more.",
    "Do not add keywords or city names to your firm name, list a mailbox or virtual office as a physical location, or create several listings for one office. These shortcuts can break platform rules and can lead to listings being removed or a profile being suspended.",
    "Keep control of your accounts. Use a firm email address for every listing, store logins securely and make sure the firm, not a single employee or vendor, owns them. If you work with an agency, ask for a list of every listing they create or edit.",
   ]},
  {'h2': 'How Long Citations Take and How to Measure Them',
   'answer': 'Corrections can take weeks to show across the web. Measure the results through your map visibility, profile actions and calls over the following months.',
   'paras': [
    "Some changes appear within days, while others take weeks as directories and data providers refresh. Do not expect an instant jump in rankings. Citations are a foundation that supports your Google Business Profile, reviews and website content, rather than a quick win on their own.",
    "Track what matters: how often your firm appears in the map for searches such as estate planning attorney near me, calls and direction requests from your profile, and how new clients say they found you. If those improve after a clean up, the work is paying off. Our guide to [[a:blog/how-to-get-estate-planning-clients|how to get estate planning clients]] shows how local listings fit with the rest of your marketing.",
    "CaseAuthority is an SEO agency that specializes in law firms. For estate planning firms, we audit existing listings, fix outdated and duplicate citations, and build a focused set of trusted local and legal listings that match the firm's details exactly.",
    "This article is general marketing information, not legal or ethics advice, and advertising rules vary by state and change over time. Google and Google Business Profile are trademarks of Google LLC, Apple Maps is a trademark of Apple Inc., and Bing is a trademark of Microsoft Corporation. Avvo, Justia, FindLaw, Martindale-Hubbell, Lawyers.com, Nolo, Super Lawyers, Yelp and Whitespark are trademarks of their owners. CaseAuthority is not affiliated with any of these companies, and descriptions of their services are based on what they publish on their own sites. No SEO agency can promise a ranking, a number of calls or a number of new clients.",
   ]},
 ],
 'faq': [
  {'q': 'What Are Local Citations for a Law Firm?', 'a': 'Online mentions of your firm name, address and phone number, usually on directories, maps apps, legal directories and bar listings.'},
  {'q': 'Do Citations Still Matter for Local SEO?', 'a': 'They still help, mainly through accuracy and consistency. They support your Google Business Profile and reviews rather than replacing them.'},
  {'q': 'Which Directories Should an Estate Planning Attorney Use?', 'a': 'Start with Google Business Profile, Apple Maps, Bing Places and Yelp, then legal directories such as Avvo, Justia and FindLaw, your state and local bar, and trusted local groups.'},
  {'q': 'How Many Citations Does a Law Firm Need?', 'a': 'There is no set number. A focused set of accurate, complete listings on trusted sites is usually worth more than hundreds of low-quality ones.'},
  {'q': 'What Should I Do About Wrong Listings After a Move?', 'a': 'Update Google first, then your website, the main maps and legal directories, and ask other sites to correct or remove old entries. Keep the same phone number if you can.'},
  {'q': 'Can CaseAuthority Clean Up Our Citations?', 'a': 'Yes. CaseAuthority is an SEO agency that specializes in law firms and can audit, fix and build local citations for estate planning firms.'},
 ],
 'related': ['estate-planning-seo-company', 'estate-planning-marketing', 'digital-marketing-for-estate-planning-lawyers', 'probate-law-firm-seo'],
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(os.path.join(here, 'estate', P['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', P['slug'])
