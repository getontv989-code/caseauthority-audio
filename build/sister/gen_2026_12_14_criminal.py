#!/usr/bin/env python3
"""2026-12-14 criminal post: Law Firm Social Media Marketing for Criminal Defense Lawyers. Keyword approved by Mash 2026-12-14 (law firm social media marketing 480/KD20, social media for law firms 720/KD30, Semrush US). Mash: niche in the title. Keyword first in slug, title, H1 and first sentence.
GEO query fan-out (Google SERP PAA + AI Overview, 2026-12-14): can lawyers advertise on social media, how to promote a law firm on social media, which platforms, what to post, how often, confidentiality and client stories, trial publicity, replying to comments and reviews, does social media help SEO, social ads vs organic, how social media is used in criminal cases (client posts as evidence), measuring results.
Nearest live: blog/video-marketing-for-criminal-defense-lawyers (video/YouTube only), blog/pr-for-criminal-defense-law-firms (press), criminal-defense-content-marketing (service). No live page covers social media. PI social page and divorce facebook page are other sites and niches.
Facts: Pew Research Center, Americans' Social Media Use (survey Jan 30-Jun 18 2026, 5,511 adults; YouTube 84%, Facebook 70%, Instagram 51%, TikTok 37%, LinkedIn 31%), opened 2026-12-14. Google Organization structured data (sameAs), Google review policy, LII attorney-client privilege (catalog, verified earlier). ABA site down since 2026-11-24, so no new ABA links."""
import json, os
P = {
 'slug': 'law-firm-social-media-marketing-for-criminal-defense-lawyers',
 'keyword': 'law firm social media marketing',
 'title': 'Law Firm Social Media Marketing for Criminal Defense Lawyers',
 'meta': 'Law firm social media marketing for criminal defense lawyers: which platforms matter, what to post, what to never post, and how social media supports SEO.',
 'h1': 'Law Firm Social Media Marketing for Criminal Defense Lawyers: What Helps, What to Avoid',
 'nav_label': 'Social Media',
 'tag': 'Social Media',
 'date': '2026-12-14',
 'lead': "Law firm social media marketing works differently for criminal defense lawyers than for almost any other practice. A divorce or estate firm can share client stories, happy moments and photos from events. A defense firm cannot. Your clients rarely want anyone to know they needed you, the cases you are proudest of often cannot be discussed, and anything you post about a pending matter can cause real harm. That does not make social media useless. It means the goal is different: be visible, be trusted and be easy to check when someone searches your name after getting your number from a friend.",
 'quick_answer': "For criminal defense lawyers, social media works best as a trust and visibility tool, not a direct lead machine. Keep complete, consistent profiles on the platforms people actually use, which Pew's 2026 survey shows are led by YouTube and Facebook. Post plain explanations of local charges, court steps and rights, never details of a client's case. Reply to comments and reviews without confirming anyone is a client. Link every profile to your website, because social media helps SEO mostly indirectly, through brand searches, mentions and the trust signals people check before they call.",
 'takeaways': [
  ['Social Media Builds Trust, Not Cases Alone.', 'People check your profiles after they find you elsewhere.'],
  ['Pick Two Platforms, Not Six.', 'YouTube and Facebook reach the most US adults (Pew, 2026).'],
  ['Teach, Never Tell Client Stories.', 'Explain charges and court steps in general terms.'],
  ['Confidentiality Comes First.', 'Never confirm who your clients are, even in a reply.'],
  ['Link Everything to Your Site.', 'Profiles should point people and search engines to your pages.'],
  ['Measure Calls, Not Likes.', 'Track how many new clients mention seeing you online.'],
 ],
 'sections': [
  {'h2': 'Why Social Media Is Different for Defense Lawyers',
   'answer': 'Defense clients value privacy, cases are sensitive and results are hard to share, so the usual social media playbook does not fit.',
   'paras': [
    "Most social media advice for businesses assumes you can show happy customers. Defense work rarely allows that. A person charged with DUI or assault is unlikely to want a photo with their lawyer on Facebook, and even a dismissed case is something many people would rather keep quiet.",
    "There is also more legal risk than in most practice areas. Public comments about a pending case can affect it, and many states limit what a lawyer may say about a matter outside court. A friendly post that names a client, a court date or a charge can create problems that no amount of engagement makes worth it.",
    "So the realistic aim is narrower. Social media for a defense firm should make you easy to find, show that you know the local courts and charges, and give a nervous person enough confidence to call. That is still worth doing well, because most people now check a lawyer online before they pick up the phone.",
   ]},
  {'h2': 'Which Platforms Should a Defense Firm Use?',
   'answer': 'Start with the platforms most people use, YouTube and Facebook, keep a Google Business Profile strong, and add others only if you can keep them active.',
   'paras': [
    "You do not need to be everywhere. A small firm with two well-kept profiles will look more trustworthy than one with six abandoned accounts. Pew Research Center's 2026 survey found that YouTube and Facebook are the most widely used social media platforms in the United States, used by 84% and 70% of adults. About half use Instagram, 37% use TikTok and 31% use LinkedIn.",
    "{{table:criminal-social-platforms}}",
    "For most defense firms, that points to a simple setup. YouTube for short videos that answer common questions, since video lets people hear how you explain things before they call. Facebook for local reach and for families, who often search for a lawyer on behalf of someone else. LinkedIn for referrals from other lawyers, which matter in defense work. Instagram or TikTok only if someone at the firm will post regularly and you have a clear reason to reach younger clients.",
    "Your Google Business Profile is not a social network, but it works like one for local clients. It shows your reviews, your posts and your photos to people searching for a defense lawyer nearby. If you only have time for one profile, keep that one complete and current.",
   ]},
  {'h2': 'What to Post: Useful Content That Protects Clients',
   'answer': 'Explain charges, penalties, rights and court steps in general terms. Teach the process. Never describe a real client or a pending case.',
   'paras': [
    "The safest and most useful content for a defense firm is educational. People searching after an arrest have urgent, specific questions, and a short post or video that answers one of them clearly does more than any slogan.",
    "Good topics include what happens at an arraignment in your county, how a first DUI is usually handled in your state, what to do if police want to talk to you, how bail works, how expungement works and how long it takes. Keep each post to one question. Use the words people actually use, such as getting pulled over or having a warrant, rather than statute numbers.",
    "Behind-the-scenes content can work too, as long as it stays general. Introducing your team, explaining how a first consultation works or showing the courthouse you are in every week all help people feel they know you. What you leave out matters as much: no client names, no recognizable case details, no comments on news stories about cases you are involved in, and no predictions about results.",
    "Short videos are worth the effort. Our guide on [[a:blog/video-marketing-for-criminal-defense-lawyers|video marketing for criminal defense lawyers]] covers how to plan and film them.",
   ]},
  {'h2': 'Confidentiality, Publicity and the Bar Rules',
   'answer': 'Your duty of confidentiality applies online. Do not confirm who your clients are, and be careful with any public comment about a pending case.',
   'paras': [
    "The duty of confidentiality does not stop at the office door. Information about a client's matter is protected whether or not it is covered by the attorney-client privilege, and confirming that someone is a client can itself reveal something they would rather keep private. On social media, the risk usually comes from small things: a thank-you reply to a comment, a tagged photo or a post that is obviously about one person.",
    "Comments on pending cases need extra care. Most states have rules on what a lawyer may say publicly about a matter that could affect a trial, often based on the ABA's model rule on trial publicity. If you want to comment on a case in the news, especially your own, check your state's rule first or do not comment.",
    "Advertising rules apply to social media posts just as they apply to a website or a billboard. That usually means no misleading claims, care with words like specialist or expert, and the disclaimers your state requires for past results. Check your state bar's guidance before you post anything that mentions results, even in general terms.",
    "Paid social ads add one more layer. Platforms have their own rules for legal services ads, and they change. Read the current policy on each platform before you run anything.",
   ]},
  {'h2': 'How to Reply to Comments and Reviews',
   'answer': 'Reply politely, in general terms, and never confirm that the person is or was a client. Move anything detailed to a private conversation.',
   'paras': [
    "Comments and reviews are where defense lawyers most often get into trouble online. A former client posts something unfair, and the natural reaction is to correct the record. The problem is that correcting it usually means revealing something from the case.",
    "A safer pattern is short and general. Thank people for kind words without confirming they were clients. For a negative comment, say that you take feedback seriously, that you cannot discuss any matter publicly because of your duty of confidentiality, and give a phone number or email for anyone who wants to talk. Then stop. Do not argue in public, and do not quote anything from a case.",
    "Never post fake reviews or pay for good ones. Google's own policy says reviews must reflect a genuine experience, and paying for reviews can break both platform rules and consumer protection rules. A steady habit of asking satisfied clients for honest reviews, where they are comfortable giving one, works better over time.",
    "If you want a fuller system for reviews, our article on [[a:blog/how-to-improve-avvo-rating|how to improve your Avvo rating]] covers ratings and reviews for defense firms.",
   ]},
  {'h2': 'Does Social Media Help SEO?',
   'answer': 'Mostly indirectly. Social posts rarely move rankings on their own, but they drive brand searches, mentions and trust, and your profiles help search engines confirm who you are.',
   'paras': [
    "Links in social media posts generally do not pass ranking value the way a link from a news site or bar association might, so posting more will not push your practice pages up Google by itself. That is the honest starting point.",
    "Social media still supports SEO in a few real ways. When people see your videos and posts, some of them later search for your firm by name, and those searches show up in your Search Console reports. Good posts get shared, and occasionally a journalist or another lawyer finds you and links to your site. And when your profiles carry the same name, address, phone number and website as your Google Business Profile, it is easier for search engines to match them all to one firm.",
    "You can make that connection explicit. Listing your official social profiles in your website's Organization schema, using the sameAs property, is one way to help Google better understand your organization. It is a small technical step that is easy to forget.",
    "Social media also matters for AI answers. Tools like ChatGPT and Google's AI features draw on what is published about a firm across the web. Consistent profiles and helpful public content give them more accurate information to work with. The ranking work still happens on your website, which is where our [[a:local-seo-for-criminal-defense-lawyers|local SEO for criminal defense lawyers]] service focuses.",
   ]},
  {'h2': 'How Often Should a Defense Firm Post?',
   'answer': 'As often as you can keep up for a year. One useful post a week beats a burst of daily posts that stops after a month.',
   'paras': [
    "Consistency matters more than volume. An account that posted every day in March and nothing since looks worse than one that posts one helpful thing a week, every week. Pick a pace you can keep with the people you have.",
    "A simple rhythm for a small firm: one short video or post a week answering a real question from consultations, one update a month on your Google Business Profile, and a quick check of comments and messages every working day. Messages matter in defense work, because some people will reach out on social media rather than call, often late at night.",
    "Batching helps. Record four short answers in one afternoon and schedule them across the month. Keep a running list of questions clients ask in consultations; it will never run dry. If you hand posting to staff or an agency, agree on a review step so an attorney sees every post before it goes live.",
   ]},
  {'h2': 'Measuring What Social Media Does for Your Firm',
   'answer': 'Track calls and consultations that mention social media, branded searches and website visits from each platform. Treat likes as a minor signal.',
   'paras': [
    "Likes and followers are easy to count and easy to over-value. A defense firm can have a quiet account and still win clients from it, because people watch without engaging, then search your name and call.",
    "Measure the things that connect to cases. Add a question to your intake form asking where people heard about you, and include social media as an option. Use UTM tags on the links in your profiles and posts so visits from each platform show up clearly in your analytics. Watch for growth in searches for your firm's name in Search Console. And keep a note of new clients who say they watched a video or saw a post.",
    "After six months, you will know which platform is worth your time and which is not. Then do more of what works and drop the rest.",
   ]},
  {'h2': 'Common Mistakes on Defense Firm Social Media',
   'answer': 'Posting client wins, commenting on pending cases, arguing with reviewers, chasing followers, and letting profiles go stale.',
   'paras': [
    "Most problems come from treating a defense practice like a restaurant or a gym. These are the patterns to avoid.",
    "Posting case results as celebrations, with details that let people identify the client. Commenting on news stories about pending cases. Replying to a review with facts from the case. Buying followers or fake reviews. Running ads that promise outcomes. Copying national content that does not match your state's law. Leaving old profiles live with a former address or phone number, which confuses both people and search engines.",
    "None of these need a big fix. A short written social media policy for the firm, agreed by the attorneys and shared with whoever posts, prevents most of them.",
    "CaseAuthority is an SEO agency that specializes in law firms, including criminal defense firms. We focus on the website, local and search side that social media points back to, and we are happy to look at how your firm shows up when someone searches your name.",
    "This article is general marketing information, not legal or ethics advice. Confidentiality, trial publicity and advertising rules vary by state, so check with your state bar before you post about cases or results. Platform figures come from Pew Research Center's 2026 survey of U.S. adults. YouTube and Google are trademarks of Google LLC, Facebook and Instagram are trademarks of Meta Platforms, and LinkedIn and TikTok are trademarks of their owners. CaseAuthority is not affiliated with any of these companies. No agency can promise a ranking, a number of calls or a number of new clients.",
   ]},
 ],
 'faq': [
  {'q': 'Can Criminal Defense Lawyers Advertise on Social Media?', 'a': 'Yes, within your state\'s lawyer advertising rules and each platform\'s own policies for legal services. Check both before you post or run ads.'},
  {'q': 'Which Social Media Platform Is Best for Defense Lawyers?', 'a': 'Most firms do best with YouTube and Facebook, the two most widely used platforms in the US (Pew, 2026), plus a strong Google Business Profile.'},
  {'q': 'What Should a Criminal Defense Lawyer Post on Social Media?', 'a': 'General, useful answers: how arraignments work, what to do after an arrest, how DUI and expungement work in your state. Never details of a client\'s case.'},
  {'q': 'Can I Share Client Results on Social Media?', 'a': 'Be very careful. Results can identify clients and may need disclaimers under your state\'s rules. Many defense firms leave them off social media entirely.'},
  {'q': 'How Should a Lawyer Respond to a Negative Review?', 'a': 'Briefly and in general terms, without confirming the person was a client or revealing anything about a case. Offer to talk privately.'},
  {'q': 'Does Social Media Help a Law Firm Rank on Google?', 'a': 'Mostly indirectly, through brand searches, mentions and consistent profiles. Your rankings are still built mainly on your website and Google Business Profile.'},
  {'q': 'Does CaseAuthority Manage Social Media for Defense Firms?', 'a': 'CaseAuthority is an SEO agency that specializes in law firms, including criminal defense firms. We focus on the website and local search work that social media supports.'},
 ],
 'related': ['criminal-defense-marketing', 'criminal-defense-content-marketing', 'local-seo-for-criminal-defense-lawyers', 'criminal-defense-marketing-agency'],
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(os.path.join(here, 'criminal', P['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', P['slug'])
