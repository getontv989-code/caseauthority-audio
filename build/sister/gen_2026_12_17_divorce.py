#!/usr/bin/env python3
"""2026-12-17 divorce post: Family Law SEO Pricing. Keyword, H1, slug, title and outline from Mash's brief (17 Dec).
Our research: 16 US agency pages that publish their own law firm (3 of them family law specific) SEO prices, all read 17 Dec 2026.
Agencies anonymised as A to P per the brief; the URL list is kept in the thread delivery, not on the page.
GEO query fan-out: ChatGPT (search on, temporary chat, 17 Dec) search_queries read from the response stream for 3 buyer questions,
Google PAA (What is the typical cost of SEO for a law firm? How much does SEO usually cost?) and autocomplete
(law firm seo pricing, how much do seo companies charge), plus the brief's seed queries.
Facts linked on the page: Google Search Central Do you need an SEO; Google spam policies (link spam); Google Business Profile local ranking.
No CaseAuthority prices, traffic, rankings or GSC numbers."""
import json, os
P = {
 'slug': 'family-law-seo-pricing',
 'keyword': 'family law SEO pricing',
 'title': 'Family Law SEO Pricing: Where Your Monthly Money Goes',
 'meta': 'Family law SEO pricing from 16 agencies\' published price pages: monthly ranges, setup fees, contract terms and what each retainer includes.',
 'h1': 'Family Law SEO Pricing: We Compared 16 Agencies\' Published Prices. Here\'s What You\'re Really Paying For',
 'nav_label': 'Family Law SEO Pricing',
 'tag': 'Budget',
 'date': '2026-12-17',
 'lead': "Family law SEO pricing is hard to judge because most agencies only give a number after a sales call. So we went looking for the ones that publish their prices. On 17 December 2026 we read 16 US agency pages that list their own monthly SEO prices for law firms, three of them written for family and divorce firms. Entry plans started at $200 a month and the highest published starting price was $20,000. The spread is not random. It follows the number of offices, the amount of content and links, and how much tracking you get back.",
 'quick_answer': "Across the 16 agency price pages we read, the cheapest plan at each agency started between $200 and $5,000 a month. The middle of those entry prices fell between $849 and $997, and 11 of the 16 agencies had a plan under $2,000. Top tiers ran to $7,500, $15,000 and $20,000 a month. The price mostly rises with the number of offices, the volume of pages and links each month, the competition in your city and how much reporting you get. For a small family law firm, compare what each plan delivers every month, the contract term and whether the report shows consultations, not only rankings.",
 'takeaways': [
  ['Most Entry Plans Sit Under $2,000.', '11 of the 16 agencies had a plan below that line.'],
  ['The Range Is Wide.', 'Published entry prices ran from $200 to $5,000 a month.'],
  ['Offices and Output Drive the Price.', 'More locations, pages and links cost more.'],
  ['Setup Fees Are Rarely Published.', 'Four pages said none. Eleven said nothing.'],
  ['Contract Terms Vary.', 'From month to month to a six month minimum.'],
  ['Judge Value by Consultations.', 'Only a few plans promised reporting past rankings and calls.'],
 ],
 'sections': [
  {'h2': 'How Much Does Family Law SEO Cost per Month?',
   'answer': 'Among 16 agencies that publish prices, entry plans started between $200 and $5,000 a month, and most had a plan under $2,000. Larger plans ran from about $3,000 to $20,000.',
   'paras': [
    "Family law SEO pricing on published price pages clusters at the low end. Of the 16 agencies we read, 11 had at least one plan under $2,000 a month. The cheapest plans at each agency, sorted from low to high, had a middle point between $849 and $997 a month.",
    "That does not mean a small divorce firm should expect to pay under $1,000. It means that is where many advertised starting plans sit. The starting plan is usually the smallest scope: one office, one Google Business Profile, a few pages or posts a month and a basic report.",
    "At the top, published tiers reached $7,500, $15,000 and, at one agency, a starting price of $20,000 a month. Those plans are written for firms with several offices, several practice areas or a crowded big-city market. The three pages written for family law firms started at $750, $800 and $2,200 a month.",
   ]},
  {'h2': 'Our Research: 16 Published Price Pages Side by Side',
   'answer': 'We read every US agency page we could find that lists its own law firm SEO prices, then recorded price, setup fee, contract term and the deliverables each page names.',
   'paras': [
    "Most SEO agencies do not publish prices. We searched Google and ChatGPT for law firm and family law SEO pricing pages and kept only pages where an agency states its own monthly price for SEO work for law firms. Pages that only quoted market ranges or surveys were left out, and so were website-only and ads-only price lists.",
    "That left 16 agencies. Three of the pages were written for family law or divorce firms. The rest cover law firms in general, and several name family law among the practice areas they serve. Every page was read on 17 December 2026, and the table below records what each page says, not what we assume. Where a page does not mention a setup fee or a contract term, the table says not stated.",
    "We have not named the agencies. The goal is to show what the market publishes, not to rank or promote anyone. Prices change, so treat the table as a snapshot.",
    "{{table:divorce-seo-pricing-16}}",
   ]},
  {'h2': 'What Pushes the Price Up or Down?',
   'answer': 'The number of offices, the monthly volume of pages and links, how competitive your city is and how many practice areas you want covered.',
   'paras': [
    "The published plans make the price drivers easy to see because the tiers change only a few things at a time.",
    "Offices come first. One agency adds $1,100 a month for each extra office. Another charges $800 a month for each extra Google Business Profile. A third prices its tiers by the number of locations covered. For a family law firm with two or three offices, that alone can double the bill.",
    "Output comes next. Tiers at one agency move from 6 to 12 to 20 articles a month. Another moves from 4 to 8 articles and from 4 to 8 links. A third moves from 4 to 6 pages a month up to 15 or more. When the price rises, check that the work rises with it.",
    "Competition and scope matter too. Several pages separate plans for one city from plans for bigger metro markets, and one agency moves from one practice area to two or three as you go up a tier. A divorce firm in a city with many competing family law firms will usually be quoted more than a firm in a smaller market, because it takes more pages, reviews and links to stand out.",
   ]},
  {'h2': 'Are Setup Fees and Long Contracts Normal?',
   'answer': 'Not on these pages. Four said there is no setup fee, one charges a $500 audit it credits back, and the rest are silent. Terms ranged from month to month to a six month minimum.',
   'paras': [
    "Setup fees were rarely published. Four of the 16 pages said there is no setup fee. One charges a $500 audit and takes it off the first month if you continue within 30 days. The other 11 did not mention setup fees at all, so ask before you sign.",
    "Contract terms were mixed. Six pages described month to month service or no long-term contract. Four set a minimum: two at three months and two at six months, with one of those asking for 12 months on its top tier. Six did not state a term.",
    "A minimum term is not a red flag by itself. SEO takes time, and an agency that front-loads setup work may want a few months to show results. What matters is that you know the term, the notice period and what you keep if you leave. Our article on [[a:blog/seo-contract|what to look for in an SEO contract]] covers the clauses in detail, so this piece sticks to price.",
   ]},
  {'h2': 'Local SEO vs Full SEO: How Much Cheaper Is Local Only?',
   'answer': 'On these pages, local-only plans started around $750 to $1,250 a month, while full plans at the same agencies started higher, often $1,500 to $3,600.',
   'paras': [
    "Local SEO focuses on your Google Business Profile, directory listings, reviews and the pages that help you show in the map results for searches like divorce lawyer near me. Full SEO adds more content, links and technical work aimed at the regular results and wider searches.",
    "Several agencies price the two separately. One family law page sells a local plan at $800 a month and moves to $3,000 or more for wider campaigns. Another agency sells local plans at $1,250 and $1,850 on one page, while its full plans start at $3,600. A third lists local SEO from $750 and a competitive plan from $1,500.",
    "For many family law firms, local search is where most new clients come from, because people want a lawyer who knows their county court. Google's own help page says local results are mainly based on relevance, distance and popularity, and it is clear that there's no way to request or pay for a better local ranking on Google. A local plan can be the right start if your website is already in good shape. If your site has thin practice pages or technical problems, a local-only plan may leave those untouched.",
   ]},
  {'h2': 'What Should a Monthly Family Law SEO Retainer Include?',
   'answer': 'A set amount of new or improved pages, Google Business Profile work, listings and reviews, technical fixes when needed, some link earning and a report that ties work to calls and consultations.',
   'paras': [
    "The deliverables that appeared most often on these pages were content, Google Business Profile work, directory citations, technical fixes and a regular report. Most plans named a number of articles or pages per month. Most named Google Business Profile management. About two thirds named directory or citation work.",
    "For a divorce or custody practice, useful monthly content usually means pages that answer real client questions for your area: how custody is decided in your county, what an uncontested divorce costs, how spousal support works in your state. A retainer that delivers four of those a month is often worth more than one that delivers twelve generic blog posts.",
    "Ask how each deliverable is counted. Is a page new, or an edit? Who writes it, and does a lawyer review it? Are links earned from real local or legal sites, or bought in bulk? Does the report show which pages brought calls and consultations? If the answers are vague, the price is hard to judge.",
   ]},
  {'h2': 'Why Do Some Plans Cost $200 and Others $20,000?',
   'answer': 'Scope, labor and method. Higher plans pay for more offices, more original content and earned links. Very low plans with very large link counts deserve close questions.',
   'paras': [
    "The cheapest plan we read cost $200 a month and listed more than 120 backlinks a month, plus blog posts and a press release. The most expensive started at $20,000 a month for firms competing in several large markets. Both are published, real offers. They are simply not the same product.",
    "Good family law content takes time to write and review, and earned links from local and legal sources take outreach. That labor is most of what you pay for. When a plan promises a very large number of links for a small fee, ask where the links come from. Google's spam policies list buying or selling links for ranking purposes as link spam, including exchanging money for links, or posts that contain links.",
    "At the other end, a large retainer is only worth it if the work fits your market. A solo divorce lawyer in a mid-sized city may not need what a five-office firm in a major metro needs. Pay for the scope you can use.",
   ]},
  {'h2': 'Red Flags in a Family Law SEO Quote',
   'answer': 'Guaranteed rankings, vague deliverables, no access to your own accounts, reports that stop at rankings and fees that are hard to find in writing.',
   'paras': [
    "Guaranteed rankings top the list. Google's guidance on hiring an SEO says it plainly: No one can guarantee a #1 ranking on Google. If a quote promises first place, Google itself advises you to find someone else.",
    "Vague deliverables come next. A quote should say what you get each month in numbers you can check: pages, profile updates, listings, links and reports. Prices without scope make comparison impossible.",
    "Watch for ownership problems too. Your website, Google Business Profile, analytics and Search Console should be in your firm's name, with the agency added as a user. Then look at the report. If it shows rankings and traffic but never calls, form fills or consultations, you cannot tell whether the money is working.",
    "Finally, get every fee in writing before you start: setup, monthly, extra offices, content add-ons and anything billed separately. Eleven of the 16 pages we read did not mention setup fees at all.",
   ]},
  {'h2': 'How to Judge Value: Calls, Consultations and Signed Clients',
   'answer': 'Compare the monthly cost with the consultations and signed matters the work produces over six to twelve months, using your own fees and close rate.',
   'paras': [
    "Rankings and traffic are early signs, but they do not pay the rent. The useful question is how many new consultations and signed clients the SEO work brings in, and what each one is worth to your firm.",
    "You can work it out with your own numbers. Take the monthly SEO cost and divide it by the average fee your firm collects on a typical family law matter after costs. That tells you how many new matters a month the work needs to bring in to pay for itself. Then check your close rate: if you sign about one in three consultations, you need roughly three times that many consultations from search.",
    "Only a few of the plans we read promised reporting that goes that far. One reports consultations by source. Two say they report signed cases or matters. Many stop at rankings, traffic and calls. When you compare quotes, ask each agency to show a sample report and how it connects search to consultations. Google suggests asking any SEO how they measure success and in what timeframe.",
    "Give it time. SEO for a family law firm builds over months, not weeks, and early months often go to fixing the site and the profile. A fair test is whether consultations from organic search and maps are trending up across two quarters.",
   ]},
  {'h2': 'Questions to Ask Before You Accept a Price',
   'answer': 'What exactly happens each month, who does it, what is the term and notice, what do I own, and how will you show consultations from search?',
   'paras': [
    "Use the table and checklist below to put quotes side by side. Ask every agency the same questions, in writing, and compare the answers rather than the headline price.",
    "What will you deliver each month, in numbers? Who writes the content, and will a lawyer at our firm review it? How many offices and Google Business Profiles does this price cover? Is there a setup fee? What is the minimum term and notice period? Who owns the website, content and accounts if we part ways? What does the monthly report include, and does it show calls and consultations by source? How do you earn links? What results do you expect, and in what timeframe?",
    "CaseAuthority is an SEO agency that specializes in law firms, including family law firms. Our free audit looks at your website, your Google Business Profile and the searches in your area, so you know what scope your firm actually needs before you compare prices. Our [[a:family-law-seo|family law SEO]] page explains how we approach that work.",
    "If you are also budgeting for a new site, our guide to [[a:blog/how-much-does-a-family-law-firm-website-cost|what a family law firm website costs]] covers the build side. SEO and the website are separate costs, and it helps to see both before you commit.",
   ]},
  {'h2': 'A Note on the Figures',
   'answer': 'Every price here comes from an agency\'s own public page as read on 17 December 2026. Prices change, and a published price is a starting point, not a quote.',
   'paras': [
    "The 16 agencies were found through Google and ChatGPT searches for law firm and family law SEO pricing. We included only US agencies that publish their own monthly SEO price for law firms. The middle point of entry prices is the midpoint of the two middle values when the cheapest plan at each of the 16 agencies is sorted by price. Counts such as 11 of 16 refer to these pages only, not to the whole market.",
    "This article is general marketing information, not legal or financial advice. Agencies are anonymised and are not endorsed or criticized by inclusion. Google is a trademark of Google LLC. No firm or agency can promise a ranking or a result.",
   ]},
 ],
 'faq': [
  {'q': 'How Much Does Family Law SEO Cost per Month?', 'a': 'On the 16 agency price pages we read, entry plans started between $200 and $5,000 a month, with the middle between $849 and $997. Plans for multi-office or big-city firms ran from about $3,000 to $20,000.'},
  {'q': 'What Is a Reasonable SEO Budget for a Small Divorce Firm?', 'a': 'It depends on your market and how much work your site needs. Many published starting plans sat under $2,000 a month. Compare what each plan delivers and test it against consultations over six to twelve months.'},
  {'q': 'Do Family Law SEO Agencies Charge Setup Fees?', 'a': 'Few publish one. Four of the 16 pages said no setup fee, one charges a $500 audit credited to the first month, and 11 did not say. Ask for every fee in writing.'},
  {'q': 'Is Local SEO Cheaper Than Full SEO?', 'a': 'Usually. On these pages, local-only plans started around $750 to $1,250 a month, while full plans at the same agencies started higher.'},
  {'q': 'Can an Agency Guarantee My Firm Will Rank First?', 'a': 'No. Google says no one can guarantee a #1 ranking on Google, and advises finding someone else if an SEO promises first place.'},
  {'q': 'How Should I Compare Two SEO Quotes?', 'a': 'Line up monthly deliverables, offices covered, setup fees, term, ownership and reporting. Ask each agency how its report will show calls and consultations from search.'},
 ],
 'related': ['family-law-seo', 'local-seo-for-divorce-lawyers', 'seo-audit-for-family-law-firms', 'family-law-marketing-agency'],
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(os.path.join(here, 'divorce', P['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', P['slug'])
