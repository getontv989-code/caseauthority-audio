#!/usr/bin/env python3
"""2026-12-09 divorce post: GEO for Law Firms (with AEO as a section), family law angle. Keyword picked by Mash 2026-12-09: "geo for law firms" 320/mo KD17. Keyword first in slug, title, H1 and first sentence (Mash). Same day: blog/is-seo-still-relevant "What Is GEO" section cut to 2 lines linking here (fix in gen_2026_12_09_divorce_fix.py).
GEO query fan-out (Google PAA + top results 2026-12-09): what is GEO for law firms, is GEO better than SEO, GEO vs LLM, what is AEO, how AI tools choose sources, do law firms need llms.txt or special schema, ChatGPT search and crawlers, reviews and reputation in AI answers, measuring AI visibility, what to do first.
Nearest live: blog/is-seo-still-relevant (asks if SEO still works; its GEO section now points here), other sites' AI posts (PI how-to-rank-in-chatgpt, criminal how-to-rank-in-ai-overviews, estate how-to-rank-in-google-ai-mode) target different keywords.
Facts used (sources_patch): Google Search Central AI optimization guide, Aggarwal et al. GEO paper (arXiv 2311.09735), Pew Research 2025 AI summaries study, Pew Research Americans and AI 2026, OpenAI bots page, BrightLocal 2026, Clio 2025 Legal Trends Report. No prices."""
import json, os
P = {
 'slug': 'geo-for-law-firms',
 'keyword': 'geo for law firms',
 'title': 'GEO for Law Firms: A Guide for Divorce and Family Lawyers',
 'meta': 'GEO for law firms explained for divorce and family lawyers: how AI answers pick sources, how GEO and AEO relate to SEO, and what to do first.',
 'h1': 'GEO for Law Firms: How Divorce and Family Lawyers Get Cited in AI Answers',
 'nav_label': 'GEO for Law Firms',
 'tag': 'AI Search',
 'date': '2026-12-09',
 'lead': "GEO for law firms is the work of making your firm show up, and show up accurately, when people ask AI tools for help. A mother types into ChatGPT at midnight: how do I get custody if my husband moves out of state? A father asks Google's AI Mode which divorce lawyers near him handle high-asset cases. The answer they get is a short summary, sometimes with a few links and sometimes with firm names. If your pages are clear, current and trusted, you have a chance of being one of those sources. If they are thin or hard to read, the AI will quote someone else.",
 'quick_answer': "GEO, short for generative engine optimization, means improving your firm's website and online reputation so that AI tools such as Google AI Overviews, AI Mode and ChatGPT can find, understand and cite you. For a divorce or family law firm, it rests on normal SEO: pages that Google can index, clear answers to the questions clients ask, accurate details about your firm across the web, and reviews and mentions that show you are trusted. GEO adds more attention to how answers are written, so an AI can lift a clear, correct passage, and to keeping facts current. AEO, answer engine optimization, is a close cousin focused on short, direct answers. You do not need special AI files to start.",
 'takeaways': [
  ['GEO Is Built on SEO.', 'Google says optimizing for its AI features is still SEO.'],
  ['Clear Answers Get Quoted.', 'Short, direct answers near the top of a page are easier to cite.'],
  ['Your Facts Must Match.', 'Name, address, services and bios should agree everywhere.'],
  ['Reputation Travels.', 'Reviews and mentions on other sites shape what AI says about you.'],
  ['No Special Files Needed.', 'Google says no AI text files or special markup are required.'],
  ['Write for the Worried Reader.', 'Calm, plain pages help people and AI tools alike.'],
 ],
 'sections': [
  {'h2': 'What Is GEO for Law Firms?',
   'answer': 'GEO is the practice of making your firm a source that AI search tools can find, trust and cite in their answers.',
   'paras': [
    "Generative engines are search tools that write an answer instead of just listing links. Google AI Overviews and AI Mode do this, and so do ChatGPT, Perplexity, Microsoft Copilot and others. GEO is the name for helping your content appear in those answers.",
    "The term comes from a 2023 research paper by a team of computer scientists, which reported that GEO can boost visibility by up to 40% in generative engine responses. That figure came from tests on a research benchmark, not from law firm websites, so treat it as a sign that writing choices matter rather than a promise of results.",
    "For a family law firm, GEO is less about tricks and more about being the clearest, most trustworthy source on the questions your clients ask: how custody is decided, what an uncontested divorce involves, how long the process takes in your state, and what it costs to get started.",
   ]},
  {'h2': 'Why Family Law Firms Should Care About AI Answers',
   'answer': 'More people now ask AI tools for help, and many of them never click a link. Being part of the answer is becoming its own form of visibility.',
   'paras': [
    "Pew Research Center's 2026 survey found that about half of U.S. adults now use AI chatbots, and that about four-in-ten use them for information searching. In Pew's 2025 study of real Google searches, 18% of searches produced an AI summary.",
    "That same study found that users who encountered an AI summary clicked on a traditional search result link in 8% of all visits, compared with 15% when no summary appeared. In plain terms, when an AI answer shows up, fewer people click through. If your firm is mentioned or linked inside that answer, you still get seen.",
    "Clio's 2025 Legal Trends Report adds a legal angle: 28% of consumers were directed by their AI to contact a lawyer. For divorce and custody questions, where people often start by trying to understand their situation, that moment of being told to call a lawyer is exactly when you want your firm in view.",
   ]},
  {'h2': 'GEO vs SEO: Is GEO Better?',
   'answer': 'GEO is not a replacement for SEO. It depends on SEO. Think of it as SEO with extra care for how answers are written and how your reputation reads.',
   'paras': [
    "Google is direct about this. Its guidance for site owners says that optimizing for generative AI search is optimizing for the search experience, and thus still SEO. To appear as a supporting link in Google's AI features, Google says a page must be indexed and eligible to be shown in Google Search with a snippet.",
    "So the foundations do not change: pages Google can crawl and index, a fast mobile site, a clear structure, helpful content and a good local presence. If those are weak, GEO advice will not save you. Our article on [[a:blog/on-page-vs-off-page-seo-for-divorce-lawyers|on-page vs off-page SEO for divorce lawyers]] covers those basics.",
    "What changes is the emphasis. An AI answer often lifts a sentence or two from a page. Pages that give a short, correct answer, then explain it, are easier to quote than pages that bury the answer under a long introduction.",
   ]},
  {'h2': 'GEO vs LLM: What Is the Difference?',
   'answer': 'An LLM is the AI model that writes the answer. GEO is the work you do so that model finds and uses your content.',
   'paras': [
    "LLM stands for large language model, the kind of AI behind ChatGPT, Gemini and similar tools. The model writes the answer. When it searches the web first, it uses search results to choose which pages to read and cite.",
    "GEO is on your side of that process. You cannot change the model, but you can make your pages easy to find, easy to read and worth trusting, so they are more likely to be picked when the model looks for sources.",
   ]},
  {'h2': 'What Is AEO, and How Does It Fit With GEO?',
   'answer': 'AEO, answer engine optimization, focuses on short, direct answers to specific questions. It is a part of GEO, not a separate program.',
   'paras': [
    "AEO grew out of featured snippets and voice search, where a search engine reads out or shows one answer to one question. The same habits help with AI answers: put the question in a heading, answer it in one or two plain sentences, then add the detail.",
    "For a divorce firm, good AEO targets are the questions people ask word for word. How long does a divorce take in our state? Do I need a lawyer for an uncontested divorce? Can I move out of state with my child? What is the difference between legal and physical custody? Each deserves a clear answer on your site, with your state's rules where they differ.",
    "Keep the answers honest and careful. Family law depends on facts and on local courts, so a good answer often says what usually happens, what can change it, and when someone should speak to a lawyer. That kind of nuance reads as trustworthy to people and to AI tools.",
   ]},
  {'h2': 'How AI Tools Choose Which Law Firms to Mention',
   'answer': 'They draw on pages they can read, facts that agree across sources, and signals of trust such as reviews and mentions.',
   'paras': [
    "No AI company publishes a full recipe for how it picks sources. What we do know is that these tools rely on web search to find sources. Google says its AI features are rooted in its core Search ranking and quality systems. OpenAI says OAI-SearchBot is used to surface websites in search results in ChatGPT's search features, and recommends allowing it in your robots.txt file if you want to appear there.",
    "When someone asks for a firm recommendation, the AI also looks beyond your site. Reviews, directory listings, bar profiles and local news mentions all describe your firm. BrightLocal's 2026 survey found that 40% of consumers trust AI platforms to provide business recommendations, which makes the accuracy of those outside sources more important.",
    "If one directory says you handle only mediation and your site says you litigate custody cases, the AI may repeat the wrong one. Consistent details across the web reduce that risk. Our guide to [[a:blog/google-reviews-for-divorce-lawyers|Google reviews for divorce lawyers]] covers the review side with privacy in mind.",
   ]},
  {'h2': 'Writing Family Law Pages That AI Can Quote',
   'answer': 'Lead with the answer, use plain words, keep facts current and show who wrote the page.',
   'paras': [
    "Start each page or section with a one or two sentence answer, then explain. Use headings that match real questions. Keep paragraphs short. Avoid legal jargon unless you explain it in the same sentence.",
    "Be specific. Name your state and county when rules differ. Give dates when you mention a law or a filing fee, and update the page when it changes. Google's guidance for AI features asks site owners to keep important information accurate and up to date.",
    "Show your expertise. A named attorney author with a short bio, bar admissions and years in family law helps people trust the page, and helps search engines connect the content to a real lawyer. Our article on [[a:blog/website-content-for-divorce-attorneys|website content for divorce attorneys]] covers what each core page should say.",
   ]},
  {'h2': 'Do Law Firms Need llms.txt or Special AI Markup?',
   'answer': 'Not for Google. Google says no special AI files or markup are needed. Spend the time on your content and reputation instead.',
   'paras': [
    "You may have heard of llms.txt, a proposed file that lists your key pages for AI tools. For Google Search, Google states: You don't need to create new machine readable files, AI text files, markup, or Markdown to appear in Google Search. It also says there is no special schema.org markup you need to add for its AI features.",
    "Structured data, such as LegalService or Attorney details, can still help search engines understand your firm in general. Just do not expect a file or a tag to put you into AI answers on its own.",
    "For other AI tools, the most practical technical step is simple: check that your robots.txt does not block the search crawlers you want to be found by.",
   ]},
  {'h2': 'Privacy and Care in Family Law GEO',
   'answer': 'Never use client stories or details that could identify someone. AI tools can repeat what you publish for years.',
   'paras': [
    "Family law involves children, abuse, money and private conflict. Anything you publish can be read, summarized and repeated by AI tools. Do not use real client stories, even with names removed, if the details could identify a family. Use general examples instead.",
    "Be careful with review replies too. Thank reviewers without confirming that they were clients or discussing their case. Those replies are public and can be quoted.",
   ]},
  {'h2': 'How to Tell if GEO Is Working',
   'answer': 'Ask the AI tools your clients use, note whether your firm appears and how it is described, and watch your normal search results and calls.',
   'paras': [
    "Make a list of ten questions your clients ask, such as best custody lawyer near a specific city or how to start a divorce in your state. Each month, ask them in Google AI Mode, ChatGPT and one other tool. Note whether your firm or your pages appear, and whether the description is accurate.",
    "Keep watching the signals you already track: impressions and clicks in Google Search Console, calls and direction requests from your Google Business Profile, and where new consultations say they found you. Add AI tools as an option on your intake form, so callers can tell you.",
    "Results move slowly, and AI answers change from day to day, so look for trends over months rather than single checks.",
   ]},
  {'h2': 'Where a Family Law Firm Should Start',
   'answer': 'Fix the basics, answer your top ten client questions clearly, and make sure your firm details agree everywhere.',
   'paras': [
    "First, check that your key pages are indexed and load well on a phone. Second, rewrite your top practice pages so each one opens with a direct answer. Third, add or update a page for each of the ten questions callers ask most. Fourth, clean up your Google Business Profile, directory listings and bios so they say the same thing. Fifth, keep earning reviews.",
    "If you want the wider view on whether search is still worth the effort, our article [[a:blog/is-seo-still-relevant|is SEO still relevant]] looks at how AI has changed search for family law firms.",
    "CaseAuthority is an SEO agency that specializes in law firms. For divorce and family law firms, our SEO work already covers the foundations GEO depends on, from clear practice pages to local listings and reviews.",
    "This article is general marketing information, not legal or ethics advice. Advertising and confidentiality rules vary by state. Figures come from the named studies as published at the time of writing. Google, Google AI Overviews and Google Search Console are trademarks of Google LLC, ChatGPT is a trademark of OpenAI, and Clio, BrightLocal, Perplexity and Microsoft Copilot are trademarks of their owners. CaseAuthority is not affiliated with any of these companies. No agency can promise that an AI tool will mention your firm, or promise a ranking or a number of new clients.",
   ]},
 ],
 'faq': [
  {'q': 'What Is GEO for Law Firms?', 'a': 'Generative engine optimization: improving a firm\'s pages and reputation so AI tools such as Google AI Overviews and ChatGPT can find, understand and cite the firm.'},
  {'q': 'Is GEO Better Than SEO?', 'a': 'GEO is not a replacement. It builds on SEO. Google says optimizing for its AI features is still SEO, with pages that are indexed and eligible for a snippet.'},
  {'q': 'What Is the Difference Between GEO and AEO?', 'a': 'AEO focuses on short, direct answers to specific questions. GEO is broader and also covers reputation and how AI tools describe your firm.'},
  {'q': 'What Is the Difference Between GEO and an LLM?', 'a': 'An LLM is the AI model that writes the answer. GEO is the work a firm does so that model can find and use its content.'},
  {'q': 'Do Divorce Lawyers Need llms.txt?', 'a': 'Not for Google. Google says no AI text files or special markup are needed to appear in its search features.'},
  {'q': 'How Long Does GEO Take to Work?', 'a': 'There is no set timeline. It depends on your current SEO, your market and how often AI answers change, so judge progress over several months.'},
  {'q': 'Can CaseAuthority Help With GEO?', 'a': 'Yes. CaseAuthority is an SEO agency that specializes in law firms, and its SEO work for family law firms covers the foundations AI search relies on.'},
 ],
 'related': ['family-law-seo', 'local-seo-for-divorce-lawyers', 'divorce-attorney-content-marketing', 'family-law-digital-marketing'],
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(os.path.join(here, 'divorce', P['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', P['slug'])
