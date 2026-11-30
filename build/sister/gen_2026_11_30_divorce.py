#!/usr/bin/env python3
"""2026-11-30 divorce post: Website Content for Divorce Attorneys (agency angle: what each page of a family law site should say so Google ranks it and worried clients call). Semrush web UI (US, bulk) 2026-11-30: attorney website content 480 KD16; law firm website content 720 KD35; law firm website content writing 480 KD18; law firm website best practices 40 KD25; law firm website pages 20; law firm website copy 20 (cluster ~1,760). Mash approved 2026-11-30 (title must name the niche; written GEO-friendly and query fanned out).
Nearest live pages: divorce-attorney-content-marketing (service page about blogging and answering questions) and the on-page vs off-page post; this post is about the core pages and their copy, and links to both.
Facts used (sources_patch, checked 2026-11-30): Google Creating helpful, reliable, people-first content (Who, How and Why; YMYL accuracy), Google SEO starter guide, ABA Model Rule 7.1, National Domestic Violence Hotline. No pricing."""
import json, os
P = {
 'slug': 'website-content-for-divorce-attorneys',
 'keyword': 'attorney website content',
 'title': 'Website Content for Divorce Attorneys: What Every Page Should Say',
 'meta': 'What to write on each page of a divorce or family law website, from the homepage to fees and FAQs, so Google ranks it and worried clients feel ready to call.',
 'h1': 'Website Content for Divorce Attorneys: What Every Page Should Say to Rank and Win Clients',
 'nav_label': 'Website Content',
 'tag': 'SEO Basics',
 'date': '2026-11-30',
 'lead': "Most divorce clients find their lawyer the same way. They search late at night, often on a phone, often in secret, and they read. They read the homepage, the divorce page, the custody page, the attorney bios and the fees page before they decide whether to call. Every word on those pages is doing two jobs at once. It is telling Google what your firm does and where, so the page can rank. And it is telling a frightened person whether your firm understands what they are going through. Many family law websites do neither job well. They are full of generic phrases like aggressive representation and compassionate counsel, and they say almost nothing a worried spouse actually needs to know. This guide walks through what each page of a divorce attorney's website should say, how to write it so it ranks and how to keep it within the rules.",
 'quick_answer': "Good website content for a divorce attorney clearly explains what the firm does, where it practices and how it helps, in language a stressed client understands. Each core page should target one main topic: the homepage for your firm and area, separate pages for divorce, child custody, child support, spousal support, property division and any other services, strong attorney bios, an honest page about fees and the process, and answers to the questions clients ask most. Use the words people search, answer their questions directly, show who wrote the content and why they are qualified, keep every claim accurate under your state's advertising rules and make it easy and safe to get in touch.",
 'takeaways': [
  ['Write for the Worried Reader.', 'Clear answers beat legal jargon and generic slogans.'],
  ['One Page per Service.', 'Divorce, custody, support and property each need their own page.'],
  ['Use Their Words.', 'Match how people actually search, including their city and county.'],
  ['Show Who Wrote It.', 'Real attorney bios and bylines build trust with clients and Google.'],
  ['Be Honest About Fees.', 'Explain how fees and the process work, even without exact prices.'],
  ['Make Contact Safe.', 'Many clients search in secret, so make reaching you discreet and easy.'],
 ],
 'sections': [
  {'h2': 'What Is Website Content for a Divorce Attorney?',
   'answer': 'It is the words on your core pages, the homepage, service pages, bios, fees and FAQs, that tell Google and clients what you do, where and why to trust you.',
   'paras': [
    "Website content is everything a visitor reads on your site. For a family law firm, that starts with the core pages: the homepage, a page for each service, attorney bios, an about page, a page on fees and the process, frequently asked questions and the contact page. Blog posts and guides add to it, but the core pages carry most of the weight.",
    "These pages decide two things. First, whether Google understands what your firm does and where, which shapes the searches your site can rank for. Second, whether a reader feels confident enough to call. A page can rank well and still lose the client if it reads like a template, and a page can be beautifully written and never be found if it ignores the words people search.",
    "Good content solves both problems at once. It uses the language real people use, it answers their questions plainly and it gives them a clear reason to choose your firm. That is the standard to hold every page to.",
   ]},
  {'h2': 'Why Does Content Matter So Much for Family Law Firms?',
   'answer': 'Because divorce clients research carefully before they call, and Google holds legal content to a high standard of accuracy and trust.',
   'paras': [
    "Divorce is one of the hardest decisions a person makes. Clients often spend weeks or months reading before they contact a lawyer. They want to understand the process, what will happen to their children and their home, how long it will take and what it might cost. The firm whose website answers those questions clearly is often the firm they call.",
    "Google treats legal topics as ones that can significantly affect people's lives. Its guidance on creating helpful, reliable, people-first content says that for these kinds of topics, content must be highly accurate and consistent with established expert consensus. In other words, thin or careless legal content is unlikely to rank well for long.",
    "There is also more competition than it seems. In most cities, several family law firms, large directories and national legal sites all want the same searches. Strong, specific content about your area and your services is one of the clearest ways to stand out from both.",
   ]},
  {'h2': 'What Should a Divorce Attorney Homepage Say?',
   'answer': 'Who you help, where you practice, what you handle and what to do next, all visible quickly on a phone.',
   'paras': [
    "Your homepage should answer four questions within the first screen: what kind of law you practice, where you practice it, who you help and how to contact you. A heading such as divorce and family law attorneys serving your county does more work than a vague slogan, because it tells both the reader and Google exactly what the firm does.",
    "Below that, give a short overview of your main services with links to each one, a brief introduction to the attorneys, a few signs of trust such as genuine reviews or professional memberships and a clear, calm explanation of how to get started. Keep the tone steady and reassuring. People landing here are often anxious, and a page full of loud promises can push them away.",
    "Avoid trying to make the homepage do everything. It should introduce the firm and guide people to the right page, not explain every detail of divorce law. Each service deserves its own page, which is where the depth belongs.",
   ]},
  {'h2': 'Which Practice Area Pages Does a Family Law Site Need?',
   'answer': 'One clear page for each service you offer and want clients for, such as divorce, custody, support, property division and mediation.',
   'paras': [
    "A common mistake is a single family law page that lists everything in one long paragraph. Google and readers both understand a site better when each main service has its own page. For most firms, that means separate pages for divorce, child custody, child support, spousal support or alimony, property division and any other services you offer, such as mediation, prenuptial agreements, adoption or protective orders.",
    "Each page should target one main topic and the way people search for it. Someone searching child custody lawyer in your city wants a page about custody in your area, not a general divorce page. Separate pages give each search a clear match and give you room to answer the questions that come with each topic.",
    "Only build pages for services you actually want. If your firm does not handle adoptions, there is no reason to have a page that attracts adoption calls. Focus on the work that fits your practice, and do it well.",
   ]},
  {'h2': 'What Should Each Practice Area Page Include?',
   'answer': 'A plain explanation of the issue in your state, how the process works, how your firm helps, common questions and a clear next step.',
   'paras': [
    "A strong practice area page starts with a clear explanation of the topic in your state. For a custody page, that might mean the kinds of custody your courts recognize, the factors judges consider and how parenting plans work. Keep it accurate and specific to your jurisdiction, because family law varies widely from state to state.",
    "Then explain the process and your role in it. What happens first? What documents will the client need? How long does each stage usually take? Where can mediation help? How does your firm guide clients through it? This turns a general legal explanation into a reason to call your firm in particular.",
    "Finish with the questions clients ask most and a calm, clear way to get in touch. Mention the counties and courts you serve where it is natural to do so. Our guide on [[a:blog/on-page-vs-off-page-seo-for-divorce-lawyers|on-page vs off-page SEO for divorce lawyers]] explains how headings, titles and links on these pages support rankings.",
   ]},
  {'h2': 'How Do You Use Keywords Without Sounding Robotic?',
   'answer': 'Use the words clients actually search in headings and early sentences, then write naturally for the reader.',
   'paras': [
    "Keywords are simply the words people type into Google. For a family law firm, they include phrases like divorce lawyer near me, child custody attorney, how to file for divorce in your state and what happens to the house in a divorce. Your agency can show you which searches matter most in your area.",
    "Use those words where they belong: in the page title, the main heading, some subheadings and the opening paragraph. Then write naturally. Repeating a phrase over and over does not help and makes a page harder to read. Google's own SEO starter guide is clear that there are no secrets that will automatically rank your site first, and that content people find helpful is what matters.",
    "Include the variations people use. Some say divorce lawyer, others say divorce attorney, family lawyer or custody lawyer. Some search by county, others by city. A page that covers the topic fully and uses the natural range of terms will usually rank for many related searches, not just one.",
   ]},
  {'h2': 'What Should an Attorney Bio Page Say?',
   'answer': 'Who the lawyer is, their experience in family law, where they practice, how they work with clients and something human.',
   'paras': [
    "Attorney bios are among the most visited pages on any law firm website. Divorce clients are choosing a person they will share very private details with, so they want to know who that person is. A bio with only a law school and a bar admission year misses the chance to build trust.",
    "A strong bio explains the lawyer's focus on family law, the kinds of matters they handle, the courts and counties they practice in, relevant training such as mediation or collaborative law, professional memberships and how they approach clients. A short personal touch, such as why they chose family law, helps readers feel they know who they will be talking to.",
    "Bios also help Google. Its guidance encourages content where it is clear who created it, with bylines that lead to more information about the author. Linking articles and guides to the attorney who wrote or reviewed them, and making sure each bio is detailed and accurate, supports both trust and rankings.",
   ]},
  {'h2': 'Should You Talk About Fees on Your Website?',
   'answer': 'You should explain how fees work, even if you do not list prices, because cost is one of the first things divorce clients worry about.',
   'paras': [
    "Many family law firms avoid the subject of fees entirely. But cost is one of the biggest worries for anyone considering divorce, and silence can make a reader assume the worst. A page that explains how your fees work, without necessarily listing amounts, helps clients feel informed and more ready to call.",
    "Useful fee content explains the common arrangements your firm uses, such as hourly billing with a retainer or flat fees for certain services, what affects the overall cost of a divorce, such as whether the spouses agree on key issues, and what happens at the first consultation, including whether it is free or paid.",
    "Keep the wording accurate and careful. Promises about low costs or quick outcomes can mislead, and every case is different. Explaining the factors honestly builds more trust than any promise could.",
   ]},
  {'h2': 'How Do You Write Content for People Searching in Secret?',
   'answer': 'Write with calm, private language, make contact options discreet and point people to safety resources where it matters.',
   'paras': [
    "Many people research divorce without their spouse knowing. Some are in unsafe situations. Your content should respect that. Use calm, non-judgmental language, explain that the first contact is confidential and offer more than one way to get in touch, such as a phone number, a simple form and, if your firm offers it, a secure way to request a call at a safe time.",
    "If your firm handles cases involving domestic violence or protective orders, consider adding a short note with safety resources, such as the National Domestic Violence Hotline, and a reminder that browsing history can be seen by others. These small touches show that your firm understands the realities clients face.",
    "Keep forms short and gentle. Ask only for what you need to respond, and avoid questions that might feel intrusive before the client has spoken to anyone. Our guide on the [[a:blog/family-law-intake-form|family law intake form]] covers what to ask once the conversation has started.",
   ]},
  {'h2': 'What Rules Apply to Law Firm Website Content?',
   'answer': 'Lawyer advertising rules apply to your website, so every claim must be truthful and not misleading, and states add their own requirements.',
   'paras': [
    "In most states, a law firm website counts as lawyer advertising. ABA Model Rule 7.1 says a lawyer shall not make a false or misleading communication about the lawyer or the lawyer's services, and most states have adopted their own version. That affects claims about results, specializations, comparisons and testimonials.",
    "Watch common phrases. Calling a lawyer a specialist or expert may be restricted unless the lawyer holds a recognized certification in your state. Describing past results can require disclaimers. Testimonials and reviews on your site may need context so readers do not assume every client will get the same outcome.",
    "Have your content reviewed against your state's current rules before it goes live, and review it again when the rules change. Content that is accurate and careful is not only safer, it also tends to read as more trustworthy to clients.",
   ]},
  {'h2': 'How Often Should You Update Your Website Content?',
   'answer': 'Review core pages at least once a year and whenever laws, fees, staff or services change.',
   'paras': [
    "Family law changes. States update child support guidelines, courts change procedures and new laws affect property or custody. Outdated content can mislead readers and lose rankings, because Google tends to favor pages that remain accurate and useful.",
    "Set a simple schedule. Review the core pages at least once a year, update attorney bios when lawyers join, leave or gain new experience, and update the fees and process pages whenever your approach changes. Keep a note of when each page was last reviewed and by whom.",
    "Updating is also an opportunity. Each review is a chance to add answers to new questions clients are asking, improve clarity and strengthen links between related pages. Small, steady improvements over time often do more than a big rewrite every few years.",
   ]},
  {'h2': 'Who Should Write Your Website Content?',
   'answer': 'Usually a writer who understands family law and search, with every page reviewed by a lawyer at the firm before it goes live.',
   'paras': [
    "Lawyers know the law, but many do not have time to write and update website content, and legal writing for courts is very different from writing for a worried reader on a phone. Professional writers know how to write clearly and for search, but they need a lawyer's knowledge to get the details right.",
    "The best results usually come from combining the two. A writer or agency drafts content based on the firm's knowledge, the questions clients ask and the searches that matter, and a lawyer at the firm reviews every page for accuracy and compliance before it goes live.",
    "Whoever writes it, the content should sound like your firm and reflect how you actually work. Our page on [[a:divorce-attorney-content-marketing|divorce attorney content marketing]] explains how we approach writing for family law firms.",
   ]},
  {'h2': 'A Note on Trademarks, Figures and Bar Rules',
   'answer': 'This guide explains common practice for family law website content and does not promise any ranking or result.',
   'paras': [
    "Google is a trademark of Google LLC. CaseAuthority is not affiliated with, endorsed by or sponsored by Google. Descriptions of Google's guidance are based on what Google publishes on its own public pages at the time of writing, which can change.",
    "Nothing in this guide promises a ranking, number of enquiries or any outcome. Family law and lawyer advertising rules vary by state and change over time. This guide is general information, so check your state bar's current rules before publishing or changing website content.",
   ]},
 ],
 'faq': [
  {'q': 'What Pages Should a Divorce Attorney Website Have?', 'a': 'A homepage, separate pages for each main service such as divorce, custody, support and property division, attorney bios, an about page, a fees and process page, FAQs and a contact page.'},
  {'q': 'How Long Should Practice Area Pages Be?', 'a': 'Long enough to answer the main questions clearly for your state. There is no perfect word count, but thin pages with a few lines rarely rank or convince readers.'},
  {'q': 'Should I Put Prices on My Family Law Website?', 'a': 'You do not have to list prices, but explaining how your fees work and what affects the cost helps clients feel ready to call. Keep any claims accurate.'},
  {'q': 'Can I Call Myself a Divorce Specialist on My Website?', 'a': 'It depends on your state. Many states restrict words like specialist or expert unless you hold a recognized certification, so check your state bar rules first.'},
  {'q': 'Does Website Content Help My Firm Rank on Google?', 'a': 'Yes. Clear, accurate pages that use the words people search and answer their questions are one of the main ways Google decides which family law firms to show.'},
  {'q': 'Who Should Review My Law Firm Website Content?', 'a': 'A lawyer at your firm should review every page for accuracy and compliance with your state advertising rules before it goes live.'},
 ],
 'related': ['family-law-seo', 'family-law-website-design', 'divorce-attorney-content-marketing', 'local-seo-for-divorce-lawyers'],
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(os.path.join(here, 'divorce', P['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', P['slug'])
