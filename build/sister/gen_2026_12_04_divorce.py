#!/usr/bin/env python3
"""2026-12-04 divorce post: Google Reviews for Divorce Lawyers (SEO-centric, privacy angle). Semrush web UI (US, bulk) 2026-12-04: anonymous google reviews 70 KD22, google reviews for lawyers 40 KD9, law firm google reviews 30 (~140). Mash approved 2026-12-04.
GEO query fan-out (AI Mode + PAA): getting reviews from private family law clients, how much a reviewer has to share, when to ask, bar rules, can you pay for reviews, review gating, replying without confirming someone was a client (ABA Formal Opinion 496, not linked), reviews and the Map Pack, how to write a Google review for an attorney, fake or angry ex-spouse reviews.
Nearest live pages: blog/google-business-profile-suspended and local-seo-for-divorce-lawyers (profile and local ranking, not reviews); PI site reputation-management-for-attorneys (other niche).
Facts used (sources_patch): Google review tips, Google Maps content policy, Google reply help, Google local ranking help, FTC rule on consumer reviews (16 CFR 465.4 and 465.7), ABA Model Rule 7.1. No prices."""
import json, os
P = {
 'slug': 'google-reviews-for-divorce-lawyers',
 'keyword': 'google reviews for divorce lawyers',
 'title': 'Google Reviews for Divorce Lawyers: Get More, Stay Private',
 'meta': 'How family law firms earn Google reviews from private clients, reply without breaking confidentiality, handle angry ex-spouses and rank higher on the map.',
 'h1': 'Google Reviews for Divorce Lawyers: How to Earn Them, Answer Them and Rank Higher on the Map',
 'nav_label': 'Google Reviews',
 'tag': 'Local SEO',
 'date': '2026-12-04',
 'lead': "Divorce clients are some of the most grateful clients a lawyer will ever have, and some of the least likely to say so in public. A parent who kept time with their children, or a spouse who finally got a fair split of the house, may thank you warmly in person and never leave a review. They do not want their boss, their neighbors or their former partner to see that they went through a divorce. Meanwhile, the next person searching for a divorce lawyer is reading reviews closely, and Google is weighing them when it decides which three firms to show on the map. Family law firms need a way to earn reviews that respects that privacy, answers reviews without giving anything away and deals calmly with the occasional review from the other side of a case.",
 'quick_answer': "Google reviews help divorce lawyers rank in the local map results and help nervous people choose a firm. To earn more of them, ask every satisfied client at a natural moment, such as after a settlement or a final decree, with a direct review link, and tell them the review can be short and does not need to mention any details of their case. Never offer anything in return, never ask clients for good reviews specifically and never write reviews yourself. When you reply, thank the reviewer without confirming they were a client or discussing their matter. If a review comes from an opposing spouse or breaks Google's rules, report it through your profile rather than arguing in public. Steady, genuine reviews over time do more for rankings than a sudden burst.",
 'takeaways': [
  ['Reviews Drive the Map.', 'Google weighs review count and ratings when ranking local firms.'],
  ['Make Privacy Easy.', 'Tell clients a short review with no case details is perfectly fine.'],
  ['Ask at the Right Moment.', 'A settlement or final decree is often the best time to ask.'],
  ['Never Pay or Filter.', 'Incentives and filtering who gets asked can break the rules.'],
  ['Reply Without Revealing.', 'Thank reviewers without confirming they were clients.'],
  ['Report, Do Not Argue.', 'Flag fake or opposing-party reviews through your profile.'],
 ],
 'sections': [
  {'h2': 'Why Google Reviews Matter So Much in Family Law',
   'answer': 'People choosing a divorce lawyer often read reviews before they call, and Google uses reviews when it decides which firms to show in the local map.',
   'paras': [
    "Choosing a divorce lawyer is a trust decision made under stress. Many people have never hired a lawyer before. They are worried about their children, their money and their home, and they are often searching on a phone late at night. Reviews from people who went through the same thing are one of the few ways they can judge a firm before calling. A review that says a lawyer explained every step, returned calls quickly and stayed calm in a hard case can carry more weight than anything on your website.",
    "Reviews also matter to Google. When someone searches for a divorce lawyer near them, Google usually shows a map with three local firms before the regular results. Google says local results are mainly based on relevance, distance and popularity, and reviews are a big part of popularity. Google's own help pages say: More reviews and positive ratings can help your business's local ranking. A firm with a steady stream of genuine reviews often has an edge over a firm with a handful of old ones.",
    "What reviewers write can help too. When a client mentions custody, mediation or a contested divorce in their own words, it adds to the picture Google has of what your firm does, and it helps the right readers recognize that you handle cases like theirs.",
   ]},
  {'h2': 'How Do You Get Reviews From Clients Who Want Privacy?',
   'answer': 'Make it easy and low risk: explain that the review can be short, can leave out every detail of the case, and that they choose what to say.',
   'paras': [
    "The main reason family law clients do not leave reviews is not that they are unhappy. It is that they do not want to share their divorce with the world. You cannot change how Google displays reviews, but you can lower the worry. Tell clients that a review can be one or two sentences, that it does not need to mention divorce, custody or anyone's name, and that something as simple as \"responsive, honest and kind during a hard time\" is genuinely helpful.",
    "Let them know a review appears under the name and photo on their Google account, so they can check their account settings before posting if that matters to them. Never suggest that a client use a false name or post from someone else's account, and never post on their behalf. The review has to come from them.",
    "Some clients will still say no, and that is fine. Thank them for considering it and move on. Pressure in family law can do real harm to the relationship, and a client who felt pushed is unlikely to send friends your way. Over time, asking every satisfied client in a calm and consistent way tends to bring a steady flow from the clients who are comfortable sharing.",
   ]},
  {'h2': 'When to Ask a Divorce Client for a Review',
   'answer': 'Ask after a clear win or a natural ending: a good temporary order, a signed settlement or the final decree, while the gratitude is fresh.',
   'paras': [
    "Timing matters more in family law than in many practice areas. In the middle of a contested case, clients are anxious and the outcome is unknown, and asking then can feel tone deaf. The better moments are when something good has happened and the client feels relief, such as a fair temporary custody order, a signed settlement agreement or the day the final decree is entered.",
    "Make the ask personal and simple. The lawyer or paralegal who worked most closely with the client can mention it in person or on a call, then follow up with a short message and a direct link. Google lets a business share a review request through a link or QR code, so the client can go straight to the review box without searching for your firm. A printed card with the QR code at the final meeting can work well for clients who prefer not to receive marketing emails.",
    "Build the ask into your closing process so it happens every time, not just when someone remembers. A short checklist item at file closing, with a template message the team can personalize, keeps reviews coming steadily rather than in rare bursts.",
   ]},
  {'h2': 'Can You Pay for Reviews or Ask Just the Happy Clients?',
   'answer': 'No. Google bans incentives of any kind, the FTC bans paying for positive or negative reviews, and filtering who gets asked can mislead readers.',
   'paras': [
    "Google's review tips are direct about this: reviews and other user contributions to Google Maps must reflect a genuine experience, and offering incentives such as free or discounted services in exchange for reviews is treated as fake and misleading content. That includes discounts on a final bill, gift cards and raffle entries. Google's content policy also says a review or rating should reflect an actual experience with a business, so reviews from friends, family or staff who were never clients do not belong on your profile.",
    "Federal rules apply too. The FTC's rule on consumer reviews makes it an unfair or deceptive practice to buy positive or negative reviews, and its separate section on review suppression covers using groundless legal threats or intimidation to get a review removed. These rules apply to law firms like any other business.",
    "Review gating is a quieter version of the same problem. It means sending a survey first and asking just the clients who rated you highly for a Google review, while steering unhappy clients somewhere private. It gives readers a misleading picture, and it sits uneasily with Google's rule that reviews reflect genuine experiences. Ask everyone you would normally ask, in the same way, and let the reviews be honest.",
    "State bar rules add another layer. ABA Model Rule 7.1 says a lawyer shall not make a false or misleading communication about the lawyer's services, and many states have their own rules on testimonials. Reviews written by clients on Google are generally treated differently from testimonials a firm publishes itself, but if you quote reviews on your website or in ads, check your state's rules on testimonials and disclaimers first.",
   ]},
  {'h2': 'How Should a Divorce Lawyer Reply to Reviews?',
   'answer': 'Thank the reviewer warmly and briefly, without confirming they were a client, mentioning their case or sharing anything from the representation.',
   'paras': [
    "Once your profile is verified you can reply to reviews, and Google recommends replying as a best practice. Replies show future clients that the firm is listening. For a divorce lawyer, though, every reply has to respect confidentiality, even a thank you. Confirming in public that someone was a client, or mentioning their spouse, children or outcome, can reveal information the client never agreed to share.",
    "A safe reply to a positive review is short and general: \"Thank you for your kind words. We appreciate you taking the time to share them.\" It does not need to say \"it was a pleasure representing you in your divorce.\" That small difference keeps the client's privacy intact, and it reads just as warmly.",
    "Negative reviews need even more care. The American Bar Association's Formal Opinion 496 addresses lawyers responding to online criticism and cautions against revealing information relating to a representation in a public reply, and many state bars have issued similar guidance. A calm reply that does not confirm or deny a relationship and invites the person to contact the office directly is usually the safest path. Avoid arguing the facts, however unfair the review feels.",
   ]},
  {'h2': 'Reviews From an Angry Ex-Spouse or Opposing Party',
   'answer': 'They happen in family law. If a review is from someone who was never your client, report it through Google. Do not argue in public or threaten the reviewer.',
   'paras': [
    "Divorce firms sometimes receive one star reviews from the other side of a case: an opposing spouse who lost a custody fight, or a relative angry about the outcome. These reviews can feel deeply unfair, because the person was never your client. They may also break Google's rules, which focus on genuine experiences and also cover harassment.",
    "Use Google's reporting tools. From your Business Profile you can report a review that you believe violates Google's policies, such as a review from someone who was not a customer, a review with offensive content or a review posted as part of a coordinated attack. Explain the issue briefly and factually. Google decides whether to remove it, and a review is not usually removed just because it is negative.",
    "While you wait, consider a short, neutral reply that does not confirm or deny anything, such as noting that the firm takes all feedback seriously and inviting the person to contact the office. Do not threaten legal action against the reviewer in public. Beyond looking bad to readers, groundless threats to get a review removed can run into the FTC's review suppression rule. The best long-term answer to an unfair review is a steady flow of genuine ones that puts it in context.",
   ]},
  {'h2': 'Helping Clients Write a Useful Review',
   'answer': 'Give clients a few prompts, not a script: what the lawyer was like to work with, how communication felt and whether they would recommend the firm.',
   'paras': [
    "People often search for how to write a Google review for an attorney, because they want to help but do not know what to say. You can make it easier without putting words in their mouth. Offer a few gentle prompts, such as how quickly the team responded, whether the lawyer explained things clearly, how the client felt during the process and whether they would recommend the firm to a friend.",
    "Do not give clients a written review to copy, and do not ask them to include particular keywords. Reviews in the client's own words read as genuine, and they naturally mention the services that mattered to them. If a client chooses to mention mediation, custody or a contested divorce, that helps, but it should be their choice, made with their privacy in mind.",
   ]},
  {'h2': 'How Reviews Fit Into Your Local SEO',
   'answer': 'Reviews work alongside a complete Google Business Profile, consistent firm details and strong pages on your website.',
   'paras': [
    "Reviews are one part of local ranking, not the whole thing. A complete Google Business Profile, with the right primary category, accurate hours, real photos and a clear description of your family law services, gives Google the relevance signals that reviews alone cannot. Your website should have a clear page for each service you offer, and your firm's name, address and phone number should match across your site, your profile and the main legal directories. Our guide to [[a:blog/google-business-profile-suspended|Google Business Profile suspensions]] covers how to keep the profile itself in good standing.",
    "Track reviews like any other part of your marketing. Note how many new reviews arrive each month, your average rating, how quickly the team replies and whether calls from the map rise as reviews grow. A goal of a few genuine reviews every month is often more realistic and more useful than a big push followed by silence. Our post on [[a:blog/on-page-vs-off-page-seo-for-divorce-lawyers|on-page vs off-page SEO for divorce lawyers]] explains where reviews sit in the wider picture.",
    "CaseAuthority is an SEO agency that specializes in law firms. For family law firms, we build review request processes that respect client privacy, keep Google Business Profiles complete and in line with the rules, and track how reviews and rankings turn into consultations.",
    "This article is general marketing information, not legal or ethics advice, and Google policies and bar rules change. Google, Google Maps and Google Business Profile are trademarks of Google LLC, and CaseAuthority is not affiliated with Google or the American Bar Association. No SEO agency can promise a ranking, a number of reviews or a number of new clients.",
   ]},
 ],
 'faq': [
  {'q': 'Do Google Reviews Help a Divorce Lawyer Rank?', 'a': 'Yes. Google uses reviews as part of how it ranks local businesses, and steady, genuine reviews can help a family law firm show up in the map results.'},
  {'q': 'Can a Client Leave a Review Without Mentioning Their Divorce?', 'a': 'Yes. A review can be one short sentence about the lawyer and the service, with no case details at all.'},
  {'q': 'Can a Law Firm Offer a Discount for a Google Review?', 'a': 'No. Google bans incentives of any kind, the FTC bans paying for positive or negative reviews, and filtering who gets asked can mislead readers.'},
  {'q': 'How Should We Reply to a Positive Review?', 'a': 'Thank the reviewer briefly and warmly, without confirming they were a client or mentioning their case.'},
  {'q': 'Can We Remove a Review From an Opposing Spouse?', 'a': 'You can report it to Google if it breaks Google policy, for example because the person was never a client. Google decides whether to remove it.'},
  {'q': 'Can CaseAuthority Help Us Get More Reviews?', 'a': 'Yes. CaseAuthority is an SEO agency that specializes in law firms and can set up a review process for family law clients that respects privacy and follows the rules.'},
 ],
 'related': ['local-seo-for-divorce-lawyers', 'family-law-seo', 'family-law-marketing', 'divorce-attorney-content-marketing'],
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(os.path.join(here, 'divorce', P['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', P['slug'])
