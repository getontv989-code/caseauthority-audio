#!/usr/bin/env python3
"""2026-12-10 estate post: Estate Planning Law Firm Marketing Budget: What Firms Spend. Keyword approved by Mash 2026-12-10 (~330/mo cluster, KD 14). Keyword first in slug, title, H1 and first sentence. Cost post: only published, sourced figures, labelled as estimates, with A Note on the Figures. No CaseAuthority prices.
GEO query fan-out (Google SERP PAA + AI Mode, 2026-12-10): how much should a law firm spend on marketing, marketing budget as a percent of revenue, the 70/20/10 rule, monthly spend by firm size (solo vs growing firm), acquisition cost per client vs matter value, where estate planning firms should spend (Google Business Profile, SEO and content, referrals, seminars, ads), how many firms have a marketing budget, how Google Ads budgets work, how to track whether the budget works.
Nearest live: blog/small-law-firm-marketing (tactics for small firms), blog/seo-vs-ppc-for-estate-planning-attorneys (channel choice), service pages estate-planning-marketing and estate-planning-advertising. No live page on the estate site covers budgets.
Figures: The CMO Survey 2026 Topline Report (fielded Jan 2026, 308 US companies), Gartner 2025 CMO Spend Survey press release (12 May 2025), Clio blog on small law firm marketing budgets (20 Jan 2022, reporting an ABA survey), Caring.com 2025 Wills and Estate Planning Study, Clio 2025 solo and small firm highlights, Google Business Profile FAQ (free), Google Ads Help average daily budget page. All opened 2026-12-09/10."""
import json, os
P = {
 'slug': 'estate-planning-law-firm-marketing-budget',
 'keyword': 'estate planning law firm marketing budget',
 'title': 'Estate Planning Law Firm Marketing Budget: What Firms Spend',
 'meta': 'Estate planning law firm marketing budget: what businesses and law firms spend, three ways to set your number, and where the money should go.',
 'h1': 'Estate Planning Law Firm Marketing Budget: What Firms Spend and How to Set Yours',
 'nav_label': 'Marketing Budget',
 'tag': 'Marketing Budgets',
 'date': '2026-12-10',
 'lead': "An estate planning law firm marketing budget is one of those numbers most attorneys never quite set. Marketing happens when there is time, money goes out when a vendor calls, and at the end of the year nobody is sure what it all cost or what it brought in. That is normal, and it is fixable. Estate planning is a steady, referral-driven practice where clients often take months to act, so the budget works a little differently from a practice where clients call in a crisis. Here is what published surveys say businesses spend, why estate planning is its own case, and a simple way to set a number you can defend.",
 'quick_answer': "There is little published data on estate planning firms alone, so most firms start from general benchmarks. The CMO Survey 2026 found US companies spend an average of 8.96% of revenue on marketing, with a median of 5%. Gartner's 2025 survey of mostly large companies put marketing budgets at 7.7% of revenue. Many law firms spend nothing formal at all: Clio reported in 2022 that an ABA survey found less than half (46%) of law firms and only 14% of solo attorneys had a marketing budget. A sensible approach is to pick a starting percentage of revenue, check it against what you can afford to spend to win one new client, then track results and adjust. These are estimates, not rules.",
 'takeaways': [
  ['Benchmarks Sit Around 5% to 9%.', 'US companies average 8.96%, median 5% (CMO Survey, 2026).'],
  ['Many Firms Have No Budget.', 'Only 14% of solo attorneys reported one (ABA survey, via Clio).'],
  ['Estate Clients Take Their Time.', '43% without a will just have not got around to it (Caring.com, 2025).'],
  ['Referrals Still Lead.', 'But referred clients still look you up online.'],
  ['Some Channels Are Free.', 'A Google Business Profile costs nothing to create.'],
  ['Track Every New Matter.', 'Know where each client came from before you spend more.'],
 ],
 'sections': [
  {'h2': 'What Do Businesses Spend on Marketing?',
   'answer': 'Broad surveys put marketing at roughly 5% to 9% of revenue, but they mostly describe larger companies, not small law firms.',
   'paras': [
    "There is very little published data on what estate planning firms spend on marketing. The numbers people quote usually come from surveys of businesses in general, so it helps to know where they come from.",
    "The CMO Survey, run by Duke University's Fuqua School of Business, asked US companies in January 2026 what share of revenue goes to marketing. The answer averaged 8.96% of company revenue, with a median of 5%. The median matters more here: half of the companies spent 5% or less.",
    "Gartner's 2025 CMO Spend Survey found that marketing budgets for 2025 remain flat at 7.7% of overall company revenue. Most of those respondents reported annual revenue of over $1 billion, so it describes big brands, not law practices.",
    "Treat these figures as a frame of reference, not a target. A small estate planning practice with strong referrals may need far less. A new firm trying to build a name in a busy city may need more for a few years.",
   ]},
  {'h2': 'How Many Law Firms Have a Marketing Budget at All?',
   'answer': 'Fewer than you might expect. Survey data reported by Clio suggests most solo attorneys have no formal marketing budget.',
   'paras': [
    "In a 2022 guide to marketing budgets for small law firms, Clio reported that, according to an American Bar Association survey, less than half (46%) of law firms and only 14% of solo attorneys reported having a marketing budget.",
    "That does not mean those firms spend nothing. It means the spending is not planned. A directory listing renews automatically, a seminar venue gets booked, someone pays for a few months of ads, and nobody adds it up.",
    "Simply writing a budget down puts you ahead of many firms. It forces you to list what you already spend, decide what is worth keeping and set aside money for the things that would actually bring in more clients.",
   ]},
  {'h2': 'Why Estate Planning Budgets Work Differently',
   'answer': 'Estate planning clients rarely act in a rush, many come by referral, and the work often leads to future matters. Budgets should reflect that.',
   'paras': [
    "A defense lawyer gets a call the night of an arrest. An estate planning lawyer often hears from someone who has been meaning to call for years. Caring.com's 2025 Wills and Estate Planning Study found that only 24% of respondents said they have a will, and 43% of those without one just haven't gotten around to it. Life events like health scares, retirement and new children are often what finally prompts action.",
    "That changes how marketing pays off. Someone may read your article on trusts in March, see your name again in a seminar listing in June, and call in October after a diagnosis in the family. Channels that keep your name in front of people over time, such as a strong website, helpful content, a good Google Business Profile and an email newsletter, often matter more than quick bursts of ads.",
    "Referrals matter a great deal too. Clio's 2025 highlights for solo and small firms report that 59% of solo and small firms report that referrals are their highest source of leads. Financial advisors, accountants, insurance agents and past clients send many estate planning matters. But a referred client usually looks you up before calling, so your online presence supports your referrals rather than competing with them.",
    "Finally, estate planning clients can bring more work later: plan updates, trust administration, probate for the family. That lifetime value is worth keeping in mind when you decide what you can spend to win one new client.",
   ]},
  {'h2': 'Three Ways to Set Your Marketing Budget',
   'answer': 'Use a percentage of revenue, a cost you can afford per new client, or a goal-based plan. The best approach uses all three as a cross-check.',
   'paras': [
    "There is no single right method. Most firms land on a sensible number by trying a few and seeing where they agree.",
    "A percentage of revenue. Pick a share of last year's revenue, or next year's target, and spend that. It is simple and keeps marketing in proportion to the practice. The published benchmarks above suggest a starting range, but your own history matters more.",
    "A cost per new client. Work out what a typical new estate planning client is worth to your firm, including likely future work, and decide what share of that you are willing to spend to win one. Multiply by the number of new clients you want. This method ties the budget to results, which makes it easier to judge later.",
    "A goal-based plan. List the specific things you want to achieve this year, such as ranking in two nearby towns, running four seminars, or rebuilding your website, then cost each one. This is the most practical method for a small firm, because it turns a vague number into a list of jobs.",
    "Here is an illustration with made-up numbers. Suppose a firm decides it can spend a tenth of the value of a new client to win one, and wants eight more new clients a month. The cost-per-client method gives it a monthly figure. If that figure lands close to its chosen percentage of revenue, both methods agree and it has a budget to work with. If they are far apart, that is a sign to revisit the goals.",
   ]},
  {'h2': 'What Is the 70/20/10 Rule in Marketing?',
   'answer': 'A planning habit, not a study: put most of the budget into what already works, some into promising ideas and a little into experiments.',
   'paras': [
    "The 70/20/10 rule is a common rule of thumb for splitting a marketing budget. Roughly 70% goes to channels you know work, 20% to newer channels that show promise, and 10% to small experiments. It is a planning habit, not a research finding, and the exact split matters less than the idea behind it.",
    "For an estate planning firm, the 70% might cover your website and search work, your Google Business Profile, referral partner relationships and seminars that already fill seats. The 20% might go to a newer channel, such as an email newsletter or short videos answering common questions. The 10% might test something new, such as a webinar for local financial advisors.",
    "The point is to protect what works while still learning. Review the split every quarter, and move money towards whatever is bringing in signed clients.",
   ]},
  {'h2': 'Where Should an Estate Planning Firm Spend?',
   'answer': 'On being found and trusted: a strong website and search presence, a complete Google profile, referral relationships, education, and targeted ads where they pay.',
   'paras': [
    "The table below sets out the channels estate planning firms use most, what each one costs you, and what it buys. It is a general comparison, not a ranking.",
    "{{table:estate-budget-channels}}",
    "Start with the free and low-cost basics. A Google Business Profile is free to create, and it is how your firm appears on Google Maps and in local results. Keep it complete, add photos, and ask happy clients for reviews.",
    "Then invest in being found when people search. Families researching wills, trusts, powers of attorney and probate often start online. Clear pages for each service and each area you serve, plus helpful articles that answer real questions, can keep working for years. Our article on [[a:blog/seo-vs-ppc-for-estate-planning-attorneys|SEO vs PPC for estate planning attorneys]] compares the two main search channels.",
    "Keep budget for relationships. Lunches with advisors, continuing education talks for accountants and seminars for the public are marketing costs too, and for many estate planning firms they are among the best performing ones.",
   ]},
  {'h2': 'A Sample Budget Split for a Solo Practice and a Growing Firm',
   'answer': 'A solo practice can lean on free channels and search. A growing firm usually adds paid search, more content and more events.',
   'paras': [
    "These two examples are illustrations, not recommendations. Every market and practice is different.",
    "A solo practice might spend most of its budget on its website and search presence, a smaller share on seminars and referral relationships, and a little on tools such as email newsletters and scheduling software. The Google Business Profile and reviews cost time rather than money. Paid ads might wait until the website and profile are in good shape.",
    "A growing firm with several attorneys might keep search and content as the largest share, add steady paid search for high-intent terms like living trust lawyer or probate attorney in its area, run seminars more often, and invest in video or email to stay in touch with past clients and referral partners.",
    "In both cases, keep a small reserve. Opportunities come up during the year, such as a local event, a community publication or a new referral partner, and it helps to have money set aside for them.",
   ]},
  {'h2': 'How Google Ads Budgets Work',
   'answer': 'You set an average daily budget. Google may spend more on some days, but not more than 30.4 times the daily budget in a month for most campaigns.',
   'paras': [
    "If you run Google Ads, it helps to understand how the budget works, because it does not behave like a fixed monthly bill. In Google Ads, you set an average daily budget for each campaign. On busy days Google can spend more than that, on quiet days less.",
    "Google Ads Help explains that your monthly spending limit is 30.4 times your average daily budget for most campaigns. Its own example: to spend $304 a month, set an average daily budget of $10, because there are about 30.4 days in an average month.",
    "That makes ads easy to start, pause and scale. But ads stop working the day the money stops, which is why many estate planning firms treat them as a top-up to search and referrals rather than the whole plan. Our article on [[a:blog/small-law-firm-marketing|small law firm marketing]] covers how a smaller practice can keep this balance.",
   ]},
  {'h2': 'How to Tell If Your Budget Is Working',
   'answer': 'Track every new matter back to its source, review costs and results each quarter, and move money towards what brings in signed clients.',
   'paras': [
    "A budget is only useful if you can see what it bought. The simplest tracking habit is also the most valuable: ask every new client how they found you, and record the answer next to the matter in your case management system.",
    "Add call tracking on your website, track form submissions, and use the insights in your Google Business Profile. Each quarter, add up what you spent on each channel and how many signed clients each one brought in. Divide one by the other, and you have a rough cost per new client for each channel.",
    "Expect some channels to look worse on paper than they are. A seminar attendee may also have found your website, and a referred client may have read three of your articles before calling. Look at the overall picture as well as the numbers, but let the numbers guide where next quarter's money goes.",
   ]},
  {'h2': 'A Note on the Figures',
   'answer': 'Every figure here is a published estimate from a named source. None of them is a rule for your firm.',
   'paras': [
    "The benchmarks in this article come from The CMO Survey 2026 Topline Report, fielded in January 2026 among US companies, and Gartner's 2025 CMO Spend Survey, whose respondents were mostly companies with over $1 billion in revenue. Neither looks at law firms specifically. The law firm budget figures come from a 2022 Clio article reporting an American Bar Association survey. Estate planning figures come from Caring.com's 2025 study and Clio's 2025 small firm highlights. The sample budgets and the example calculation are illustrations, not advice or forecasts.",
    "CaseAuthority is an SEO agency that specializes in law firms, including estate planning firms. We help firms decide where search fits in their budget and track what it brings in.",
    "This article is general marketing information, not legal, tax or financial advice. Lawyer advertising rules, including rules on seminars and referral relationships, vary by state. Google, Google Ads and Google Business Profile are trademarks of Google LLC, and Clio, Gartner, Caring.com and The CMO Survey are trademarks of their owners. CaseAuthority is not affiliated with any of these organizations. No agency can promise a ranking, a number of calls or a number of new clients.",
   ]},
 ],
 'faq': [
  {'q': 'How Much Should an Estate Planning Law Firm Spend on Marketing?', 'a': 'There is no single figure. General surveys put business marketing at roughly 5% to 9% of revenue. Check any percentage against what you can afford to spend to win one new client.'},
  {'q': 'What Percentage of Revenue Do Law Firms Spend on Marketing?', 'a': 'Published law firm data is thin. Clio reported in 2022 that an ABA survey found only 46% of law firms and 14% of solo attorneys had a marketing budget at all.'},
  {'q': 'What Is the 70/20/10 Rule for a Marketing Budget?', 'a': 'A rule of thumb: about 70% on proven channels, 20% on promising ones and 10% on experiments. It is a planning habit, not a research finding.'},
  {'q': 'What Marketing Works Best for Estate Planning Attorneys?', 'a': 'Most firms rely on referrals, a strong website and search presence, a complete Google Business Profile, seminars and helpful content, with ads as a top-up.'},
  {'q': 'How Do Google Ads Budgets Work for Law Firms?', 'a': 'You set an average daily budget. Google Ads Help says the monthly limit for most campaigns is 30.4 times that daily amount.'},
  {'q': 'How Do I Know If My Marketing Budget Is Working?', 'a': 'Record where every new client came from, then compare each channel\'s cost with the signed clients it brought in, every quarter.'},
  {'q': 'Can CaseAuthority Help Plan an Estate Planning Marketing Budget?', 'a': 'Yes. CaseAuthority is an SEO agency that specializes in law firms, including estate planning firms, and helps firms decide where search fits in their budget.'},
 ],
 'related': ['estate-planning-marketing', 'estate-planning-attorney-marketing', 'estate-planning-seo-company', 'estate-planning-advertising'],
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(os.path.join(here, 'estate', P['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', P['slug'])
