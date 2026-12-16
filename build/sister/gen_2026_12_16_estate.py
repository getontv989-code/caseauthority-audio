#!/usr/bin/env python3
"""2026-12-16 estate post: Attorney Advertising Rules for Estate Planning Websites and SEO. Keyword pick from agency-picks-2026-12-16.md,
approved by Mash 2026-12-16 ("why 3 and not 4" / "yeah", relayed with Mash's own messages).
Semrush US (trial in Mash's Chrome 2026-12-16): attorney advertising rules 110/KD6, lawyer advertising rules 70/KD29.
Keyword first in slug, title, H1 and first sentence; title names the niche. Angle: what an estate planning firm's WEBSITE, bios, reviews, blog,
seminar invites and Google profile may say (the estate main page estate-planning-advertising covers paid ads; divorce divorce-attorney-advertising covers ad channels).
GEO query fan-out (PAA "Are attorneys allowed to advertise?", "How do law firms advertise?" + SERP + cluster): is a website advertising, false or misleading
standard, guarantees, specialist/expert/certified, testimonials and reviews, past results and disclaimers, blog/social/seminars, solicitation letters,
Google Business Profile, responsible lawyer contact info, state differences (CA, NY, TX, FL), how the rules fit with SEO.
Facts, all opened 2026-12-16: Bates v. State Bar of Arizona (Cornell LII); California Rules of Professional Conduct Chapter 7 PDF (rules 7.1-7.4 + comments);
NYSBA article "The Amendments to the Advertising Rules" (NY amendments effective June 1, 2026); State Bar of Texas Advertising Review page;
Florida Bar quick reference checklist; FTC press release on the fake reviews rule (14 Aug 2024); Google Business Profile guidelines; Google helpful content.
americanbar.org still down, so no ABA links."""
import json, os
P = {
 'slug': 'attorney-advertising-rules-for-estate-planning-websites',
 'keyword': 'attorney advertising rules',
 'title': 'Attorney Advertising Rules for Estate Planning Websites and SEO',
 'meta': 'Attorney advertising rules for estate planning websites: what your pages, bios, reviews, blog, seminar invites and Google profile may say, state by state.',
 'h1': 'Attorney Advertising Rules for Estate Planning Websites, Reviews and SEO',
 'nav_label': 'Advertising Rules',
 'tag': 'Compliance',
 'date': '2026-12-16',
 'lead': "Attorney advertising rules reach much further than billboards and TV spots. For an estate planning firm, they also cover the home page, the attorney bio, the reviews you quote, the blog post that ends with an invitation to book a consultation, the letter inviting people to a trust seminar and the description on your Google Business Profile. Most of these pages were written to rank and convert, not to pass an ethics review, and the two goals can pull in different directions. A headline that promises to save your family from probate may get clicks. It may also be the kind of claim a state bar reads as misleading.",
 'quick_answer': "Yes, attorney advertising rules apply to an estate planning firm's website and most of its online marketing. The core rule in most states is that nothing you say about yourself or your services may be false or misleading. In practice that means no guarantees, care with words like specialist, expert and certified, honest use of reviews and testimonials, clear context for any results, and the name and contact details of a responsible lawyer. Details differ by state: New York changed its rules in 2026, Texas and Florida run their own review and filing systems, and California has its own certification rule. Compliant content also tends to be the accurate, trustworthy content that search engines reward.",
 'takeaways': [
  ['Your Website Is Covered.', 'Bar rules reach pages, bios, reviews and profiles, not just paid ads.'],
  ['False or Misleading Is the Test.', 'A true statement can still mislead if it leaves out key facts.'],
  ['Watch the Specialist Word.', 'Certified claims usually need an approved certifier, named on the page.'],
  ['Reviews Need Care.', 'No buying them, no faking them, no rewards for good ones.'],
  ['States Differ.', 'New York, Texas, Florida and California each do things their own way.'],
  ['Accurate Content Ranks Better.', 'Trust is central to how Google judges legal pages.'],
 ],
 'sections': [
  {'h2': 'Do Attorney Advertising Rules Apply to Your Website?',
   'answer': 'Yes. Most state rules cover every communication about a lawyer or the lawyer\'s services, and a firm website is one of the main ones.',
   'paras': [
    "Many estate planning attorneys think of advertising as something they pay for: a newspaper ad, a radio spot, a sponsored post. State rules usually define the subject far more broadly. California's rule on communications says it applies to all communications of any type whatsoever about the lawyer or the lawyer's services, including advertising. New York's amended rule takes the same approach. Its comment says the rule governs all communications that a lawyer makes about the lawyer or the lawyer's services.",
    "That covers your home page, practice pages, attorney bios, testimonials, case stories, blog posts, email newsletters, social media profiles and directory listings. Florida makes the point in its own way: the Florida Bar publishes a separate checklist for a lawyer or law firm's own websites and social media pages, alongside the one for other ads.",
    "This matters for SEO because the pages you build to rank are the same pages a bar investigator, a competitor or an unhappy client may read. Every title tag, meta description and heading is a statement about your services. If it would be a problem in a print ad, it is usually a problem on a web page.",
   ]},
  {'h2': 'Are Attorneys Allowed to Advertise?',
   'answer': 'Yes. The Supreme Court held in 1977 that lawyer advertising cannot be banned outright, but states can still restrict advertising that is false, deceptive or misleading.',
   'paras': [
    "For most of the twentieth century, lawyer advertising was largely prohibited. That changed with Bates v. State Bar of Arizona, decided in 1977. Two Arizona lawyers had advertised low-cost routine legal services in a newspaper, and the Supreme Court held that advertising by attorneys may not be subjected to blanket suppression.",
    "The same opinion made clear what states can still do. Advertising that is false, deceptive, or misleading of course is subject to restraint, the Court wrote. Every state's rules since then rest on that balance: you may tell people about your services, and the state may police how you do it.",
    "For an estate planning firm, this means marketing is not something to be shy about. Clear, accurate information about wills, trusts, powers of attorney and probate helps people who have been putting off a decision. The rules are there to keep that information honest, not to stop you from sharing it.",
   ]},
  {'h2': 'The Core Rule: Nothing False or Misleading',
   'answer': 'A statement breaks the rule if it misstates facts or law, or leaves out something needed to keep the whole message from misleading.',
   'paras': [
    "California's version is typical. A lawyer shall not make a false or misleading communication about the lawyer or the lawyer's services, and a communication is false or misleading if it contains a material misrepresentation of fact or law, or omits a fact necessary to make the communication considered as a whole not materially misleading. New York's amended rule uses almost the same words.",
    "The second half is the one estate planning websites trip over. A statement can be true and still mislead. A living trust can help a family avoid probate for the assets placed in it, but a headline that says a trust means your family will never see a probate court leaves out the part about funding the trust and the assets that sit outside it. Claims about tax savings, protecting assets from nursing home costs or keeping a plan private raise the same issue. They depend on facts the reader has not shared with you yet.",
    "Guarantees are the clearest problem. California's comments say a communication that contains an express guarantee or warranty of the result of a particular representation is a false or misleading communication. Phrases like guaranteed to avoid probate, your plan will never be challenged or we make sure your wishes are followed promise outcomes no lawyer controls.",
    "A practical habit helps here. When a page makes a claim, ask what a reasonable reader would conclude from it and whether you could back that up for every client who reads it. If the honest answer is it depends, say so on the page, in plain words.",
   ]},
  {'h2': 'Specialist, Expert and Certified: What Estate Planning Lawyers Can Say',
   'answer': 'Saying you are a certified specialist usually requires certification from an approved body, named on the page. Other wording depends on your state.',
   'paras': [
    "These words show up everywhere in estate planning marketing: in title tags, in bios, in Google Business Profile descriptions and in ad copy. They are also among the most regulated words a lawyer can use.",
    "California's rule says a lawyer shall not state that the lawyer is a certified specialist in a particular field of law unless the lawyer is currently certified by the State Bar's Board of Legal Specialization or another entity it accredits, and the name of the certifying organization is clearly identified in the communication. The same rule allows a lawyer to say the practice specializes in, is limited to, or is concentrated in a particular field, subject to the general rule against misleading statements. The State Bar describes its certified specialists as lawyers who have passed a rigorous examination in a specific area of law, among other requirements.",
    "New York moved its specialization rule into Rule 7.1 in 2026. A lawyer still may not claim to be a certified specialist without approved certification, with the certifier named. But a comment to the amended rule says a lawyer is generally permitted to describe themselves as a specialist based on experience, training or education, as long as the statement is not false or misleading.",
    "Florida's checklist asks whether an ad contains a claim of specialization, expertise, or variations of those terms that cannot be objectively verified. So the same headline, estate planning expert, can be fine in one state and a problem in another. If you practice in more than one state, write to the strictest rule that applies, and check before you put these words in a page title where they will show in search results. Our article on the [[a:blog/estate-planning-attorney-bio|estate planning attorney bio]] covers how to present credentials on the page itself.",
   ]},
  {'h2': 'How Should You Handle Reviews and Testimonials?',
   'answer': 'Use real reviews honestly, give context so they do not promise results, never pay or reward people for positive reviews, and protect client confidences when you reply.',
   'paras': [
    "Reviews are central to local SEO and to how families choose an estate planning lawyer. They are also where advertising rules, consumer protection law and Google's policies overlap.",
    "On your own website, the main risk is expectation. California's comments say a testimonial about or endorsement of the lawyer may be misleading if it leads a reasonable person to form an unjustified expectation that the same results could be obtained for other clients, and that an appropriate disclaimer or qualifying language often avoids creating unjustified expectations. Florida's checklist flags testimonials from people who received something of value for giving them, and testimonials that do not include a disclaimer that prospective clients may not receive the same or similar results.",
    "Getting reviews raises a second issue. Many states limit giving anything of value to people for recommending a lawyer. California's Rule 7.2 says a lawyer shall not compensate, promise or give anything of value to a person for the purpose of recommending or securing the lawyer's services, with listed exceptions. Gift cards or discounts in exchange for reviews may fall within rules like this, so check your state before offering any incentive. Federal law matters too. In August 2024 the Federal Trade Commission announced a final rule banning fake reviews and testimonials, including buying them and offering incentives conditioned on the writing of consumer reviews expressing a particular sentiment.",
    "Google's own rules point the same way. Its contribution policies for Maps say fake engagement is not allowed and will be removed, and they list reviews or ratings paid for directly or in kind, as well as incentives such as discounts or free services offered in exchange for a review. The safest approach is simple: ask every client the same way, at the same point in the matter, and let them say what they want.",
    "Replying to reviews needs its own care. Estate planning clients share family conflicts, health details and finances with you. A reply that confirms someone was a client, or responds to a complaint with details of their plan, can create a confidentiality problem. A short, polite reply that thanks the reviewer and invites them to contact the office is usually enough.",
   ]},
  {'h2': 'Past Results, Client Stories and Disclaimers',
   'answer': 'Results and client stories should be accurate, verifiable and shown with context. Some states no longer require a fixed disclaimer, but one can still help.',
   'paras': [
    "Estate planning firms rarely advertise verdicts, but they do publish results of other kinds: a trust administration finished in a set number of months, a will contest resolved, a family that avoided a guardianship proceeding. These stories are persuasive. They are also communications about your services and fall under the same standard.",
    "Florida's checklist asks whether an ad contains any references to past results that are not objectively verifiable. California's comments, quoted above, treat client achievements and testimonials the same way: accurate, but presented so readers do not assume the same outcome for themselves.",
    "New York is a useful example of how rules change. Before June 2026, New York required the words Prior results do not guarantee a similar outcome on ads with results, comparisons or testimonials. The amended rules removed that requirement, but the New York State Bar Association's article on the change notes that lawyers may want to consider using the disclaimer anyway to avoid the charge that their ads are misleading. A short line under a story or review section is cheap insurance in most states.",
    "When you write a client story, change identifying details or get written consent, keep the facts accurate, and say plainly that every family's situation is different. That is good ethics, and it reads better to a careful estate planning client than a list of wins.",
   ]},
  {'h2': 'Blog Posts, Seminars and Letters: Which Count as Advertising?',
   'answer': 'Educational content is still a communication about your services. Seminar invitations and targeted letters can also trigger solicitation rules.',
   'paras': [
    "A blog post that explains the difference between a will and a trust is mainly educational, but it sits on a firm website, carries your name and usually ends with a call to book a meeting. Treat it as part of your marketing and hold it to the same standard: accurate statements of law, no guarantees and no exaggerated claims about what a plan can do. Our guide to [[a:blog/legal-content-writing-for-estate-planning-firms|legal content writing for estate planning firms]] covers how to keep educational posts accurate and readable.",
    "General websites and ads are not usually treated as solicitation. California's comment to Rule 7.3 says a communication directed to the general public, such as through a billboard, an Internet banner advertisement, a website or a television commercial, is not a solicitation. Targeted messages are different. California requires every written, recorded or electronic communication soliciting work from a person known to be in need of legal services in a particular matter to include the word Advertisement or similar words, with some exceptions.",
    "That rule matters for probate marketing. A letter or email sent to a named person because a relative has just died, offering help with the estate, is aimed at someone with a known legal need in a specific matter. In California it would generally need the Advertisement label, and other states have their own rules for this kind of mailing. Check the rules in each state you send to before starting a probate mailing program.",
    "Seminars sit in between. An invitation sent to a general mailing list is usually treated as advertising. What happens in the room is a separate question, because most states limit in-person and real-time solicitation of people who are not existing clients, family or other lawyers. Our article on [[a:blog/estate-planning-seminars|estate planning seminars]] covers how firms run these events.",
   ]},
  {'h2': 'Your Google Business Profile and Directory Listings',
   'answer': 'Your profile is a public statement about your firm. Keep the name real, the details accurate and the contact information consistent with your website.',
   'paras': [
    "A Google Business Profile is often the first thing a family sees, before they ever reach your website. It falls under the same general standard as the rest of your marketing, and it also has to follow Google's rules.",
    "The most common mistake is the business name. Google's guidelines say including unnecessary information in your business name isn't permitted, so a profile named Smith Law Best Estate Planning Lawyer Near You breaks Google's rules, risks suspension and repeats a superlative most bar rules would ask you to support. Use the firm's real name, choose accurate categories and write a description that sticks to facts.",
    "Contact details matter for a second reason. California says any communication made under its advertising rule shall include the name and address of at least one lawyer or law firm responsible for its content. New York's amended rule asks for the name and contact information of at least one responsible lawyer or firm. Your website footer, profile and directory listings should all point to a real, responsible lawyer and the same office details. Consistent details also help local SEO, as our guide to [[a:blog/local-citations-for-estate-planning-attorneys|local citations for estate planning attorneys]] explains.",
    "Ratings and awards shown on profiles and websites follow the same rules. Describe them accurately and include the context your state requires. Our article on the [[a:blog/martindale-av-rating|Martindale AV rating]] explains how one common peer rating works.",
   ]},
  {'h2': 'State Rules Differ: New York, Texas, Florida and California',
   'answer': 'States share the same core standard but differ on labels, filing, review and specialization. Follow the rules of every state where you practice or target clients.',
   'paras': [
    "New York changed the most recently. According to the New York State Bar Association, amendments effective June 1, 2026 replaced most of the detailed old rules with the simpler false or misleading standard. The requirement that ads be labeled Attorney Advertising has been eliminated, as has the mandatory prior results disclaimer, and old filing and recordkeeping requirements for solicitations were removed. Older guides, compliance plugins and checklists may still describe the previous rules, so check the date on anything you rely on.",
    "Texas runs a review system. The State Bar of Texas Advertising Review Department reviews attorney and law firm advertisements and solicitation communications as required by Part VII of the Texas Disciplinary Rules of Professional Conduct. The State Bar's page notes that failure to file a non-exempt ad is also a violation of the rules, and that lawyers can seek pre-approval before an ad runs. Texas firms should check which of their materials must be filed and which are exempt.",
    "Florida also has filing requirements and publishes checklists to help lawyers draft compliant ads, with a separate checklist for websites and social media pages. The Bar notes the checklists are not a substitute for filing the advertisement as required by Rule 4-7.19.",
    "California sets out its rules in Chapter 7 of its Rules of Professional Conduct, and it also lets its Board of Trustees adopt standards that are presumed to violate the advertising rules. Other state and federal laws may apply on top of the ethics rules.",
    "If your firm serves clients across a state line, or advertises to people in a neighboring state, assume more than one set of rules applies. The safest approach is to build every page to the strictest standard among them.",
   ]},
  {'h2': 'Why Following the Rules Also Helps Your SEO',
   'answer': 'Accurate, well-supported content builds the trust that search engines look for on legal topics, and it keeps your Google profile safe from suspension.',
   'paras': [
    "Advertising rules and SEO are often treated as opposites, as if the lawyer wants caution and the marketer wants bold claims. In practice they point the same way more often than not.",
    "Google's guidance on creating helpful content describes experience, expertise, authoritativeness and trust, and says trust is the most important of these. For topics like wills, trusts and incapacity planning, accurate statements, clear authorship and honest reviews are exactly the signals that build trust. A page full of guarantees and unsupported superlatives reads as less trustworthy to people and is unlikely to help with search engines either.",
    "There are direct SEO risks too. A keyword-stuffed profile name can get a Google Business Profile suspended. Fake or incentivized reviews can be removed and can draw regulatory attention. Copying a competitor's claims onto dozens of near-identical location pages invites both bar and search problems.",
    "Compliant content also tends to answer the questions families actually ask. A page that explains what a trust can and cannot do, who it suits and what the process involves is better for the reader, safer under the rules, and more likely to be quoted in AI answers than a page that simply promises peace of mind.",
    "If you also run paid ads, our [[a:estate-planning-advertising|estate planning advertising]] page covers how we approach Google Ads and other paid channels. CaseAuthority is an SEO agency that specializes in law firms, including estate planning firms, and we review pages, bios and profiles for accuracy as part of our SEO work. Final sign-off on compliance always sits with the responsible lawyer.",
   ]},
  {'h2': 'A Simple Compliance Check for Estate Planning Websites',
   'answer': 'Check claims, credentials, reviews, results, contact details and state-specific steps before a page goes live, and again when rules change.',
   'paras': [
    "Before publishing a new page, or when reviewing an existing site, work through these questions. Does any headline, title tag or meta description promise an outcome? Does any page say specialist, expert or certified, and if so, does it meet your state's rule? Are testimonials real, unpaid and shown with context? Are results and client stories accurate and verifiable, with identifying details changed or consent obtained?",
    "Then check the practical details. Does each page, profile and listing name a responsible lawyer with accurate contact information? Is the Google Business Profile name the firm's real name? Are review requests the same for every client, with no rewards? Do any seminar invitations or probate letters need a label, filing or review in the states where they go? Has anything you rely on changed, as New York's rules did in 2026?",
    "Keep a simple record of what you published and when, even where your state no longer requires one. If a question ever comes up, a dated copy of the page and a note of who approved it is far easier to work with than trying to remember what a page said a year ago.",
    "This article is general marketing information, not legal or ethics advice. Attorney advertising rules vary by state and change over time, so check your state bar's current rules, or ask your state bar's ethics hotline, before publishing. Rule text is quoted from the sources linked above as they read in December 2026. Google is a trademark of Google LLC. CaseAuthority is not affiliated with Google, any state bar, the Federal Trade Commission or any source cited. No agency can promise rankings or a number of clients.",
   ]},
 ],
 'faq': [
  {'q': 'Are Attorneys Allowed to Advertise?', 'a': 'Yes. Since Bates v. State Bar of Arizona in 1977, states cannot ban lawyer advertising outright, but they can restrict advertising that is false, deceptive or misleading.'},
  {'q': 'Is a Law Firm Website Considered Advertising?', 'a': 'In most states, yes. Rules usually cover all communications about a lawyer or the lawyer\'s services, which includes websites, bios, blogs and social media profiles.'},
  {'q': 'Can an Estate Planning Lawyer Call Themselves a Specialist?', 'a': 'It depends on the state. Claiming to be a certified specialist usually needs certification from an approved body, named on the page. Some states also limit uncertified specialist or expert claims.'},
  {'q': 'Can Lawyers Ask Clients for Reviews?', 'a': 'Generally yes, as long as you do not pay for them, reward positive ones or write them yourself. Check your state\'s rules on giving anything of value for recommendations.'},
  {'q': 'Does a New York Law Firm Website Still Need an Attorney Advertising Label?', 'a': 'According to the New York State Bar Association, that labeling requirement was eliminated by amendments effective June 1, 2026. The false or misleading standard still applies.'},
  {'q': 'Are Probate Letters to Families Allowed?', 'a': 'Often, with conditions. Targeted letters to people with a known legal need are usually treated as solicitation, and some states, such as California, require an Advertisement label.'},
  {'q': 'How Do Law Firms Advertise?', 'a': 'Through websites, search engine optimization, Google Business Profiles, paid search, directories, social media, seminars, email and referrals. Each is subject to your state\'s advertising rules.'},
  {'q': 'Can CaseAuthority Review Our Website for These Issues?', 'a': 'Yes. CaseAuthority is an SEO agency that specializes in law firms, and we review estate planning pages, bios and profiles for accuracy. Final compliance sign-off stays with your firm\'s lawyers.'},
 ],
 'related': ['estate-planning-advertising', 'estate-planning-marketing', 'estate-planning-seo-company', 'digital-marketing-for-estate-planning-lawyers'],
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(os.path.join(here, 'estate', P['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', P['slug'])
