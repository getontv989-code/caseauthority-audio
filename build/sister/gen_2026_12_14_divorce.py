#!/usr/bin/env python3
"""2026-12-14 divorce post: Law Firm Marketing Plan for Divorce Lawyers. Keyword approved by Mash 2026-12-14 (law firm marketing plan 590/KD9, legal marketing plan 70/KD15, Semrush US). Mash: niche in the title. Keyword first in slug, title, H1 and first sentence.
GEO query fan-out (Google SERP PAA + AI Overview, 2026-12-14): how to write a law firm marketing plan, what a marketing plan should include, goals and KPIs, target clients, budget, effective marketing ideas for a law firm, channel mix (SEO, Google Business Profile, referrals, ads), seasonal timing, how long to see results, how to measure, one-page plan template.
Nearest live: family-law-marketing (service page), blog/family-law-marketing-ideas (ideas list, not a plan), blog/divorce-attorney-advertising (paid channels), blog/family-law-ppc. Estate blog estate-planning-law-firm-marketing-budget is about budget size, other site.
Facts (catalog, verified earlier): Clio 2025 Legal Trends (59% referrals), Clio blog marketing budget (46%/14%), UW divorce filing seasonality (March/August), Google local ranking factors, Google Business Profile free. No CaseAuthority prices."""
import json, os
P = {
 'slug': 'law-firm-marketing-plan-for-divorce-lawyers',
 'keyword': 'law firm marketing plan',
 'title': 'Law Firm Marketing Plan for Divorce Lawyers: A 12-Month Plan',
 'meta': 'A law firm marketing plan for divorce lawyers: goals, ideal clients, budget, channels and a month-by-month calendar built around SEO and referrals.',
 'h1': 'Law Firm Marketing Plan for Divorce Lawyers: A Simple 12-Month Plan Built Around SEO',
 'nav_label': 'Marketing Plan',
 'tag': 'Marketing Plans',
 'date': '2026-12-14',
 'lead': "A law firm marketing plan sounds like something only big firms need, but divorce lawyers often get the most out of one. Family law clients rarely shop for a lawyer until they need one, the timing of that need follows a pattern through the year, and the firms that win are usually the ones that kept showing up steadily instead of spending in bursts. A plan does not need to be long. One page that says who you want to reach, how they will find you, what you will spend and how you will know it worked is enough to stop the drift from one shiny idea to the next.",
 'quick_answer': "A good marketing plan for a divorce firm fits on one page. Set one or two goals in signed cases, not likes. Describe the clients you want, such as contested custody or high-asset divorce, and where they look for help. Choose a small mix of channels, usually SEO and your Google Business Profile for steady visibility, referrals from past clients and other professionals, and paid ads where you need speed. Set a monthly budget and a calendar that plans around the times of year when divorce filings tend to rise. Then review results every month and adjust once a quarter.",
 'takeaways': [
  ['Fit the Plan on One Page.', 'Goals, clients, channels, budget and calendar. Nothing more.'],
  ['Set Goals in Signed Cases.', 'Traffic and likes are signals, not goals.'],
  ['Pick Your Ideal Cases.', 'Custody, high-asset, mediation: each needs its own pages.'],
  ['Build on SEO and Referrals.', 'They compound. Ads fill gaps while they grow.'],
  ['Plan Around the Calendar.', 'Filings tend to rise in March and August (UW study).'],
  ['Review Monthly, Change Quarterly.', 'Give each channel time before you judge it.'],
 ],
 'sections': [
  {'h2': 'Why Divorce Firms Need a Written Marketing Plan',
   'answer': 'Without a plan, marketing follows whatever sales call came last. A written plan keeps spend steady, focused and measurable.',
   'paras': [
    "Many family law firms market by reaction. A slow month leads to a quick ad campaign. A vendor calls with a directory listing, and it sounds reasonable. A colleague mentions video, so the firm films a few clips and then stops. None of it is wrong on its own, but together it rarely adds up to anything.",
    "Planning is also less common than you might expect. Clio has reported that less than half (46%) of law firms and only 14% of solo attorneys reported having a marketing budget. A firm that simply writes down a budget and a few goals is already ahead of many of its competitors.",
    "A plan also protects you from the biggest risk in family law marketing: stopping too soon. SEO and referral work take months to build, and a written plan with a twelve-month view makes it far easier to stay the course.",
   ]},
  {'h2': 'Start With Goals You Can Count',
   'answer': 'Set one or two goals in signed cases or consultations per month, with a starting baseline, and decide how you will track them.',
   'paras': [
    "The goal of a marketing plan is more of the right clients, so write your goals in those terms. For example: six more paid consultations a month for contested custody cases within a year, or two more high-asset divorce clients a quarter.",
    "Write down where you are starting from. How many consultations did you book last month? How many became clients? Where did they come from? If you do not know, the first goal of the plan is to find out, by adding a source question to intake and tracking calls from your website.",
    "Traffic, rankings, followers and impressions are still useful. Treat them as early signals that something is moving, not as the goal. A family law firm can double its website visits and sign no extra clients if the new visitors are in the wrong county or looking for free forms.",
   ]},
  {'h2': 'Who Are Your Ideal Divorce Clients?',
   'answer': 'Name the case types and client situations you want more of, and note how those people search and who they ask for advice.',
   'paras': [
    "Family law covers a lot of ground, and the people behind each case type look for help in different ways. A parent in a custody dispute, a spouse in a high-asset divorce, a couple looking for mediation and a client needing a modification years later all search differently and trust different sources.",
    "For each case type you want more of, write two or three lines. Who is the client, roughly? What do they search for, in their own words? Who else do they ask, such as a therapist, a financial advisor or a friend who went through it? What worries them most: cost, their children, privacy, speed?",
    "Those notes shape everything else in the plan. They tell you which pages your website needs, which referral partners to meet and what your content should answer. A plan that tries to reach everyone in family law tends to reach no one in particular.",
   ]},
  {'h2': 'Choose a Small Mix of Channels',
   'answer': 'Most divorce firms do best with SEO and a strong Google Business Profile at the core, referrals alongside, and paid ads where speed matters.',
   'paras': [
    "You do not need every channel. You need a few that fit your goals, your budget and the time you have. The table below compares the channels most divorce firms use.",
    "{{table:divorce-plan-channels}}",
    "SEO and your Google Business Profile usually form the core, because people looking for a divorce lawyer search for one, and those results keep working without a cost per click. Google says local results are mainly based on relevance, distance and popularity, which is why reviews, accurate details and strong local pages matter so much. Creating a Google Business Profile is free, so there is no reason to leave it half finished.",
    "Referrals belong in the plan too. Clio's research found that 59% of solo and small firms report that referrals are their highest source of leads. For divorce firms, the best referral sources are often therapists, financial advisors, accountants and lawyers in other practice areas. Put a few named meetings or lunches into the plan each quarter, rather than hoping referrals arrive on their own.",
    "Paid ads can fill gaps while SEO builds, or support a case type you want to grow quickly. Our guide to [[a:blog/family-law-ppc|PPC for family law firms]] covers how to keep that spend focused.",
   ]},
  {'h2': 'Set a Budget You Can Keep for a Year',
   'answer': 'Choose a monthly amount you can sustain for twelve months, split it between long-term and short-term channels, and hold a little back for testing.',
   'paras': [
    "There is no single right budget for a family law firm. It depends on your market, your case types and how fast you want to grow. What matters most in a plan is that the number is realistic for a full year, because the channels that work best for divorce firms reward consistency.",
    "A simple way to build the budget is to start from case value. Estimate what a typical new client in your target case type is worth to the firm, decide what share of that you are comfortable spending to win one, and multiply by the extra clients your goal calls for. That gives you a working monthly figure to test against what channels actually cost.",
    "Then split it. Put most of the budget into the steady channels that compound, such as SEO and your website. Keep a smaller share for channels that bring faster results, such as ads, and a small amount for testing something new each quarter. Write the split into the plan so it does not drift.",
   ]},
  {'h2': 'Plan the Year Around When Divorces Happen',
   'answer': 'Divorce filings tend to rise in March and August. Build your content and campaigns in the months before those peaks.',
   'paras': [
    "Family law has a calendar that most practice areas do not. A University of Washington study of divorce filings in Washington state looked at filings from 2001 to 2015 and found that they consistently peaked in March and August, the periods following the winter and summer holidays. Your own data may differ, but it is a useful starting point.",
    "That has a practical use in a plan. SEO content takes time to be found and ranked, so publish your most important pages and guides well before the busy months, not during them. Ask for reviews and refresh your Google Business Profile ahead of the peaks. If you use ads, consider raising the budget slightly in the weeks when people are most likely to be looking.",
    "A simple twelve-month calendar might look like this. January and February: refresh core pages, publish guides on starting a divorce and custody basics, and push for reviews. March and April: watch intake closely and keep ads running if they work. May to July: build referral relationships and publish summer custody and school-year content. August and September: second peak. October to December: holiday custody content, year-end planning and next year's plan.",
    "Our post on [[a:blog/divorce-month|divorce month]] looks at the January question in more detail.",
   ]},
  {'h2': 'What Content Should the Plan Include?',
   'answer': 'One strong page per case type and location, answers to the questions clients ask in consultations, and a steady flow of updates, all reviewed by an attorney.',
   'paras': [
    "Content is where most divorce firms either win or lose in search. The plan should list the pages you need, in order of priority, and a realistic pace for adding to them.",
    "Start with one strong page for each case type you want, such as contested divorce, uncontested divorce, child custody, child support, spousal support and mediation, and one page for each city or county you serve. Each page should answer the questions people ask before they call, in plain language, with your state's rules described accurately.",
    "Then add articles that answer specific questions from consultations. How long does a divorce take in your state? Who keeps the house? How is custody decided? A few strong answers a month will do more than daily short posts. Our guide to [[a:blog/website-content-for-divorce-attorneys|website content for divorce attorneys]] covers what those pages need.",
    "Family law content needs care. Some readers are in unsafe situations, so make sure pages that discuss leaving a partner include safety resources such as the National Domestic Violence Hotline, and have an attorney review every page for accuracy before it goes live.",
   ]},
  {'h2': 'How to Measure the Plan Each Month',
   'answer': 'Track consultations and signed cases by source, plus a few leading signals like calls, form fills and map visibility. Review monthly, change quarterly.',
   'paras': [
    "Keep the monthly review short. One sheet with the same numbers every month is enough: new consultations, new signed clients, where each one came from, calls and forms from the website, Google Business Profile calls and direction requests, and your ranking or map position for a handful of key searches.",
    "Judge each channel on the right timeline. Ads can be judged in weeks. SEO, content and referral relationships usually need several months before you can tell whether they are working. Agree on that before you start, so a quiet second month does not end a plan that would have paid off in month six.",
    "Once a quarter, look at the whole picture and make changes: more budget to what is working, less to what is not, and one new test. Write the changes into the plan so you can see how it evolved by the end of the year.",
    "If you work with an agency, its monthly report should line up with your sheet. If it only shows traffic and rankings, ask for calls, consultations and cases.",
   ]},
  {'h2': 'A One-Page Plan You Can Copy',
   'answer': 'Goals, ideal clients, channels, budget, calendar and measures. Fill in each line, then put the page somewhere you will see it every month.',
   'paras': [
    "Here is the whole plan in a form you can copy into a document and fill in this week.",
    "Goals: one or two numbers in consultations or signed cases, with today's baseline. Ideal clients: the case types you want more of, and two lines on each. Channels: SEO and Google Business Profile as the core, named referral partners, and any paid channel with its purpose. Budget: a monthly figure you can keep for twelve months, split between steady and fast channels, with a small test amount.",
    "Calendar: the pages and guides to publish before March and August, the months to push reviews, and the quarters for referral meetings. Measures: the one-sheet monthly report and the quarterly review date.",
    "CaseAuthority is an SEO agency that specializes in law firms, including family law firms. Much of the work in this plan, from case type pages to local visibility and reporting, is the work we do, and we are happy to review your plan with you.",
    "This article is general marketing information, not legal or ethics advice. Lawyer advertising and referral rules vary by state, so check with your state bar before paying for or rewarding referrals. Figures come from the named sources as published. Google and Google Business Profile are trademarks of Google LLC, and Clio is a trademark of its owner. CaseAuthority is not affiliated with Google or Clio. No agency can promise a ranking, a number of calls or a number of new clients.",
   ]},
 ],
 'faq': [
  {'q': 'What Should a Law Firm Marketing Plan Include?', 'a': 'Goals in consultations or signed cases, your ideal clients, the channels you will use, a monthly budget, a twelve-month calendar and how you will measure results.'},
  {'q': 'How Do I Write a Marketing Plan for a Divorce Firm?', 'a': 'Start with a baseline of where clients come from today, set one or two goals, describe the cases you want, choose a few channels and fit it all on one page.'},
  {'q': 'How Much Should a Family Law Firm Spend on Marketing?', 'a': 'There is no single right figure. Work back from what a new client is worth to your firm and how many more you want, then choose an amount you can keep for a year.'},
  {'q': 'What Are Effective Marketing Ideas for a Divorce Law Firm?', 'a': 'Strong case type pages, a complete Google Business Profile with genuine reviews, referral relationships with therapists and advisors, and helpful content that answers real client questions.'},
  {'q': 'When Is the Busiest Time of Year for Divorce Lawyers?', 'a': 'A University of Washington study found divorce filings rose in March and August. Prepare content and campaigns in the months before those peaks.'},
  {'q': 'How Long Does a Law Firm Marketing Plan Take to Work?', 'a': 'Ads can show results in weeks. SEO, content and referrals usually take several months, so plan for at least a year.'},
  {'q': 'Can CaseAuthority Help With a Family Law Marketing Plan?', 'a': 'Yes. CaseAuthority is an SEO agency that specializes in law firms, including family law firms, and we can review your plan and handle the SEO side.'},
 ],
 'related': ['family-law-marketing', 'family-law-seo', 'local-seo-for-divorce-lawyers', 'divorce-lawyer-marketing'],
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(os.path.join(here, 'divorce', P['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', P['slug'])
