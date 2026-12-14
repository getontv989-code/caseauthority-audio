#!/usr/bin/env python3
"""2026-12-14 estate post: LinkedIn for Lawyers, written for estate planning attorneys. Keyword approved by Mash 2026-12-14 (linkedin for lawyers 260/KD21 $19.00, linkedin marketing for lawyers 110/KD24, Semrush US). Mash: niche in the title.
GEO query fan-out (Google SERP PAA + AI Overview, 2026-12-14): do lawyers need a LinkedIn profile, how to create a LinkedIn page for a law firm, what to put in a lawyer's headline and About section, what to post and how often, connecting with financial advisors and CPAs (referrals), recommendations and endorsements under bar rules, does LinkedIn help SEO, LinkedIn and AI answers, measuring results.
Nearest live: none on any site (estate footer only links CaseAuthority's own LinkedIn). Related: estate blog how-to-get-estate-planning-clients, estate-planning-seminars, marketing-to-seniors-for-estate-planning-attorneys.
Facts: LinkedIn About Us (1.4B+ members), Pew Research Center social media fact sheet (2026 survey: 31% of US adults use LinkedIn, 51% of college graduates, 32% of ages 50-64, 13% of 65+), both opened 2026-12-14. Catalog (verified earlier): Caring.com 2025 wills study (24%), Clio 2025 small firms (59% referrals), Google Organization structured data."""
import json, os
P = {
 'slug': 'linkedin-for-estate-planning-lawyers',
 'keyword': 'linkedin for lawyers',
 'title': 'LinkedIn for Lawyers: A Guide for Estate Planning Attorneys',
 'meta': 'LinkedIn for lawyers, written for estate planning attorneys: profile, headline, posts, referral partners, bar rules and how LinkedIn supports SEO.',
 'h1': 'LinkedIn for Lawyers: How Estate Planning Attorneys Can Use It to Win Referrals and Trust',
 'nav_label': 'LinkedIn',
 'tag': 'LinkedIn',
 'date': '2026-12-14',
 'lead': "LinkedIn for lawyers is usually sold as a way to find clients directly, and for estate planning attorneys that is mostly the wrong way to think about it. Few people open LinkedIn looking for someone to draft a trust. But the people who send estate planning attorneys their best clients are on it every day: financial advisors, accountants, insurance agents, elder care professionals and other lawyers. A clear profile and a steady habit of useful posts keep your name in front of them, and give anyone who checks you out a reason to pick up the phone.",
 'quick_answer': "For estate planning attorneys, LinkedIn works best as a referral and credibility tool. Write a profile that says plainly who you help and where, such as estate planning and probate for families in a named county. Connect with financial advisors, CPAs, insurance agents and elder law and family lawyers in your area. Post short, useful explanations of wills, trusts and probate a few times a month. Keep recommendations and claims within your state's bar rules, and link your profile to your website, because LinkedIn supports SEO mainly by confirming who you are and sending people to your site.",
 'takeaways': [
  ['Think Referrals, Not Cold Leads.', 'Advisors and CPAs are the audience that matters most.'],
  ['Write a Plain Headline.', 'Who you help, with what, and where.'],
  ['Post a Few Times a Month.', 'Short, useful explanations beat daily noise.'],
  ['Meet Referral Partners Offline Too.', 'LinkedIn starts the relationship; a coffee builds it.'],
  ['Mind the Bar Rules.', 'Recommendations and skills are still lawyer advertising.'],
  ['Point Everything to Your Website.', 'LinkedIn confirms who you are; your site wins the search.'],
 ],
 'sections': [
  {'h2': 'Why LinkedIn Matters for Estate Planning Attorneys',
   'answer': 'Many estate planning clients come through referrals, and the professionals who refer them are active on LinkedIn.',
   'paras': [
    "Estate planning is a referral-heavy practice. A client sits down with their financial advisor, their accountant raises a question about the family business, or an insurance agent mentions that a policy should sit inside a trust. The next step is often a name. Clio's research found that 59% of solo and small firms report that referrals are their highest source of leads, and estate planning firms tend to fit that pattern.",
    "LinkedIn is where many of those referral sources spend their working time. LinkedIn says it has more than 1.4 billion members worldwide, and Pew Research Center's 2026 survey found that 31% of U.S. adults use it, rising to 51% of college graduates. Advisors, accountants and other professionals are heavily represented in that group.",
    "There is also a direct benefit. When someone is referred to you, they often look you up before they call. A clear, current LinkedIn profile that matches your website reassures them they are in the right place.",
   ]},
  {'h2': 'Set Up a Profile That Says Who You Help',
   'answer': 'Use a clear photo, a headline that names your clients and area, an About section written for families, and consistent firm details.',
   'paras': [
    "Your profile is the part of LinkedIn that does the most work, so get it right before you post anything. Use a recent, professional photo, and keep your name exactly as it appears on your website and bar listing.",
    "The headline is the most important line. Many attorneys just write their job title. A better headline says who you help, with what and where. For example: Estate planning and probate attorney helping families in Maricopa County protect what they have built. It is clear to a referral partner and to the family they send to you.",
    "Write the About section for the people you want to reach, in plain language. Explain what you help with, such as wills, revocable trusts, powers of attorney, guardianship planning and probate, who you usually work with and how a first meeting works. Add your bar admissions, the areas you serve and a link to your website. Skip the legal jargon, and avoid claims like best or leading that your state's rules may not allow.",
    "If your firm has more than one attorney, create a LinkedIn company page for the firm as well, with the same name, address, phone number and website you use everywhere else. Ask each attorney to list the firm as their current employer, so the profiles and the page connect.",
   ]},
  {'h2': 'Who to Connect With',
   'answer': 'Financial advisors, CPAs, insurance agents, bankers, elder care professionals and lawyers in nearby practice areas, starting with people you already know.',
   'paras': [
    "Quality matters more than numbers. Five hundred random connections will do less for your practice than fifty local professionals who meet families at the moment they start thinking about a plan.",
    "Start with people you already know: past co-counsel, advisors you have worked with on a client's plan, your own accountant and banker. Then add local professionals whose clients overlap with yours: financial planners, CPAs, insurance agents, trust officers, elder care managers, real estate agents who handle estate sales, and lawyers in family law, elder law, business and tax.",
    "Send a short personal note with each request. Mention a shared client type or a local event rather than a sales pitch. Then turn the best connections into real relationships with a call or a coffee. LinkedIn opens the door; the relationship is built offline.",
    "Our guide on [[a:blog/how-to-get-estate-planning-clients|how to get estate planning clients]] covers referral partnerships in more detail.",
   ]},
  {'h2': 'What Should an Estate Planning Attorney Post?',
   'answer': 'Short, plain explanations of wills, trusts, probate and life events, written so an advisor would be happy to share them with a client.',
   'paras': [
    "The best LinkedIn posts for estate planning attorneys answer the questions advisors and their clients actually ask. What happens if someone dies without a will in your state? When does a revocable trust make sense? Who should be named as a guardian for young children? What changes after a divorce, a new grandchild or the sale of a business?",
    "Most people have not done this work yet. Caring.com's 2025 study found that only 24% of respondents said they have a will. That gap is a useful theme for posts, because advisors see it in their own clients every week.",
    "Write each post for two readers at once: the professional who sees it, and the client they might forward it to. Keep it short, one idea per post, with a plain takeaway. Longer guides belong on your website, with the LinkedIn post linking to them, so the reader ends up on your site.",
    "Life events make good hooks: tax season, the start of the school year, retirement, a move, a new baby. So do local topics, such as changes to your state's probate process or a seminar you are running. Our article on [[a:blog/estate-planning-seminars|estate planning seminars]] covers how to promote those.",
   ]},
  {'h2': 'How Often Should You Post on LinkedIn?',
   'answer': 'Two to four useful posts a month is enough for most attorneys, plus a few thoughtful comments on posts from referral partners each week.',
   'paras': [
    "Consistency matters more than frequency. A post every week or two, kept up for a year, builds more recognition than daily posting that stops after a month.",
    "Commenting counts too. A thoughtful comment on a financial advisor's post about retirement planning, adding a short point about beneficiary designations, puts your name in front of their audience as well as yours. Ten minutes a few times a week is enough.",
    "Batch the work. Write four posts in one sitting at the start of the month and schedule them. Keep a running list of questions from client meetings, which is the easiest source of topics you will ever have.",
   ]},
  {'h2': 'Recommendations, Skills and the Bar Rules',
   'answer': 'A LinkedIn profile can count as lawyer advertising. Keep claims accurate, be careful with words like specialist, and check your state\'s rules on recommendations.',
   'paras': [
    "Your LinkedIn profile is a public statement about your services, so many state bars treat it as advertising. The general principle is the same as on your website: do not make false or misleading claims, and do not create expectations about results you cannot back up.",
    "A few LinkedIn features need care. The specialist label is restricted in many states unless you hold a recognized certification, so think twice before listing estate planning as a specialty in a headline or skill. Recommendations from clients can work like testimonials, which some states regulate. And endorsements of skills from people who have never worked with you can look like claims you have not earned.",
    "Confidentiality still applies. Do not mention clients, their families or their assets in posts, even in passing, without clear permission, and be careful with stories that could identify someone in a small community.",
    "Your state bar's website is the place to check. Many bars have published guidance on social media and LinkedIn for lawyers.",
   ]},
  {'h2': 'Does LinkedIn Help SEO and AI Search?',
   'answer': 'Indirectly. LinkedIn confirms who you are, can rank for your name and sends people to your site. Your website still does most of the ranking work.',
   'paras': [
    "LinkedIn will not lift your practice pages up Google's results by itself. Links in posts and profiles generally do not pass ranking value the way an editorial link from a local news site would.",
    "It still helps in practical ways. Your LinkedIn profile often ranks on the first page when someone searches your name, which is exactly the search a referred client runs. Posts that link to guides on your site bring visits from people who are likely to read and share them. And consistent details across LinkedIn, your website and your Google Business Profile make it easier for search engines and AI tools to match them all to the same attorney.",
    "You can make that link explicit on your own site. Adding your LinkedIn profile and company page to your website's structured data, using the sameAs property, can help Google better understand your organization and connect your profiles to your firm.",
    "AI answers draw on what is published about you across the web. A clear LinkedIn profile that matches your site gives those tools accurate information to repeat. The ranking work itself still happens on your website, which is what our [[a:digital-marketing-for-estate-planning-lawyers|digital marketing for estate planning lawyers]] service focuses on.",
   ]},
  {'h2': 'Measuring Whether LinkedIn Is Worth Your Time',
   'answer': 'Track referrals from LinkedIn connections, profile views from local professionals and visits to your site from LinkedIn. Ignore vanity numbers.',
   'paras': [
    "LinkedIn will show you impressions, reactions and follower counts. They are fine as a rough sign that posts are being seen, but they do not tell you whether LinkedIn is bringing clients.",
    "Measure what matters instead. Ask every new client how they heard about you, and note when a referral came from someone you met or stayed in touch with through LinkedIn. Add UTM tags to the links you share so visits from LinkedIn show up in your website analytics. Watch who views your profile: a steady stream of local advisors and accountants is a good sign.",
    "Review every quarter. If referrals from your LinkedIn network are growing, keep going. If not, look at who you are connected with and what you are posting before you give up on the channel.",
   ]},
  {'h2': 'A 30-Minute-a-Week LinkedIn Routine',
   'answer': 'Fix the profile once, then spend half an hour a week posting, commenting and reaching out to one or two local professionals.',
   'paras': [
    "You do not need hours a day. Once your profile is done, a short weekly routine is enough for most estate planning attorneys.",
    "Ten minutes: publish or schedule one useful post. Ten minutes: comment on three or four posts from referral partners or local professionals. Ten minutes: send one or two personal connection requests or follow-up messages to local advisors, and suggest a coffee to one of them each month.",
    "Keep it up for six months before you judge it. Referral relationships take time, but they tend to last.",
    "CaseAuthority is an SEO agency that specializes in law firms, including estate planning firms. We focus on the website and local search side that your LinkedIn profile points people to, and we are happy to look at how your firm shows up when someone searches your name.",
    "This article is general marketing information, not legal or ethics advice. Lawyer advertising, testimonial and specialist rules vary by state, so check with your state bar. Figures come from the named sources as published. LinkedIn is a trademark of LinkedIn Corporation, Google is a trademark of Google LLC, and Caring.com and Clio are trademarks of their owners. CaseAuthority is not affiliated with any of these companies. No agency can promise a ranking, a number of referrals or a number of new clients.",
   ]},
 ],
 'faq': [
  {'q': 'Do Lawyers Need a LinkedIn Profile?', 'a': 'It is not required, but for estate planning attorneys it is useful. Referral partners and referred clients often check LinkedIn before they get in touch.'},
  {'q': 'How Do I Create a LinkedIn Page for a Law Firm?', 'a': 'Create a company page with the same firm name, address, phone number and website you use everywhere else, then ask each attorney to list the firm as their employer.'},
  {'q': 'What Should an Estate Planning Attorney Post on LinkedIn?', 'a': 'Short, plain explanations of wills, trusts, probate and life events, written so a financial advisor would be comfortable sharing them with a client.'},
  {'q': 'How Often Should a Lawyer Post on LinkedIn?', 'a': 'Two to four useful posts a month is enough for most attorneys, plus regular comments on posts from referral partners.'},
  {'q': 'Can Lawyers Accept LinkedIn Recommendations?', 'a': 'Often, but recommendations can work like testimonials, which some states regulate. Check your state bar\'s guidance first.'},
  {'q': 'Does LinkedIn Help a Law Firm\'s SEO?', 'a': 'Indirectly. Your profile can rank for your name, posts can send visitors to your site, and consistent details help search engines and AI tools identify you.'},
  {'q': 'Does CaseAuthority Work With Estate Planning Firms?', 'a': 'Yes. CaseAuthority is an SEO agency that specializes in law firms, including estate planning firms, and focuses on the website and local search side.'},
 ],
 'related': ['estate-planning-marketing', 'estate-planning-attorney-marketing', 'digital-marketing-for-estate-planning-lawyers', 'estate-planning-marketing-agency'],
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(os.path.join(here, 'estate', P['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', P['slug'])
