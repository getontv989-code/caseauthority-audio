#!/usr/bin/env python3
"""2026-12-15 divorce post: Child Custody Lawyer Marketing for family law firms. Replaces the first pick (attorney bio), which the cannibalization re-check
found overlaps blog/website-content-for-divorce-attorneys (H2 "What Should an Attorney Bio Page Say?"). Mash's go 2026-12-15 covers the swap via the coordinator.
Semrush US (trial in Mash's Chrome 2026-12-15): child custody lawyer seo 20, child custody attorney marketing 10. GSC: "custody attorney marketing detroit" and
"child custody attorney marketing" already show impressions on /detroit, /family-law-marketing and /family-law-marketing-agency at positions 42-88 (no page targets custody).
Keyword first in slug, title, H1 and first sentence; title names the niche.
GEO query fan-out (Google SERP for child custody lawyer marketing 2026-12-15 + Semrush cluster): how custody firms get clients, which custody searches matter
(custody, modification, relocation, grandparent visitation, emergency custody, out of state), custody practice pages, parents searching in secret, safety and
domestic violence, reviews and confidentiality, Google Business Profile, Google Ads by matter type, referrals (therapists, mediators, schools), intake, measuring.
Nearest live: blog/divorce-mediation-marketing (same sub-practice format, different practice), family-law-seo, family-law-marketing (service pages), blog/website-content-for-divorce-attorneys (practice pages in general).
Facts, opened 2026-12-15: Census P60-269 Custodial Mothers and Fathers (over one-quarter of children under 21), LII Wex child custody, LII Wex best interests of the child,
Child Welfare Information Gateway Determining the Best Interests of the Child; catalog: Google local ranking help, Google reviews help, National DV Hotline."""
import json, os
P = {
 'slug': 'child-custody-lawyer-marketing',
 'keyword': 'child custody lawyer marketing',
 'title': 'Child Custody Lawyer Marketing for Family Law Firms',
 'meta': 'Child custody lawyer marketing for family law firms: the custody searches parents use, the pages to build, local SEO, reviews, referrals and intake that protects families.',
 'h1': 'Child Custody Lawyer Marketing: How Family Law Firms Reach Parents Through Search',
 'nav_label': 'Custody Marketing',
 'tag': 'Practice Growth and SEO',
 'date': '2026-12-15',
 'lead': "Child custody lawyer marketing reaches people at one of the hardest points in their lives. A parent searching about custody is usually worried, often short on money, sometimes afraid, and almost always focused on one thing: their children. The firms that win these clients online are not the loudest ones. They are the ones whose pages answer a scared parent's real questions in plain words, for their state and their county, and make it easy to talk to someone who understands.",
 'quick_answer': "Child custody lawyer marketing works best when it is built around the specific custody questions parents search: initial custody, modifications, relocation, emergency orders, grandparent rights and out of state cases. Give each type you handle its own page, written for your state and county courts. Keep your Google Business Profile strong, because many parents search locally. Build referral relationships with therapists, mediators and other lawyers. Protect privacy and safety everywhere, from your site to your intake. Measure consultations and signed cases from each page, not just visits.",
 'takeaways': [
  ['Custody Is Several Searches, Not One.', 'Modification, relocation and emergency custody are separate needs.'],
  ['Write for Your State and County.', 'Custody rules and courts vary, and parents want local answers.'],
  ['Safety Comes First.', 'Some parents are searching in secret or are in danger.'],
  ['Local Search Does Heavy Lifting.', 'Parents look for help nearby and check reviews first.'],
  ['Referral Partners Matter.', 'Therapists, mediators and other lawyers meet these parents early.'],
  ['Track Consultations by Custody Type.', 'Know which pages bring the cases you want.'],
 ],
 'sections': [
  {'h2': 'Why Custody Clients Need Their Own Marketing',
   'answer': 'Custody cases arise inside divorces and outside them, and parents search differently from people focused on property or support. A general divorce page rarely answers their questions.',
   'paras': [
    "Custody is not a small niche. According to the U.S. Census Bureau, over one-quarter of all children under 21 years of age have one of their parents living outside of their household. Many of those families will need a custody order, a change to an order, or help enforcing one at some point.",
    "Child custody issues most often arise in divorce and separation proceedings, but plenty of custody work happens years after a divorce, or between parents who were never married. Those parents do not search for a divorce lawyer. They search for help with custody, visitation, moving with a child or changing a parenting plan.",
    "That is why a single family law page, or a divorce page with a custody paragraph, tends to miss them. Parents want to see that a firm handles their exact situation, in their state, and that it understands what is at stake.",
   ]},
  {'h2': 'The Custody Searches That Bring Clients',
   'answer': 'Parents search by situation: custody during divorce, modification, relocation, emergency custody, grandparent visitation, unmarried parents and cases across state lines.',
   'paras': [
    "Think about custody searches as a list of situations rather than one keyword. Each situation has its own questions, its own urgency and its own type of client.",
    "Initial custody during a divorce or separation. Modifying an existing order after a change in circumstances. Relocation, when one parent wants to move with the child. Emergency or temporary custody when a child may be at risk. Grandparent and third party visitation. Custody for unmarried parents, often linked to establishing paternity. Cases involving two states, where questions about which court decides come first. Enforcement, when the other parent does not follow the order.",
    "Not every firm takes all of these, and that is fine. Build pages for the ones you want more of, and leave the rest. A firm that wants relocation and high-conflict cases should say so clearly, rather than writing one page that tries to cover everything.",
    "Use the words parents use. Most people search for custody, visitation and parenting time, not legal terms like conservatorship or allocation of parental responsibilities, even in states that use those terms. Use the plain phrase in headings and explain the formal term in the text.",
   ]},
  {'h2': 'Custody Practice Pages That Rank and Reassure',
   'answer': 'One page per custody situation you handle, each explaining how your state decides, what the process looks like in your county and what the parent should do now.',
   'paras': [
    "A strong custody page answers the questions a parent has in the first conversation. How does the court decide? What will happen next? How long will it take? What can I do now to help my case? What will it cost, at least in general terms?",
    "Start with the legal standard. The best interests of the child is a court doctrine used in custody proceedings, and every state defines the factors differently. Child Welfare Information Gateway publishes summaries of each state's best interests laws, which is a useful starting point when you write. Explain your state's factors in plain language and link to the statute or court site.",
    "Then make it local. Name the courts where you file, explain whether your county requires parenting classes or mediation before a hearing, and describe how temporary orders usually work there. That detail helps parents, and it helps search engines connect your page to local searches.",
    "Keep the tone steady and honest. Avoid promising results or suggesting that one parent always wins. Parents are reading closely for signs that you will tell them the truth.",
   ]},
  {'h2': 'Writing for Parents in Crisis, Including Those Searching in Secret',
   'answer': 'Some parents are afraid of the other parent or are searching on a shared device. Make safety resources easy to find and give them discreet ways to reach you.',
   'paras': [
    "Custody searches often involve fear. A parent may be worried about a child's safety, or about their own. Some are searching on a phone or computer the other parent can see.",
    "A few simple steps help. Put a short safety note on custody pages that points to the National Domestic Violence Hotline for anyone in danger. Add a quick exit button that takes visitors to a neutral site. Let people choose how they want to be contacted and when, and say clearly that you will not leave detailed voicemails unless they ask you to.",
    "These steps are not marketing tricks. They are part of serving parents well, and parents notice. A firm that clearly thinks about safety earns trust before the first call.",
   ]},
  {'h2': 'Local SEO and Reviews for Custody Cases',
   'answer': 'Many parents search near me or by county. Keep your Google Business Profile complete, gather honest reviews, and reply without revealing anything about a case.',
   'paras': [
    "Custody is local. Parents want a lawyer who knows their judges, their county's procedures and their local mediators. Google says local results are mainly based on relevance, distance and popularity, so a complete, accurate Google Business Profile matters as much as your website.",
    "List custody among your services, use photos of your real office and team, and keep your hours and phone number current. Make sure the address on your profile matches your website exactly.",
    "Reviews are delicate in custody work. Parents may be happy with your help but not want their name next to a custody case. Ask, but make it easy to say no, and never offer anything in exchange; Google says reviews must reflect a genuine experience. When you reply, thank people without confirming any details of a case, and never argue with a negative review in public. Our guide to [[a:local-seo-for-divorce-lawyers|local SEO for divorce lawyers]] covers the full local setup.",
   ]},
  {'h2': 'Referral Partners Who Meet Custody Clients First',
   'answer': 'Therapists, mediators, parenting coordinators, school counselors and other lawyers often meet parents before a family lawyer does. Make it easy for them to refer.',
   'paras': [
    "Custody clients often arrive through people who are already helping the family. Child therapists and family counselors, mediators, parenting coordinators, guardians ad litem, and lawyers in other practice areas all hear about custody problems early.",
    "Build those relationships the slow way: be helpful, be reachable and keep them informed within the limits of confidentiality. A page on your site written for professionals who refer families, explaining what you handle and how you work with other professionals, gives them something to share.",
    "Referrals and search work together. A parent who gets your name from a counselor will still look you up. If your custody pages are clear and your reviews are solid, that referral turns into a call. Our article on [[a:blog/divorce-mediation-marketing|divorce mediation marketing]] covers working with mediators in more detail.",
   ]},
  {'h2': 'Paid Ads for Custody: Where They Help',
   'answer': 'Ads can fill gaps while your pages grow, especially for urgent searches like emergency custody. Split campaigns by custody type and track each to signed cases.',
   'paras': [
    "Paid search can bring calls quickly, which matters for urgent situations such as emergency custody or a parent who has just been served. It works best when campaigns are split by situation, so an ad for relocation cases sends people to your relocation page rather than to the home page.",
    "Keep ads honest and within your state's advertising rules. Avoid language that promises outcomes or suggests one parent will win. Use negative keywords to filter out searches for free forms or government offices if those are not cases you take.",
    "Ads stop when the budget stops. Use them alongside the pages and local work that keep bringing parents in over time. Our guide to [[a:blog/family-law-ppc|family law PPC]] goes deeper on campaigns.",
   ]},
  {'h2': 'Intake for Custody Calls',
   'answer': 'Answer quickly, ask a few key questions, screen for urgency and safety, and explain the next step clearly. Every call is from a worried parent.',
   'paras': [
    "Custody calls are often urgent and emotional. A good intake process asks a few clear questions: is there an existing order, which county or state, are the children safe right now, and is there a court date coming up.",
    "Safety screening is part of intake. If a parent describes danger, make sure staff know how to respond and when to share emergency resources. Make it simple to book a consultation, and say what the parent should bring, such as any existing orders, school records or messages that matter.",
    "If your firm cannot take the case, say so kindly and point the parent to another option. Parents remember how they were treated, and they talk to other parents.",
   ]},
  {'h2': 'Measuring What Custody Marketing Brings In',
   'answer': 'Track consultations and signed cases by custody type and by source. That shows which pages and partners are worth more time.',
   'paras': [
    "Count the things that lead to cases. Calls and forms from each custody page, consultations booked, and signed matters, broken down by custody type and source. Add a question at intake asking how the parent found you.",
    "Search Console shows which custody searches your pages appear for, and how that changes month to month. If modification searches are growing but relocation is flat, you know where to improve next.",
    "Give it time. Custody pages usually take months to settle into steady positions, and results vary by market. Judge the work on signed cases over a year, not clicks in a month.",
    "CaseAuthority is an SEO agency that specializes in law firms, including family law firms. We help custody and divorce practices build the pages, local presence and tracking that bring in the cases they want.",
    "This article is general marketing information, not legal advice. Custody law, best interests factors and lawyer advertising rules vary by state, so check your state's statutes and bar rules before publishing. Statistics are as published by the U.S. Census Bureau and other sources linked above. Google is a trademark of Google LLC, and CaseAuthority is not affiliated with Google or with any source cited. No firm or agency can promise a number of cases or a result.",
   ]},
 ],
 'faq': [
  {'q': 'How Do Child Custody Lawyers Get Clients?', 'a': 'Through search, local listings and reviews, and referrals from therapists, mediators and other lawyers. Clear custody pages for each situation help all of those channels work.'},
  {'q': 'What Pages Should a Custody Lawyer Have?', 'a': 'One page for each custody situation you handle, such as modification, relocation, emergency custody and grandparent visitation, each written for your state and county.'},
  {'q': 'Should Custody Pages Explain the Best Interests Standard?', 'a': 'Yes. Explain your state\'s best interests factors in plain language and link to the statute or court resource, without giving advice about a specific case.'},
  {'q': 'How Can a Family Law Site Protect Parents Searching in Secret?', 'a': 'Add a quick exit button, a link to the National Domestic Violence Hotline, and contact options that let parents choose how and when you reach them.'},
  {'q': 'Do Google Ads Work for Custody Cases?', 'a': 'They can, especially for urgent searches like emergency custody. Split campaigns by custody type, send each ad to the matching page, and track signed cases.'},
  {'q': 'How Long Does SEO Take for a Custody Practice?', 'a': 'Usually months for new pages to settle into steady positions. It depends on your market, your site and how useful your pages are.'},
  {'q': 'Can CaseAuthority Help a Custody Practice Grow?', 'a': 'CaseAuthority is an SEO agency that specializes in law firms, including family law firms. We work on custody pages, local search and tracking.'},
 ],
 'related': ['family-law-seo', 'family-law-marketing', 'local-seo-for-divorce-lawyers', 'divorce-lawyer-marketing'],
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(os.path.join(here, 'divorce', P['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', P['slug'])
