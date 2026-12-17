#!/usr/bin/env python3
"""2026-12-17 estate post: ChatGPT for Estate Planning Attorneys. Keyword, H1, slug, title and outline from Mash's brief (17 Dec).
Our research: 15 ChatGPT answers (ChatGPT Plus, temporary chat, web search used automatically), 17 Dec 2026, 5 US cities
(Chicago, Houston, Phoenix, Denver, Atlanta) x 3 prompts. Firms anonymised. A first Denver run cut off and was re-run the same day.
Per answer we recorded firms named, ratings/review counts shown on the place cards, cited source hosts, and whether the text
mentioned reviews, ratings, the state bar or Google reviews.
GEO query fan-out: ChatGPT search_queries read from the response stream; Google PAA (Is there a ChatGPT for attorneys?,
Will estate planning attorneys be replaced by AI?, What is the best AI for estate planning attorneys?) and autocomplete
(get your business recommended by chatgpt, oai-searchbot robots txt, oai-searchbot vs gptbot).
Facts linked on the page: OpenAI Help Center ChatGPT search; OpenAI crawlers overview. ChatGPT only (the AI Mode post covers Google)."""
import json, os
P = {
 'slug': 'chatgpt-for-estate-planning-attorneys',
 'keyword': 'ChatGPT for estate planning attorneys',
 'title': 'ChatGPT for Estate Planning Attorneys: Who Gets Recommended',
 'meta': 'ChatGPT for estate planning attorneys: we asked ChatGPT for a local lawyer 15 times in 5 cities. See which firms, ratings and sources showed up.',
 'h1': 'ChatGPT for Estate Planning Attorneys: We Asked AI to Recommend a Local Lawyer. Here\'s Who Showed Up',
 'nav_label': 'ChatGPT for Estate Planning Attorneys',
 'tag': 'AI Search',
 'date': '2026-12-17',
 'lead': "ChatGPT for estate planning attorneys is no longer a drafting tool question. Clients now ask it who to hire. On 17 December 2026 we asked ChatGPT to recommend an estate planning, living trust or probate lawyer in five US cities, 15 times in all. Every answer named four to six local firms, showed a star rating for almost all of them and linked to the firms' own websites. In 13 of the 15 answers it also pointed people to the state bar or the state court's lawyer lookup.",
 'quick_answer': "Yes, ChatGPT recommends estate planning attorneys by name. In our 15 tests across Chicago, Houston, Phoenix, Denver and Atlanta, each answer named four to six firms, 75 mentions in all, and 74 of those firm cards carried a star rating and review count. Every answer linked to the firms' own websites, 11 cited Yelp and 13 sent readers to the state bar or court directory. The firms it picked usually had a clear estate planning website, strong ratings and a practice focus that matched the question. OpenAI says placement in ChatGPT search is not guaranteed, and a site that blocks OAI-SearchBot will not be shown in its search answers.",
 'takeaways': [
  ['ChatGPT Names Firms.', 'Every one of the 15 answers listed four to six local firms.'],
  ['Ratings Sit Beside Every Name.', '74 of 75 firm cards showed stars and a review count.'],
  ['Your Website Is the Main Source.', 'All 15 answers linked to firm websites.'],
  ['The Bar Gets a Mention.', '13 of 15 answers pointed to the state bar or court lookup.'],
  ['The Question Changes the List.', '75 mentions covered 52 different firms.'],
  ['Crawl Access Comes First.', 'Blocking OAI-SearchBot keeps a site out of search answers.'],
 ],
 'sections': [
  {'h2': 'Does ChatGPT Recommend Estate Planning Attorneys?',
   'answer': 'Yes. When we asked for a local estate planning, living trust or probate lawyer, ChatGPT searched the web and named four to six firms every time, with ratings, addresses and phone numbers.',
   'paras': [
    "People ask ChatGPT the same things they used to type into a search bar: who is the best estate planning attorney in my city, who should set up my living trust, who handles probate near me. When the question is local, ChatGPT runs a web search and answers with a short list of firms rather than ten blue links.",
    "In our tests, each answer looked like a shortlist. It gave a one-line reason for each firm, such as wills and trusts, asset protection or probate, and showed the firms as cards on a map with a star rating and the number of reviews. Most answers ended with advice to check the lawyer's license with the state bar before hiring.",
    "For an estate planning firm, that means a potential client can see a handful of competitors, their ratings and a reason to pick each one before they ever visit a website. Being one of the names on that list is the new version of being on the first page.",
   ]},
  {'h2': 'Our Test: 15 Prompts in Five US Cities',
   'answer': 'We ran three client-style prompts in Chicago, Houston, Phoenix, Denver and Atlanta on 17 December 2026 and recorded the firms, ratings and sources in every answer.',
   'paras': [
    "We used three prompts written the way a client would ask: \"best estate planning attorney in [city]\", \"who should I hire to set up a living trust in [city]\" and \"recommend a probate attorney in [city]\". Each ran once per city in a fresh temporary chat in ChatGPT Plus, so earlier chats and saved memory could not shape the answer. ChatGPT ran a web search on its own for every prompt.",
    "For each answer we recorded how many firms were named, whether a rating and review count appeared, which websites were cited and whether the text mentioned reviews, the state bar or legal directories. One Denver run stopped before it finished, so we ran that prompt again the same day and used the complete answer.",
    "Two limits are worth knowing. The tests were run from a browser outside the US, with the city named in the prompt, and OpenAI says ChatGPT may use an approximate location based on your IP address, so a person searching from inside each city could see a different list. And ChatGPT answers vary from one run to the next. Treat the table as a dated snapshot, not a ranking.",
    "{{table:estate-chatgpt-city-tests}}",
   ]},
  {'h2': 'What the 15 Answers Had in Common',
   'answer': 'Four to six firms per answer, a star rating on almost every firm, links to the firms\' own websites and a closing nudge to check the state bar.',
   'paras': [
    "The shape of the answer barely changed. Every one of the 15 answers named between four and six firms, 75 firm mentions in total. Seventy-four of those 75 firm cards showed a star rating and a review count. The one card without a rating belonged to a large multi-office firm that ChatGPT picked for its lawyers' credentials rather than its reviews.",
    "Ratings were high across the board. Only five of the 74 rated cards showed less than 4.5 stars. Review counts varied far more: 23 cards showed more than 100 reviews, and 15 showed fewer than 10. A small firm with a handful of five-star reviews still made the list when its website matched the question closely.",
    "The list also moved with the question. Across the five cities, the 75 mentions covered 52 different firms. Only seven firms appeared in all three answers for their city. The firm named for \"best estate planning attorney\" was often not the one named for probate, because ChatGPT matched each firm's stated focus to the question asked.",
   ]},
  {'h2': 'Which Sources Does ChatGPT Cite When It Recommends a Lawyer?',
   'answer': 'Mostly the firms\' own websites, then Yelp, the state bar or court lawyer lookup, and now and then a legal directory, award list or local news site.',
   'paras': [
    "Firm websites were the backbone. All 15 answers linked to the websites of the firms they named, next to a one-line reason for each firm, such as revocable trusts, special needs planning or probate administration.",
    "Review and listing sites came next. Eleven of the 15 answers cited Yelp, and every answer included a google.com link. Thirteen of the 15 cited a state bar or state court lawyer lookup, usually in a closing line telling the reader to confirm the lawyer is licensed and in good standing.",
    "Legal directories, award lists and professional bodies were cited in seven answers. These included peer award sites, a trust and estate counsel college and a city bar referral service. Local news sites appeared in only two answers. ChatGPT search sometimes partners with other search providers, according to OpenAI, and OpenAI also says it may share your location with trusted third-party providers that help provide more local information, such as nearby business listings. So the business details on those cards can come from listing data as well as from your own site.",
   ]},
  {'h2': 'Do Reviews and Ratings Matter in ChatGPT Answers?',
   'answer': 'They are on display in almost every answer. 14 of 15 answers talked about reviews or ratings in the text, and nearly every firm card showed stars.',
   'paras': [
    "Reviews were not hidden in the background. In 14 of the 15 answers, the text itself referred to client reviews or ratings, with lines such as a firm having a strong client review record. The remaining answer said it had shortlisted firms based on their advertised specialties and available client ratings.",
    "None of the 15 answers said where its ratings came from, and none mentioned Google reviews by name. We cannot tell from the answers alone which review source each card used, and OpenAI does not publish a list. What we can say is that a potential client sees a star rating next to your name, and a competitor's, in nearly every answer.",
    "For an estate planning firm, that makes steady, genuine reviews on the major platforms worth more than ever. Ask happy clients at the natural end of a matter, such as after a trust is signed and funded, and follow your state's rules on testimonials and client confidentiality when you respond.",
   ]},
  {'h2': 'How Does ChatGPT Search Choose Which Sites to Show?',
   'answer': 'OpenAI says ChatGPT ranks results on several factors aimed at relevant, reliable information, that placement is not guaranteed and that a site must let its search crawler in.',
   'paras': [
    "OpenAI does not publish a ranking formula. Its help page says ChatGPT ranks search results using multiple factors intended to help users find relevant, reliable information. Placement is not guaranteed. In other words, no agency can promise your firm a spot in a ChatGPT answer.",
    "What OpenAI does spell out is eligibility. To be shown in ChatGPT search, your site has to allow OpenAI's search crawler, OAI-SearchBot, and your host or content delivery network has to allow traffic from OpenAI's published crawler IP addresses. If a security setting blocks those visits, your firm can be invisible to ChatGPT even with a good website.",
    "Our tests are consistent with a relevance-first approach. When the question changed from estate planning to living trusts or probate, the list changed too: 75 firm mentions across the five cities covered 52 different firms.",
   ]},
  {'h2': 'How to Let OAI-SearchBot Crawl Your Firm\'s Website',
   'answer': 'Allow the OAI-SearchBot user agent in robots.txt, make sure your host or firewall does not block OpenAI\'s crawler IP ranges, and decide on GPTBot separately.',
   'paras': [
    "OpenAI runs more than one crawler, and they do different jobs. OAI-SearchBot is the one that finds pages for ChatGPT search answers. GPTBot is a separate crawler used for training models, and OpenAI treats the two as independent settings. You can allow OAI-SearchBot and block GPTBot if you prefer.",
    "OpenAI's crawler page is direct about the stakes: Sites that are opted out of OAI-SearchBot will not be shown in ChatGPT search answers. They can still appear as navigational links. Check your robots.txt file for a line that disallows OAI-SearchBot or that blocks all bots, and ask your web host whether its firewall or bot protection blocks OpenAI's addresses.",
    "OpenAI says changes to robots.txt can take about a day to be picked up. After you change it, run your own client-style prompts again over the following weeks rather than the next morning.",
   ]},
  {'h2': 'What Makes an Estate Planning Firm Easier for ChatGPT to Recommend?',
   'answer': 'A website that clearly states each service and city, consistent business listings, real reviews and clean bar and directory profiles.',
   'paras': [
    "Start with your service pages. ChatGPT gave a one-line reason for each firm, such as living trusts or probate administration, and a site that states each service clearly gives it something specific to match. If your site has separate pages for wills, revocable living trusts, special needs trusts, probate and trust administration, each naming the city and counties you serve, ChatGPT has something specific to match to a specific question.",
    "Keep your name, address and phone number the same on your website, your business listings and directories. The cards in our tests showed address and phone for every firm, and mismatched details make it harder for any search tool to connect the listing to the website.",
    "Then look at your profiles in the places ChatGPT cited: review platforms, your state bar profile and any legal directories or professional bodies you belong to. ChatGPT cited state bar and court lookups in 13 of 15 answers. Make sure yours is current and lists the right practice areas.",
    "CaseAuthority is an SEO agency that specializes in law firms, including estate planning firms. Our free audit checks whether AI crawlers can reach your site, how your service pages read and how your listings and reviews compare with the firms showing up in your city. Our [[a:estate-planning-seo-company|estate planning SEO company]] page explains how that work fits together.",
   ]},
  {'h2': 'How Is ChatGPT Different From Google AI Mode for Your Firm?',
   'answer': 'Different product, different crawler and a different answer format. This post covers ChatGPT only. Google AI Mode has its own rules.',
   'paras': [
    "ChatGPT uses OpenAI's crawler and its own ranking, plus search partners. Google AI Mode is part of Google Search and relies on Google's systems. Allowing one does not allow the other. If you want to show up in both, check both sets of guidance.",
    "We covered Google's side in a separate guide on [[a:blog/how-to-rank-in-google-ai-mode|how to rank in Google AI Mode]]. AI answers on both platforms also mean some clients will choose a firm without clicking through to any website. Our article on [[a:blog/zero-click-searches-for-estate-planning-firms|zero-click searches for estate planning firms]] covers how to plan for that.",
   ]},
  {'h2': 'How Can You Tell if ChatGPT Is Sending You Clients?',
   'answer': 'Ask every new client how they found you, run your own dated test prompts each quarter, and watch your analytics for visits that come from chatgpt.com.',
   'paras': [
    "The simplest signal is your intake form. Add ChatGPT or AI assistant as an option on \"How did you hear about us?\" and ask callers the same question. It is low tech, and it catches people who saw your name in an answer and then searched for you directly.",
    "Run your own tests on a schedule. Use the same three or four client-style prompts for your city each quarter, in a fresh chat, and write down the date, the firms named and the sources cited. Over a few quarters you will see whether your firm appears more often and which sources ChatGPT leans on in your market.",
    "Check your website analytics for visits referred from chatgpt.com. Some visits may not be labelled that way, so treat the number as a floor, not a full count.",
   ]},
  {'h2': 'A Note on the Tests and Figures',
   'answer': 'All counts come from 15 ChatGPT answers recorded on 17 December 2026. ChatGPT answers change from run to run and by location.',
   'paras': [
    "We ran each prompt once per city in a fresh temporary chat in ChatGPT Plus, from a browser outside the US, with the city named in the prompt. Counts such as 74 of 75 and 13 of 15 refer to these 15 answers only. Cited sources were read from the links attached to each answer. Firms are not named, and inclusion is not an endorsement or criticism of any firm.",
    "Estate planning marketing must follow your state's lawyer advertising rules, including any rules on testimonials, reviews and claims of specialization, so check with your state bar before you change how you ask for reviews. This article is general marketing information, not legal advice. ChatGPT and OAI-SearchBot are trademarks of OpenAI, and Yelp and Google are trademarks of their owners. We are not affiliated with any of them, and no firm or agency can promise placement in an AI answer.",
   ]},
 ],
 'faq': [
  {'q': 'Does ChatGPT Recommend Specific Estate Planning Lawyers?', 'a': 'Yes. In our 15 tests across five US cities on 17 December 2026, every answer named four to six local firms with ratings, addresses and phone numbers.'},
  {'q': 'Where Does ChatGPT Get Its Lawyer Recommendations?', 'a': 'In our tests, from firm websites in all 15 answers, Yelp in 11, the state bar or court lookup in 13, and legal directories or award lists in seven. OpenAI says it also works with other search providers.'},
  {'q': 'Can I Pay to Be Recommended by ChatGPT?', 'a': 'OpenAI\'s ChatGPT search help page does not describe any way to pay for placement, and it says placement is not guaranteed. The practical steps are crawl access, clear service pages, accurate listings and real reviews.'},
  {'q': 'Should My Firm Block GPTBot or OAI-SearchBot?', 'a': 'They are separate. OAI-SearchBot finds pages for ChatGPT search answers. GPTBot is used for training. Blocking OAI-SearchBot keeps your site out of ChatGPT search answers.'},
  {'q': 'Is There a ChatGPT for Attorneys?', 'a': 'Many firms use ChatGPT and other AI tools for drafting and research, with lawyer review. This article is about the other side: clients asking ChatGPT which lawyer to hire.'},
  {'q': 'Will Estate Planning Attorneys Be Replaced by AI?', 'a': 'In our tests, ChatGPT itself sent people to lawyers. Every answer recommended licensed firms, and 13 of 15 told the reader to check the lawyer with the state bar or court.'},
 ],
 'related': ['estate-planning-seo-company', 'estate-planning-marketing', 'digital-marketing-for-estate-planning-lawyers', 'estate-planning-attorney-marketing'],
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(os.path.join(here, 'estate', P['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', P['slug'])
