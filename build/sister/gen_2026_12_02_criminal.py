#!/usr/bin/env python3
"""2026-12-02 criminal post: Criminal Defense Leads (SEO-centric, Mash 2026-12-02 "make em seo centric"). Semrush web UI (US, bulk) 2026-12-02: criminal defense leads 110 KD27 ($83 CPC), dui attorney leads 70 KD12, dui lawyer leads 70 KD15, dui leads 40 KD8, criminal law leads 20, criminal lawyer leads 20, criminal leads 20 (~350).
Nearest live page: dui-lawyer-seo (SEO, not leads); no leads page on the criminal site. Facts used (sources_patch): ABA Model Rules 7.2, 7.3, Google local ranking, Search Console performance report, Clio 2024 Legal Trends Report (secret shopper). No pricing.
Rewritten 2026-12-02 to Mash's brief: lead-source comparison outline with table ({{table:...}} marker, rendered by extras_patch.py), Clio figures, "From our audits" box (SR-03, anonymised)."""
import json, os
P = {
 'slug': 'criminal-defense-leads',
 'keyword': 'criminal defense leads',
 'title': 'Criminal Defense Leads: Buy Them or Earn Them With SEO',
 'meta': 'Where criminal defense and DUI leads come from, what to check before buying them, and how SEO earns exclusive leads that call your firm first.',
 'h1': 'Criminal Defense Leads: Buying DUI and Criminal Leads vs Earning Them With SEO',
 'nav_label': 'Criminal Defense Leads',
 'tag': 'Client Growth',
 'date': '2026-12-02',
 'lead': "After an arrest, people do not wait. A family member searches for a lawyer from the car outside the jail. Someone charged with a DUI starts calling firms the morning after their release. Many criminal defense lawyers want a steady supply of leads: people who need a defense lawyer and are ready to talk now. Some firms buy those leads. Others earn them through Google. Underneath every decision about lead sources is one choice: rent leads from someone else, or own them by being the firm people find on their own.",
 'quick_answer': "Criminal defense leads are people charged with a crime, or their families, who are looking for a lawyer. Firms get them in two main ways: buying them from lead vendors or ad networks, or earning them through their own website, Google Business Profile, reviews and referrals. Bought leads can add volume fast, but they are often shared with other firms, arrive after the person has already called someone else and stop the day you stop paying. Earned leads from SEO come to your firm first, from people who found your pages and chose to call you. Most defense firms do best by building SEO for their main charges and cities, answering every call fast and tracking which source produces signed clients, not just phone calls.",
 'takeaways': [
  ['Answer Every Lead.', "In Clio's 2024 secret-shopper study, 48% of law firms could not be reached by phone."],
  ['Bought Leads Are Often Shared.', 'Many vendors sell the same person to more than one firm.'],
  ['Check the Rules First.', 'Bar rules limit paying for referrals and contacting people directly.'],
  ['SEO Leads Call You First.', 'People who find your page chose your firm before they dial.'],
  ['Build Pages for Each Charge.', 'DUI, drug and assault searches each need their own page.'],
  ['Track Signed Clients.', 'Judge every lead source by retained cases, not by call count.'],
 ],
 'sections': [
  {'h2': 'What a Criminal Defense Lead Is, and Why Defense Leads Go Cold Faster',
   'answer': 'A lead is anyone facing charges, or a family member, who contacts a firm and may hire it soon. Defense leads cool off in hours, not weeks.',
   'paras': [
    "A criminal defense lead is any contact from someone who might hire your firm: a phone call, a web form, a chat, a text or a referral. Some leads are strong, such as a person with a court date next week who wants to talk today. Others are weak, such as someone researching a friend's case with no plan to hire anyone.",
    "Defense leads cool off faster than leads in most other practice areas because of time pressure. Arrests happen at night and on weekends, bail and first appearances come quickly and people are scared. A family deciding on a will can take weeks. A family whose son is in a holding cell tonight will keep calling until they reach someone who can help.",
    "That is why the source of a lead matters so much. A lead that reaches your firm directly, from someone who already read your pages and chose you, is worth far more than a lead that was sold to several firms at once and reaches you after the person has already spoken to two other lawyers.",
   ]},
  {'h2': 'Lead Sources Side by Side',
   'answer': 'Search and maps, referrals, directories, paid ads and lead vendors differ in cost, speed, whether the lead is shared and who owns it.',
   'paras': [
    "Many people facing charges start with Google. They search for a DUI lawyer near them, a criminal defense attorney in their county or a question about their charge. Referrals from past clients, other lawyers and people in the community are another major source. Directories, paid ads and lead vendors fill in the rest. The table below compares them on the four things that decide whether a source is worth your money.",
    "{{table:criminal-lead-sources}}",
    "Read the last column carefully. A source you own keeps working when you change vendors, cut a budget or have a slow month. A source someone else owns can change its price or its rules at any time. The firms that grow steadily tend to own most of their lead flow through search, reviews and referrals, and use paid sources to fill gaps rather than to carry the whole practice.",
   ]},
  {'h2': 'Bar Rules on Paying for Leads',
   'answer': 'Paying someone to recommend you is restricted, and so is reaching out to people directly. Check your state version of ABA Model Rules 7.2 and 7.3 before you buy.',
   'paras': [
    "ABA Model Rule 7.2 says a lawyer generally shall not compensate, give or promise anything of value to a person for recommending the lawyer's services, with some exceptions, such as paying the reasonable cost of advertising. A vendor that charges for advertising space is one thing. A vendor that is paid for steering a particular person to your firm can be another.",
    "ABA Model Rule 7.3 limits soliciting clients through live contact, and many states have their own versions of both rules, some stricter than the model. That matters in defense work, where some vendors build lists from arrest records and call or mail people within days. A vendor that does this, or presents itself as a neutral referral service while sending every caller to the firm that pays the most, can create real problems for the lawyer who pays it.",
    "Ask any vendor to explain in writing how it finds people, how it presents itself to them and how it follows your state's rules. This article is general marketing information, not legal or ethics advice, so check your state bar's current rules and opinions before you sign anything.",
   ]},
  {'h2': 'Questions for a Lead Vendor',
   'answer': 'Ask where the leads come from, whether they are exclusive, how fast they arrive, what the contract allows and how you can dispute bad leads.',
   'paras': [
    "Start with the source. Ask exactly how the vendor finds people: its own websites, ads, call centers or partners. Ask whether each lead goes to your firm only or to several firms, and how quickly a lead reaches you after the person makes contact. A lead that sat in a queue overnight is a different product from a live transfer.",
    "Then ask about the contract. Can you pause or cancel without a long commitment? Can you dispute leads that are fake, duplicated or outside your area? Do you get the raw contact details and call recordings? Can you see which charge and which county each lead involves before you pay?",
    "If you do buy leads, start small and track each one through to whether the person hired you. Compare that with what your own website produces over the same months. The true cost per signed client often looks very different from the cost per lead the vendor quotes.",
   ]},
  {'h2': 'How SEO Earns Leads That Belong to the Firm',
   'answer': 'Pages for each charge and each court you serve, plus a strong map listing, put your firm in front of people at the moment they search, and nobody else is sold that lead.',
   'paras': [
    "SEO, or search engine optimization, is the work of making your website and your Google Business Profile show up when people in your area search for a defense lawyer or ask about their charge. When it works, the leads are yours alone. The caller has usually read your page before dialing, so they already know what you do and why they picked you.",
    "People search for their problem, not your firm. Someone arrested for drunk driving searches for a DUI lawyer, or uses the words their state uses, such as DWI or OWI. Someone charged with possession searches for a drug crime lawyer. Each main charge you handle should have its own page that explains the charge, the possible penalties in general terms, the court process and how you help, and each county or city where you regularly appear deserves a page that mentions the courts there. Our guide to [[a:blog/dui-lawyer-seo|DUI lawyer SEO]] covers how to build DUI pages in more detail.",
    "From our audits. On a Florida criminal defense firm's site, the homepage and every practice page, including DUI and violent crimes, shared one page title: the firm's name, with no charge type or city. None of the pages had a meta description or any structured data. On a mobile PageSpeed test, the homepage took 10.2 seconds to show its main content.",
    "The map matters as much as the pages. Google says local results are mainly based on relevance, distance and popularity. A complete profile, with the right primary category, your hours, your services and a link to a strong page on your website, helps with relevance. Honest reviews help with popularity. Past clients may be reluctant to review a defense firm publicly, so make it easy and private: a short, polite request with a direct link, and no pressure.",
    "The trade off is time. SEO takes months to build, while bought leads can start this week. But once your pages rank, they keep producing leads without a fee for each one, and the results build as you add pages, reviews and links. CaseAuthority is an SEO agency that specializes in law firms, and for defense firms this is where we start: one page per charge and court, a complete map listing and the technical basics the firm in our audit was missing.",
   ]},
  {'h2': 'How Fast Should a Defense Firm Answer Its Leads?',
   'answer': 'As fast as you can, at any hour. Arrests happen at night and on weekends, and many firms miss the people who do contact them.',
   'paras': [
    "Answering is a weak spot across the legal industry, not only in defense work. In the secret-shopper study in its 2024 Legal Trends Report, Clio contacted law firms the way a new client would. Only 33% of firms responded to emails, only 40% answered phone calls, and 48% of firms were unreachable by phone even after the chance to call back. Clio's highlights from the report summarize the same findings.",
    "For a defense firm, that gap is an opening. If many firms miss the people who do contact them, a firm that answers every call, form, chat and text has a real edge, whatever it spends on marketing. A person released at 2 AM who reaches a live, calm voice and gets a consultation booked has little reason to keep dialing.",
    "That makes intake part of your marketing. Use a live answering service or intake team trained for legal calls, a callback promise you keep, and chat or text options on your website. Collect contact details and the basics of the situation, but leave the facts of the case for the lawyer, to protect confidentiality. If your Google Business Profile says you answer around the clock, make sure that is true.",
    "Track missed calls and slow responses every week. If your SEO is bringing in calls but intake is losing them, more marketing will not fix the problem. Better answering will.",
   ]},
  {'h2': 'Measuring Cost per Signed Client',
   'answer': 'Divide what each source costs by the clients it actually signs, and compare sources on that number rather than on call volume.',
   'paras': [
    "A lead report that only counts calls can be misleading. A vendor might send many calls that never become clients, while a single well ranked page might send fewer calls that sign at a much higher rate. Track each lead's source, whether it became a consultation and whether it became a paying client, then divide each source's monthly cost by the clients it signed.",
    "For your website, the Search Console Performance report shows which searches your pages appear for and how often people click. Call tracking numbers and form tracking show which pages produced contact. Your case management or intake system shows who hired you. Put those together each month and you can see which pages and which sources are paying off.",
    "Use that data to decide where to invest next. If your DUI pages produce most of your signed clients, build more DUI pages for nearby courts. If a vendor produces calls but few clients, cut it back. Our guide to [[a:blog/how-to-read-a-monthly-seo-report|how to read a monthly SEO report]] explains what to look for in the numbers your agency sends.",
    "Google, Google Business Profile and Google Search Console are trademarks of Google LLC, and Clio is a trademark of its owner. CaseAuthority is not affiliated with either company, and descriptions of their tools and findings are based on what they publish on their own sites. No SEO agency or lead vendor can promise a set number of leads, calls or clients, and no one can guarantee a ranking.",
   ]},
 ],
 'faq': [
  {'q': 'What Counts as a Criminal Defense Lead?', 'a': 'They are people facing criminal charges, or their families, who contact a firm by phone, form, chat or referral because they may hire a defense lawyer.'},
  {'q': 'Are Bought Criminal Defense Leads Worth It?', 'a': 'They can add volume quickly, but they are often shared with other firms and stop when you stop paying. Track signed clients from each vendor before deciding.'},
  {'q': 'Are DUI Leads Different From Other Criminal Leads?', 'a': 'DUI leads are often more time sensitive and more common, so they reward fast answering and strong DUI pages for each city you serve.'},
  {'q': 'Is It Legal to Pay for Criminal Defense Leads?', 'a': 'It depends on your state and how the vendor works. Bar rules limit paying for recommendations and contacting people directly, so check your state rules first.'},
  {'q': 'How Does SEO Get a Defense Firm More Leads?', 'a': 'It ranks your pages for the charges and cities people search for, so they find and call your firm first, without paying for each lead.'},
  {'q': 'Can CaseAuthority Help a Criminal Defense Firm Get More Leads?', 'a': 'Yes. CaseAuthority is an SEO agency that specializes in law firms and builds the pages, local signals and tracking that bring defense firms their own leads.'},
 ],
 'related': ['criminal-defense-law-firm-seo', 'local-seo-for-criminal-defense-lawyers', 'criminal-defense-marketing', 'seo-for-criminal-lawyers'],
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(os.path.join(here, 'criminal', P['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', P['slug'])
