#!/usr/bin/env python3
"""2026-12-16 divorce post: Law Firm Awards for Family Lawyers. Keyword approved by Mash 2026-12-16
(Semrush US, trial in Mash's Chrome: lawyer awards 210/KD34, attorney awards 140/25, law firm awards 110/16, legal awards 40/22, best law firm awards 20, family law awards 20).
Mash: niche in the title, keyword first in slug, title, H1 and first sentence. Brands named: trademark/non-affiliation line, only what each company publishes.
GEO query fan-out (Google SERP for law firm awards / lawyer awards 2026-12-16 + Semrush cluster): which awards exist (peer review lists, ratings, local contests, bar honors),
are lawyer awards worth it, pay-to-play awards and how to spot them, do awards help SEO (trust, links, brand searches), bar rules for advertising awards
(no payment, verifiable basis, year, standards), where to show badges, award schema, what clients trust more, earning recognition.
Nearest live: none on divorce. PI blog/is-super-lawyers-legit and estate blog/martindale-av-rating each cover one brand (other sites). divorce blog/google-reviews-for-divorce-lawyers (reviews, linked).
Facts, all opened 2026-12-16: Super Lawyers selection process (web fetch); Best Lawyers methodology; Martindale ratings and reviews (web fetch);
NC State Bar 2018 Formal Ethics Opinion 8; ABA Journal on NJ Committee on Attorney Advertising guidance; schema.org award; Google helpful content (E-E-A-T)."""
import json, os
P = {
 'slug': 'law-firm-awards-for-family-lawyers',
 'keyword': 'law firm awards',
 'title': 'Law Firm Awards for Family Lawyers: Which Ones Help SEO',
 'meta': 'Law firm awards for family lawyers: which recognitions are earned, how to spot pay-to-play awards, what bar rules require and how awards can support SEO.',
 'h1': 'Law Firm Awards for Family Lawyers: Which Badges Build Trust and Help SEO, and Which Are Pay to Play',
 'nav_label': 'Law Firm Awards',
 'tag': 'Reputation',
 'date': '2026-12-16',
 'lead': "Law firm awards arrive in a family lawyer's inbox every few weeks. Some come from organizations that run a real selection process. Others congratulate you on an honor you never applied for and then ask for a fee to receive the plaque. For a divorce or custody practice, the question is not only which awards are legitimate, but which ones actually help a worried parent choose your firm, what your state bar lets you say about them, and whether a badge on your website does anything for your visibility in Google.",
 'quick_answer': "Law firm awards help a family law firm when they come from a credible selection process, are shown honestly and sit where clients make decisions, such as attorney bios and contact pages. Earned recognitions like peer review lists and ratings can add trust, and the listing page can send visitors and searches your way, but a badge alone is unlikely to move rankings. Avoid awards that charge a fee to be selected, and follow your state's advertising rules: many require that the award be verifiable, that you do not pay for it, that you show the year and that you explain the standards behind it.",
 'takeaways': [
  ['Not All Awards Are Equal.', 'Some use peer review and research. Others mainly sell plaques.'],
  ['If You Pay to Win, Walk Away.', 'Many bars do not let lawyers advertise awards they paid for.'],
  ['Show the Year and the Source.', 'Bar rules often require both, plus how the award is decided.'],
  ['Awards Support Trust, Not Rankings Directly.', 'They help people choose you once they find you.'],
  ['Put Badges Where Decisions Happen.', 'Attorney bios and contact areas, not only the footer.'],
  ['Reviews Still Matter More to Most Clients.', 'Parents want to hear from people in their situation.'],
 ],
 'sections': [
  {'h2': 'What Counts as a Law Firm Award?',
   'answer': 'Anything from peer review lists and attorney ratings to local readers\' choice contests and bar association honors. They differ mainly in how winners are chosen.',
   'paras': [
    "The word award covers very different things in the legal world. Some recognitions come from peer review: lawyers rate other lawyers in their area and practice. Some are ratings based on peer surveys. Some are local contests run by newspapers or magazines, decided by reader votes. Bar associations and community groups give honors for service. And some companies create lists mainly to sell membership, plaques and advertising.",
    "For a family law firm, the source matters more than the name. A recognition that involves research and peer input says something about your reputation among other lawyers. A readers' choice award says something about local visibility. A list that anyone can join by paying says very little, and it can create risk under your state's advertising rules.",
    "Before applying for anything or putting a badge on your site, find out who runs it, how winners are chosen, how many lawyers receive it and whether any payment is involved. If those answers are hard to find, that is a warning sign in itself.",
   ]},
  {'h2': 'Recognitions Family Lawyers Often Come Across',
   'answer': 'Peer review lists such as Super Lawyers and Best Lawyers, Martindale-Hubbell ratings, local best-of contests and bar association honors are the most common.',
   'paras': [
    "A few national names appear on many family law websites. Each publishes its own description of how it works, and it is worth reading before you rely on one.",
    "Super Lawyers says it names the top 5% of lawyers in each state, with a separate Rising Stars list for younger lawyers. Its published process combines nominations, independent research and peer evaluation by practice area. It also says a lawyer cannot buy a place on the list and that no purchase is required to be included.",
    "Best Lawyers describes its approach in one line: Recognition by Best Lawyers is based entirely on peer review. Its methodology page adds that the nominator, or number of nominations received, has no effect on a lawyer's recognition, and that candidates are checked for good standing with their bar.",
    "Martindale-Hubbell offers peer review ratings such as AV Preeminent. Its ratings page says a lawyer's ethical standards and legal ability in a specific area of practice is assessed by their peers through an online survey.",
    "Locally, you may see newspaper readers' choice awards, county bar family law section honors and community service awards. These can carry real weight in your area, especially when the selection process is public. Board certification in family law, where your state offers it, is different again: it is a credential, not an award, and states have their own rules about how to describe it.",
   ]},
  {'h2': 'How to Spot a Pay-to-Play Award',
   'answer': 'Unsolicited congratulations, no published method, a fee to accept and very large winner lists are the usual signs.',
   'paras': [
    "Pay-to-play awards tend to follow a pattern. An email arrives saying you have been selected as one of the best family lawyers in your state. There is no clear explanation of who chose you or how. Accepting involves buying a plaque, a membership or a listing package. And when you look at the list, it includes a very large number of lawyers, sometimes far outside the practice area named.",
    "Bars take this seriously. The North Carolina State Bar, in its 2018 Formal Ethics Opinion 8 on advertising inclusion in self-laudatory lists, says that no compensation may be paid by the lawyer, or the lawyer's firm, for the award or accolade. It allows reasonable advertising costs after the award is granted, but not fees that act as a barrier to being included.",
    "A simple test helps. Could you have received this recognition without paying anything? Is the method published? Would a colleague you respect take it seriously? If the answer to any of these is no, the badge is unlikely to help and may cause problems.",
   ]},
  {'h2': 'What Bar Rules Usually Require When You Show an Award',
   'answer': 'Many states require that the award be verifiable, unpaid, shown with its year and explained. Some also require a disclaimer. Check your own state\'s rules.',
   'paras': [
    "Lawyer advertising rules are set state by state, and awards are a common topic in ethics opinions because they compare one lawyer with others. Comparisons can mislead if the basis is not real.",
    "New Jersey's Committee on Attorney Advertising, as reported by the ABA Journal, said lawyers may advertise such awards only when the basis for the comparison can be verified, and that the organization giving the award must have made an adequate inquiry into the lawyer's fitness.",
    "The North Carolina opinion lists further conditions. The advertisement must contain an explanation of the standards for inclusion, must state only that the lawyer was included in the list, and must indicate the year or years in which the lawyer received the award. Where the designation might create unjustified expectations, it adds a disclaimer that similar results are not guaranteed.",
    "Other states have their own versions. The practical habits are the same almost everywhere: name the organization, show the year, link to or summarize how it is decided, do not call yourself the best family lawyer in the state because of a list, and remove badges when they expire.",
   ]},
  {'h2': 'Do Law Firm Awards Help SEO?',
   'answer': 'Indirectly. Awards can add trust, bring visitors from listing pages and encourage searches for your name, but a badge by itself is unlikely to lift rankings.',
   'paras': [
    "It is tempting to think a row of badges will push a family law site up in Google. There is no good reason to expect that from the badges alone. What awards can do is support the things that do matter.",
    "Trust is the first. Google's guidance on helpful content describes experience, expertise, authoritativeness and trustworthiness, and says: Of these aspects, trust is most important. A credible recognition, shown accurately on an attorney bio, is one of many signals that tell visitors, and the people who assess quality for Google, that a real, experienced lawyer stands behind the content.",
    "Visibility is the second. Award sites and lawyer directories often have profile pages that rank for name searches and sometimes for searches like divorce lawyer in a city. A complete profile that links to your website can bring visitors directly, even if that link does little for rankings.",
    "Brand searches are the third. Local coverage of an honor, a bar association announcement or a speaking invitation can lead people to search for your firm by name. Google says local rankings also weigh how well-known a business is, including how many websites link to it and how many reviews it has. None of this replaces strong practice pages, an accurate Google Business Profile and reviews, which do far more work.",
   ]},
  {'h2': 'Where to Put Awards on a Family Law Website',
   'answer': 'On attorney bios first, then near contact forms and calls to action. Keep them current, dated and linked to how they are decided.',
   'paras': [
    "The attorney bio is the natural home for recognitions. A parent reading about the lawyer who might handle their custody case wants to know about experience, training and how other lawyers see them. List each recognition with its year and the organization's name, and link to the organization's description where you can.",
    "A small row of current, credible badges near the contact form or call to action can reassure people at the moment they decide whether to reach out. Keep it modest. A page crowded with logos can look like an advertisement, and family law clients are often wary of feeling sold to.",
    "Avoid badges on every page in the footer, especially expired ones. Check them once a year. An out-of-date award can create advertising problems and makes the site look neglected. Our guide to [[a:blog/website-content-for-divorce-attorneys|website content for divorce attorneys]] covers bios and other pages in more detail.",
   ]},
  {'h2': 'Using Award Schema the Right Way',
   'answer': 'Structured data has an award property for people and organizations. Use it only for real, current recognitions that also appear on the page.',
   'paras': [
    "Schema.org, the shared vocabulary used for structured data, includes an award property described as An award won by or for this item. It can be used on a Person or an Organization, which makes it a fit for attorney bio pages and your firm's main details.",
    "Structured data helps search engines read facts on the page more clearly. It does not create authority that the page does not have, and adding awards to markup that are not visible on the page, or that the lawyer never received, is the kind of mismatch that damages trust.",
    "If your developer or agency adds award markup, make sure it matches exactly what the bio says, including the year, and that someone updates both when a recognition expires.",
   ]},
  {'h2': 'Are Awards Worth the Time for a Family Law Firm?',
   'answer': 'Credible, free-to-earn recognitions usually are. Paid lists rarely are. Weigh time, cost and bar risk against what clients actually look at.',
   'paras': [
    "For many family law firms, the honest answer is that a few credible recognitions are worth having, and the rest are distractions. Peer review lists and ratings that do not require payment cost little beyond the time to keep a profile current. Local honors and bar service recognitions reflect real community involvement.",
    "Paid lists are a different matter. The fee is the obvious cost, but the bigger risk is an advertising rule problem and the impression a dubious badge leaves on a careful reader. Money spent there is usually better spent on a faster website, better practice pages or a steady review process.",
    "Think about the people you serve. A parent facing a custody dispute or someone starting a divorce is trying to judge whether a lawyer understands their situation, will communicate and is affordable. Awards can support that judgment. They rarely make it alone.",
   ]},
  {'h2': 'What Family Law Clients Often Trust More Than Badges',
   'answer': 'Recent reviews from people in similar situations, clear explanations of process and fees, and bios that sound like a real person.',
   'paras': [
    "Badges speak to other lawyers' opinions. Reviews speak to clients' experiences, and for many people choosing a divorce or custody lawyer, that is the more convincing voice. A steady flow of honest reviews on your Google Business Profile tends to matter more than any plaque.",
    "Our guide to [[a:blog/google-reviews-for-divorce-lawyers|Google reviews for divorce lawyers]] covers how to ask for reviews while respecting clients' privacy, which matters more in family law than in most practice areas.",
    "Clear content helps too. Pages that explain how divorce or custody cases move through your local court, what the first meeting looks like and how fees work answer the questions that keep people from calling. Bios that describe how a lawyer works with clients, not just where they went to law school, give awards a context that makes them believable.",
   ]},
  {'h2': 'Earning Recognition That Lasts',
   'answer': 'Bar section work, teaching, writing and community service build the reputation that credible awards reflect, and they create real links and mentions along the way.',
   'paras': [
    "The most durable recognitions follow real reputation. Family lawyers who serve on bar section committees, teach continuing legal education classes, write for bar journals or local publications, volunteer with legal aid clinics or speak to community groups tend to become known among the colleagues who fill in peer review surveys.",
    "The same activities help search. Bar association pages, event listings, articles and local news mentions often link to the lawyer's bio or the firm's site, and those are the kinds of links that are earned rather than bought. They also give you true, specific material for your bio and your content.",
    "A sensible approach is to choose two or three credible recognitions, keep those profiles accurate, spend the rest of the effort on community and professional involvement, and let the recognitions follow.",
    "CaseAuthority is an SEO agency that specializes in law firms, including family law firms. We help firms build attorney bios, practice pages and local profiles that show real experience accurately and support how they appear in Google.",
    "This article is general marketing information, not legal or ethics advice. Lawyer advertising rules on awards, ratings and comparisons vary by state, so check your state bar's rules and opinions before displaying any recognition. Descriptions of award programs are based on what each organization publishes on its own website as of December 2026. Super Lawyers, Best Lawyers, Martindale-Hubbell and AV Preeminent are trademarks of their respective owners, and Google is a trademark of Google LLC. CaseAuthority is not affiliated with, endorsed by or paid by any organization named here. No firm or agency can promise a ranking, an award or a result.",
   ]},
 ],
 'faq': [
  {'q': 'Are Law Firm Awards Worth It?', 'a': 'Credible recognitions that use research or peer review and do not require payment can add trust. Awards you have to pay to receive rarely help and can raise advertising rule problems.'},
  {'q': 'How Can I Tell if a Lawyer Award Is Pay to Play?', 'a': 'Watch for unsolicited congratulations, no published selection method, a fee to accept and very large winner lists. If you could not receive it without paying, treat it with caution.'},
  {'q': 'Can Lawyers Advertise Awards?', 'a': 'Usually yes, with conditions. Many states require that the award be verifiable, not paid for, shown with its year and explained. Check your own state bar\'s rules and opinions.'},
  {'q': 'Do Lawyer Awards Help SEO?', 'a': 'Indirectly. They can add trust, bring visitors from listing pages and encourage searches for your name. A badge alone is unlikely to move rankings.'},
  {'q': 'Where Should a Family Law Firm Show Its Awards?', 'a': 'On attorney bios first, with the year and the organization, and as a small row of current badges near contact forms. Remove expired badges.'},
  {'q': 'Should We Add Awards to Our Schema Markup?', 'a': 'Only real, current recognitions that also appear on the page. Schema.org has an award property for people and organizations.'},
  {'q': 'Can CaseAuthority Help Us Present Our Recognitions?', 'a': 'Yes. CaseAuthority is an SEO agency that specializes in law firms, and we help family law firms build accurate bios and pages that show experience and support SEO.'},
 ],
 'related': ['family-law-seo', 'divorce-lawyer-marketing', 'local-seo-for-divorce-lawyers', 'family-law-website-design'],
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(os.path.join(here, 'divorce', P['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', P['slug'])
