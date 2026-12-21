# SEO copy for every inner page. Body copy (cards, process steps, intro) comes from old.json,
# the original site's own text. Facts only: no prices, no invented results or timelines.
# kw: the search phrase the page targets. h1: keyword heading. tag: the short punchy line.

HUBS = {
  'website-development': ['custom-web-development', 'ecommerce-website-development', 'shopify-store-development', 'landing-page-design', 'ux-ui-design', 'web-mobile-app-development', 'crm-development', 'website-hosting-maintenance'],
  'digital-marketing': ['seo-services', 'aeo-geo-services', 'local-seo-google-business-profile', 'google-meta-ads', 'social-media-marketing', 'linkedin-b2b-marketing', 'email-crm-marketing', 'analytics-reporting'],
  'influencer-marketing': ['influencer-campaign-management', 'reels-video-production'],
  'ai-automation': ['ai-chatbots-voice-bots', 'ai-voice-agents', 'whatsapp-automation', 'instagram-automation', 'automated-booking-systems', 'appointment-reminders', 'review-generation', 'ai-ad-creatives'],
}
HUB_NAMES = {'website-development': 'Website Development', 'digital-marketing': 'Digital Marketing', 'influencer-marketing': 'Influencer Marketing', 'ai-automation': 'AI Automation'}
HUB_ICON = {'website-development': 'monitor', 'digital-marketing': 'trending-up', 'influencer-marketing': 'megaphone', 'ai-automation': 'bot'}

P = {}
def page(slug, **k): P[slug] = k

# ---------- hubs ----------
page('website-development', name='Website Development', kw='website development company in Bengaluru',
  title='Website Development Company in Bangalore | By2Pixels',
  desc='Website development company in Bangalore (Bengaluru): custom websites, e-commerce stores, landing pages and web apps. Fast, mobile-first, built to rank and convert.',
  h1=['Website development', 'company in Bengaluru'], tag='Websites that look sharp and sell harder.',
  faqs=[('Where is your website development company based?', 'In Bangalore (Bengaluru), Karnataka. We work with businesses across Bangalore and with clients in India, the UK, the USA and Australia.'),
        ('What kind of websites do you build?', 'Business websites, e-commerce stores, landing pages for ads, and web and mobile apps. Every site is custom designed, mobile-first and set up for Google from the start.'),
        ('Will my website be SEO friendly?', 'Yes. We build with clean code, fast loading, proper headings, meta tags, structured data and a sitemap, so search engines can read and rank every page.'),
        ('Do you redesign existing websites?', 'Yes. We can rebuild an existing site on a faster, more modern setup while keeping the pages and content that already rank.'),
        ('Do you provide hosting and maintenance?', 'Yes. We offer hosting, security updates, backups and monthly maintenance after launch.')])
page('digital-marketing', name='Digital Marketing', kw='digital marketing agency in Bengaluru',
  title='Digital Marketing Agency in Bangalore | By2Pixels',
  desc='Digital marketing agency in Bangalore (Bengaluru): SEO, Google and Meta ads, social media, LinkedIn B2B, email and analytics, focused on leads and revenue.',
  h1=['Digital marketing', 'agency in Bengaluru'], tag='Marketing that shows up on the P&L.',
  faqs=[('Where is your digital marketing agency based?', 'In Bangalore (Bengaluru), Karnataka. We work with businesses across Bangalore and with clients in India, the UK, the USA and Australia.'),
        ('Which digital marketing services do you offer?', 'SEO, Google and Meta ads, social media marketing, LinkedIn B2B marketing, email and CRM marketing, and analytics and reporting.'),
        ('How do you measure results?', 'Against leads, sales and cost per acquisition, not just impressions. Conversion tracking is set up before campaigns go live, and you get plain-language monthly reports.'),
        ('Do you work with small businesses?', 'Yes. We work with local businesses and growing brands, and we plan channels around your budget and your customers.'),
        ('Can you run ads and SEO together?', 'Yes. Ads bring enquiries quickly while SEO builds traffic that keeps coming, and we plan both around the same goals.')])
page('influencer-marketing', name='Influencer Marketing', kw='influencer marketing agency in Bengaluru',
  title='Influencer Marketing Agency in Bangalore | By2Pixels',
  desc='Influencer marketing agency in Bangalore (Bengaluru): creator and celebrity sourcing, campaign management, reels and video production, contracts and performance tracking.',
  h1=['Influencer marketing', 'agency in Bengaluru'], tag='Influence that feels real, not rented.',
  faqs=[('Where is your influencer marketing agency based?', 'In Bangalore (Bengaluru), Karnataka. We work with businesses across Bangalore and with clients in India, the UK, the USA and Australia.'),
        ('How do you choose influencers for my brand?', 'We shortlist creators by audience fit, engagement and content style, not follower count alone, then match them to your budget and goals.'),
        ('Do you work with micro influencers?', 'Yes. We work across nano, micro, macro and celebrity tiers, and many brands get the best trust and engagement from micro creators.'),
        ('Who handles contracts and payments to creators?', 'We negotiate rates, deliverables and usage rights and put them in writing before any content is made.'),
        ('How do you track influencer campaign results?', 'We track reach, engagement and conversions per creator and per post, using tracking links and codes, and report after every campaign.')])
page('ai-automation', name='AI Automation', kw='AI automation agency in Bengaluru',
  title='AI Automation Agency in Bangalore | WhatsApp Chatbots | By2Pixels',
  desc='AI automation agency in Bangalore (Bengaluru): AI chatbots, voice bots, WhatsApp and Instagram automation, lead qualification, booking and review generation.',
  h1=['AI automation', 'for growing businesses'], tag='Automation that never clocks out.',
  faqs=[('Where is your AI automation agency based?', 'In Bangalore (Bengaluru), Karnataka. We work with businesses across Bangalore and with clients in India, the UK, the USA and Australia.'),
        ('What can AI automation do for my business?', 'Answer common questions, capture and qualify leads, book appointments, send reminders and ask happy customers for reviews, on WhatsApp, Instagram, your website and phone.'),
        ('Will the bot replace my team?', 'No. It handles the repetitive questions and hands conversations to your team when a person is needed.'),
        ('Which tools can it connect to?', 'Your calendar, CRM, WhatsApp Business, Instagram DMs and website forms, depending on the tools you already use.'),
        ('Which businesses is it best for?', 'Businesses that answer the same questions all day: clinics, salons, real estate, restaurants, fitness studios, coaching, home services and e-commerce.')])

# ---------- website development ----------
page('custom-web-development', kw='custom website development company in Bangalore', title='Custom Website Development Company in Bangalore | By2Pixels',
  desc='Custom website development in Bangalore (Bengaluru). We design and code fast, SEO-ready websites and web apps in React and Next.js, built around your business.',
  h1=['Custom website development', 'in Bangalore'],
  tag='Websites designed and coded for your business, from the first sketch to launch.',
  more=dict(pill='Is it right for you?', h2='When a custom website makes sense',
    lead="A custom build isn't always the answer. If you need a simple site in a hurry, a well-built template can be enough, and we'll say so on the first call. Custom development pays off when one of these sounds like you.",
    cards=[('Features a template can\'t handle', 'Customer logins, quote calculators, booking flows, member areas or a product catalogue linked to your stock.'),
           ('Most visitors are on mobile', 'People find you on Google or through ads on their phones, and a slow page loses them before it loads.'),
           ('You want to rank in Bangalore', 'Competitive searches need full control over page structure, speed and content, which page builders make hard.'),
           ('Your current site holds you back', 'It is slow, hard to edit or breaks after every plugin update.'),
           ('You plan to keep growing it', 'New pages, services and tools get added over the years, so the code has to be easy to build on.'),
           ('You serve more than one city or country', 'Separate pages for each location or market, each written to rank where your customers search.')],
    note='We have built websites for The Tribe, a fitness brand, and MBQS, a UK quantity surveying firm, and work with businesses across Bangalore and in India, the UK, the USA and Australia.'),
  faqs=[('What is the difference between a custom website and a template?', 'A custom website is designed and coded around your business, so it loads faster, carries no unused code and can do exactly what you need. A template is shared with many other sites, and changing how it works is often hard or impossible.'),
        ('How much does a custom website cost in Bangalore?', 'It depends on the number of pages, the features and the tools it connects to. After a free call we send a written quote for your project, so you know the cost before any work starts.'),
        ('How long does it take to build a custom website?', 'A small business site takes far less time than a web app with logins and payments. We agree a timeline with you along with the quote, before we start.'),
        ('Which technologies do you use?', 'Mostly React and Next.js for the front-end, with a back-end and database chosen to fit the project. We explain the choice in plain terms before we start.'),
        ('Can I update the website myself?', 'Yes. We can set up an easy way for your team to edit text, images and pages without touching code.'),
        ('Is a custom website good for SEO?', 'Yes. Fast loading, clean code, proper headings, schema markup and a sitemap help Google crawl and rank your pages, and we set all of these up before launch.'),
        ('Do you work with businesses outside Bangalore?', 'Yes. We are based in Bengaluru and work with clients across India and in the UK, the USA and Australia, over calls and WhatsApp.')])
page('ecommerce-website-development', kw='e-commerce website development in Bengaluru', title='Ecommerce Website Development Company in Bangalore | By2Pixels',
  desc='Ecommerce website development company in Bangalore (Bengaluru): online stores with payments, product filters, inventory and fast checkout, built to sell on mobile.',
  h1=['E-commerce website', 'development'],
  faqs=[('Which payment gateways can you add?', 'We integrate the payment gateways your business uses, including popular Indian options for UPI, cards and net banking.'),
        ('Can customers shop easily on mobile?', 'Yes. Every store is designed mobile-first, with fast product pages, filters and a short checkout.'),
        ('Can you move my existing store to a new platform?', 'Yes. We can migrate products, customers and orders and set up redirects so you keep your search rankings.')])
page('landing-page-design', kw='landing page design services', title='Landing Page Design for Ads & Leads | By2Pixels Bengaluru',
  desc='High-converting landing page design for Google and Meta ads. One page, one goal: more enquiries from the traffic you already pay for.',
  h1=['Landing page', 'design that converts'],
  faqs=[('Why do I need a landing page for my ads?', 'A landing page matches the ad the visitor clicked and has one clear action, so more of your paid clicks turn into enquiries than on a general home page.'),
        ('Do you A/B test landing pages?', 'Yes. We can test headlines, offers and forms to find the version that brings the most leads.'),
        ('Will the landing page track conversions?', 'Yes. We connect form submissions and calls to Google Ads, Meta and Google Analytics so you can see which ads bring leads.')])
page('ux-ui-design', kw='UX UI design agency in Bengaluru', title='UX/UI Design Agency in Bangalore | By2Pixels',
  desc='UX and UI design in Bengaluru for websites and apps: research, wireframes, interface design and prototypes that make products easy to use.',
  h1=['UX / UI design', 'for websites and apps'],
  faqs=[('What is the difference between UX and UI design?', 'UX design shapes how a product works and how easily people reach their goal. UI design is how every screen looks: layout, type, colour and components.'),
        ('Do you design apps as well as websites?', 'Yes. We design websites, web apps, dashboards and mobile app screens.'),
        ('Will I see the design before development starts?', 'Yes. You review wireframes and clickable prototypes before anything is built.')])
page('web-mobile-app-development', kw='web and mobile app development in Bengaluru', title='Web & Mobile App Development Company in Bangalore | By2Pixels',
  desc='Web app, progressive web app and MVP development in Bengaluru: dashboards, admin panels and API integrations built to scale past your first users.',
  h1=['Web & mobile app', 'development'],
  faqs=[('What is a progressive web app?', 'A web app that installs from the browser and works like a mobile app, without going through an app store.'),
        ('Can you build an MVP to test my idea?', 'Yes. We build lean first versions with the core features you need to validate the idea with real users.'),
        ('Do you support the app after launch?', 'Yes. We keep developing features and fixing issues as real user feedback comes in.')])
page('website-hosting-maintenance', kw='website maintenance services in Bengaluru', title='Website Hosting & Maintenance in Bangalore | By2Pixels',
  desc='Managed website hosting and maintenance in Bengaluru: security updates, backups, uptime monitoring and speed fixes so your site stays fast and safe.',
  h1=['Website hosting', '& maintenance'],
  faqs=[('What is included in website maintenance?', 'Security and software updates, backups, uptime monitoring, speed checks and small content changes.'),
        ('Can you maintain a website you did not build?', 'Yes. We review the site first, then take over updates, backups and monitoring.'),
        ('What happens if my website goes down?', 'Monitoring alerts us, and we work to restore the site from backups and fix the cause.')])

# ---------- digital marketing ----------
page('seo-services', kw='SEO services in Bengaluru', title='SEO Company in Bangalore | SEO Services | By2Pixels',
  desc='SEO company in Bangalore (Bengaluru) for SEO services: technical audits, on-page SEO, keyword research, local SEO and Google Business Profile, content and link building.',
  h1=['SEO services', 'in Bengaluru'],
  faqs=[('How long does SEO take to show results?', 'SEO builds over months, not days. Technical fixes can help quickly, while rankings for competitive keywords grow steadily as content and authority build.'),
        ('Do you do local SEO for Google Maps?', 'Yes. We optimise your Google Business Profile, reviews, local pages and citations so you show up in the map pack for nearby searches.'),
        ('Do you guarantee first-page rankings?', 'No honest agency can guarantee rankings, because Google decides them. We guarantee the work: fixes, content and links done properly, and reported every month.'),
        ('What is included in an SEO audit?', 'Site speed, crawling and indexing, page titles and meta tags, content gaps, backlinks and how you compare with the competitors who rank above you.')])
page('google-meta-ads', kw='Google Ads and Meta Ads agency in Bengaluru', title='Google Ads & Meta Ads Agency in Bangalore | By2Pixels',
  desc='Google Ads and Meta (Facebook and Instagram) ads management in Bengaluru, judged on cost per lead and return on ad spend, with full conversion tracking.',
  h1=['Google & Meta ads', 'management'],
  faqs=[('Which is better, Google Ads or Meta Ads?', 'Google Ads reaches people already searching for what you sell. Meta Ads creates demand among people who match your audience. Most businesses do best with both, planned around the budget.'),
        ('How much should I spend on ads?', 'It depends on your market, your goals and what a customer is worth to you. We recommend a starting budget on the free call and adjust it as results come in.'),
        ('Do you set up conversion tracking?', 'Yes. Calls, forms and purchases are tracked before campaigns go live, so every rupee is judged on leads and sales.')])
page('social-media-marketing', kw='social media marketing agency in Bengaluru', title='Social Media Marketing Agency in Bangalore | By2Pixels',
  desc='Social media marketing agency in Bangalore (Bengaluru): content calendars, reels and posts, community management and reporting for Instagram, Facebook and LinkedIn.',
  h1=['Social media', 'marketing'],
  faqs=[('Which social media platforms do you manage?', 'Mainly Instagram, Facebook and LinkedIn, chosen by where your customers spend their time.'),
        ('Do you create the content too?', 'Yes. We plan the calendar and produce posts, reels and stories in your brand style.'),
        ('Do you reply to comments and messages?', 'Yes. Community management can be included, and replies can be automated with our Instagram automation.')])
page('linkedin-b2b-marketing', kw='LinkedIn B2B marketing agency', title='LinkedIn & B2B Marketing Agency in Bangalore | By2Pixels',
  desc='LinkedIn ads, founder content and account-based outreach that bring B2B leads worth a sales call, for long sales cycles and high-value deals.',
  h1=['LinkedIn & B2B', 'marketing'],
  faqs=[('Is LinkedIn good for B2B lead generation?', 'Yes. LinkedIn lets you target by job title, industry and company size, which suits B2B products and services with high deal values.'),
        ('Do you manage founder or company LinkedIn profiles?', 'Yes. We plan and write content for founder and company pages to build trust with decision-makers.'),
        ('Can you run LinkedIn ads?', 'Yes. We set up and manage LinkedIn ad campaigns, including lead-gen forms and conversion tracking.')])
page('email-crm-marketing', kw='email marketing and CRM automation', title='Email Marketing & CRM Automation in Bangalore | By2Pixels',
  desc='Email marketing and CRM automation: welcome flows, abandoned-cart emails, newsletters and lifecycle campaigns that turn one-time buyers into repeat customers.',
  h1=['Email & CRM', 'marketing'],
  faqs=[('What email automations should every business have?', 'A welcome series, abandoned cart or enquiry follow-ups, post-purchase emails and win-back emails for customers who have gone quiet.'),
        ('Which CRM and email tools do you work with?', 'We work with the tools you already use, or recommend one that fits your size and budget.'),
        ('Will my emails land in spam?', 'We set up domain authentication and clean list practices that help emails reach the inbox.')])
page('analytics-reporting', kw='marketing analytics and reporting services', title='Marketing Analytics & Reporting Dashboards | By2Pixels',
  desc='Google Analytics 4, conversion tracking and clear monthly dashboards that show traffic, leads, cost per lead and ROI across every marketing channel.',
  h1=['Marketing analytics', '& reporting'],
  faqs=[('Do you set up Google Analytics 4?', 'Yes. We set up GA4, Google Tag Manager and conversion events for calls, forms and purchases.'),
        ('What will my monthly report show?', 'Traffic, leads, cost per lead, sales where they can be tracked, and what we plan to change next, in plain language.'),
        ('Can you combine data from different channels?', 'Yes. We bring website, ads and social data into one dashboard so you can compare channels side by side.')])

# ---------- influencer marketing ----------
page('creator-celebrity-sourcing', kw='influencer and celebrity sourcing', title='Influencer & Celebrity Sourcing in India | By2Pixels',
  desc='Find creators and celebrities who fit your brand: audience-checked influencer sourcing across Instagram and YouTube, from micro creators to celebrities.',
  h1=['Creator & celebrity', 'sourcing'],
  faqs=[('How do you check that an influencer is genuine?', 'We review audience quality, engagement patterns, past brand work and content style before we shortlist anyone.'),
        ('Can you get celebrities for brand campaigns?', 'Yes. We approach celebrity and mainstream talent for endorsement campaigns that need wider reach and credibility.'),
        ('Do you find regional creators?', 'Yes. We shortlist creators by city, language and niche when your customers are local.')])
page('influencer-campaign-management', kw='influencer campaign management', title='Influencer Campaign Management Agency | By2Pixels Bengaluru',
  desc='End-to-end influencer campaign management: briefs, creator coordination, content approvals, posting schedules and reporting, all handled for you.',
  h1=['Influencer campaign', 'management'],
  faqs=[('What does campaign management include?', 'Creator briefs, timelines, content reviews, posting schedules, follow-ups and the final performance report.'),
        ('Can I approve content before it goes live?', 'Yes. Every piece of content is reviewed against your brief and approved by you before posting.'),
        ('Can you run campaigns with many creators at once?', 'Yes. We coordinate multiple creators so posts go out on a planned schedule for maximum combined reach.')])
page('ugc-video-production', kw='UGC video production', title='UGC Video Production for Ads & Reels | By2Pixels Bengaluru',
  desc='User-generated content (UGC) videos for ads, reels and shorts: real-person content scripted around what your buyers ask, made to perform on social.',
  h1=['UGC video', 'production'],
  faqs=[('What is UGC content?', 'User-generated content is video made in the style of a real customer: unpolished, honest and native to social feeds, which often makes it perform better in ads.'),
        ('Can I use UGC videos in my ads?', 'Yes. Usage rights for ads are agreed with the creator before production.'),
        ('Which formats do you make?', 'Vertical videos for Instagram reels, YouTube shorts and ads, plus cut-downs and hooks for testing.')])
page('talent-ambassador-programs', kw='brand ambassador programs', title='Brand Ambassador & Long-Term Influencer Programs | By2Pixels',
  desc='Long-term brand ambassador programs with creators: recurring content and lasting partnerships that build trust instead of one-off posts that fade.',
  h1=['Brand ambassador', 'programs'],
  faqs=[('Why choose a long-term ambassador over one-off posts?', 'Repeated mentions from the same trusted creator build familiarity and trust, which a single post rarely does.'),
        ('How long does an ambassador program run?', 'It is agreed with you and the creator, usually across several months of planned content.'),
        ('Can ambassadors attend events or launches?', 'Yes. Appearances and launches can be included in the agreement.')])
page('influencer-contracts-negotiation', kw='influencer contracts and negotiation', title='Influencer Contracts & Rate Negotiation | By2Pixels',
  desc='Influencer contracts and fee negotiation handled for you: fair rates, clear deliverables, usage rights and exclusivity, with no surprise invoices later.',
  h1=['Influencer contracts', '& negotiation'],
  faqs=[('What should an influencer contract include?', 'Deliverables, deadlines, fees, approval steps, usage rights, exclusivity and what happens if a post is late or removed.'),
        ('What are content usage rights?', 'They decide where and for how long you can reuse a creator’s content, for example in ads or on your website.'),
        ('Do you negotiate influencer fees?', 'Yes. We benchmark rates and negotiate fair fees and deliverables before anything is signed.')])
page('influencer-performance-tracking', kw='influencer marketing performance tracking', title='Influencer Performance Tracking & ROI | By2Pixels',
  desc='Track influencer marketing ROI per creator and per post: reach, engagement, clicks, codes and conversions in one clear report after every campaign.',
  h1=['Influencer performance', 'tracking'],
  faqs=[('How do you measure influencer ROI?', 'With unique links, discount codes and platform insights, we connect each creator’s posts to clicks, sign-ups and sales.'),
        ('What does the campaign report include?', 'Reach, engagement, clicks and conversions per creator and per post, plus what to keep and change next time.'),
        ('Can you track campaigns run by my own team?', 'Yes. We can set up the tracking and reporting even if you manage the creators yourself.')])

# ---------- AI automation ----------
page('ai-chatbots-voice-bots', kw='AI chatbot development in Bengaluru', title='AI Chatbot & Voice Bot Development in Bangalore | By2Pixels',
  desc='AI chatbots and voice bots for websites, WhatsApp and phone lines that answer questions, qualify leads and book appointments 24/7 in your brand voice.',
  h1=['AI chatbots', '& voice bots'],
  faqs=[('Where can an AI chatbot be used?', 'On your website, WhatsApp, Instagram and phone lines, wherever customers ask you questions.'),
        ('Will the chatbot sound like my business?', 'Yes. Scripts and answers are written around your services, prices and tone, and tested before launch.'),
        ('Can the bot hand over to a person?', 'Yes. When a question needs a human, the conversation is passed to your team with the details already collected.')])
page('whatsapp-automation', kw='WhatsApp automation for business', title='WhatsApp Automation Company in Bangalore | By2Pixels',
  desc='WhatsApp automation in Bangalore (Bengaluru): instant replies, catalogues, broadcasts, lead capture, bookings and reminders on the WhatsApp Business API.',
  h1=['WhatsApp automation', 'company in Bangalore'],
  faqs=[('Do I need the WhatsApp Business API?', 'For automation at scale, yes. We help set up the WhatsApp Business API on your number and connect it to the bot.'),
        ('Can WhatsApp send automatic replies and reminders?', 'Yes. The bot replies instantly, shares catalogues, books appointments and sends reminders and updates.'),
        ('Can I send broadcast messages?', 'Yes, to customers who have opted in, following WhatsApp’s messaging rules.')])
page('instagram-automation', kw='Instagram DM automation', title='Instagram DM Automation in Bangalore | By2Pixels',
  desc='Instagram DM automation in Bangalore (Bengaluru): instant replies to comments and DMs with prices and links, lead capture and hand-off to your team.',
  h1=['Instagram DM automation', 'in Bangalore'],
  faqs=[('How does comment-to-DM automation work?', 'When someone comments a keyword like “price” on a post or reel, they automatically get a DM with the details or a booking link.'),
        ('Is Instagram automation allowed?', 'Yes, when it uses Instagram’s official messaging tools, which is how we set it up.'),
        ('Can the leads go into my CRM?', 'Yes. Names and contact details collected in the DM can be sent to your CRM or a spreadsheet.')])
page('lead-qualification', kw='automated lead qualification', title='Automated Lead Qualification with AI | By2Pixels',
  desc='AI lead qualification that asks the right questions, scores every enquiry and sends only sales-ready leads to your team, with the details already collected.',
  h1=['Automated lead', 'qualification'],
  faqs=[('What is lead qualification?', 'Finding out whether an enquiry is a good fit, for example budget, location, need and timing, before your team spends time on a call.'),
        ('Where does qualification happen?', 'In the chat on your website, WhatsApp or Instagram, or right after a form is submitted.'),
        ('What happens to leads that are not ready?', 'They can be sent helpful information and follow-ups automatically until they are ready to talk.')])
page('automated-booking-systems', kw='online appointment booking system', title='Automated Appointment Booking System | By2Pixels',
  desc='Online booking systems that let customers book, reschedule and pay any time, synced to your calendar and connected to WhatsApp and your website.',
  h1=['Automated booking', 'systems'],
  faqs=[('Can customers book on WhatsApp?', 'Yes. Customers can pick a time in WhatsApp, on your website or through a booking link.'),
        ('Will bookings sync with my calendar?', 'Yes. Bookings go straight into your calendar so slots are never double-booked.'),
        ('Can customers reschedule or cancel themselves?', 'Yes, within the rules you set.')])
page('appointment-reminders', kw='automated appointment reminders', title='Automated Appointment Reminders on WhatsApp & SMS | By2Pixels',
  desc='Automated appointment reminders on WhatsApp, SMS and email that cut no-shows, with confirm and reschedule options built into every message.',
  h1=['Automated appointment', 'reminders'],
  faqs=[('How do appointment reminders reduce no-shows?', 'Customers are reminded at the right times and can confirm or reschedule in one tap, so empty slots can be refilled.'),
        ('Which channels can reminders use?', 'WhatsApp, SMS and email.'),
        ('When are reminders sent?', 'On a schedule you choose, for example a day before and a few hours before the appointment.')])
page('review-generation', kw='Google review generation', title='Google Review Generation in Bangalore | By2Pixels',
  desc='Automated Google review requests after every visit or purchase, so happy customers leave 5-star reviews and your business climbs in Google Maps.',
  h1=['Google review generation', 'in Bangalore'],
  faqs=[('How do you get more Google reviews?', 'We send a short, friendly review request by WhatsApp, SMS or email right after a good visit or purchase, with a one-tap link to your Google review page.'),
        ('Is it allowed to ask customers for reviews?', 'Yes. Google allows asking for reviews. It does not allow buying reviews or offering rewards for them, and we never do.'),
        ('Do more reviews help local SEO?', 'Yes. The number, quality and freshness of reviews are among the signals for ranking in Google Maps.')])

# ---------- new service pages (Dec 18 2026) ----------
page('aeo-geo-services', name='AEO & GEO Services', kw='AEO and GEO services in Bangalore', title='AEO & GEO Services in Bangalore | AI Search Optimisation | By2Pixels',
  desc='AEO and GEO services in Bangalore (Bengaluru): get your business named in ChatGPT, Gemini, Perplexity and Google AI Overviews. From ₹6,999/month plus taxes.',
  h1=['AEO & GEO services', 'in Bangalore'], faqs=[])
page('local-seo-google-business-profile', name='Local SEO & Google Business Profile', kw='local SEO services in Bangalore', title='Local SEO & Google Business Profile Services in Bangalore | By2Pixels',
  desc='Local SEO and Google Business Profile management in Bangalore (Bengaluru): show up in Google Maps with an optimised profile, genuine reviews and citations.',
  h1=['Local SEO services', 'in Bangalore'], faqs=[])
page('ai-voice-agents', name='AI Voice Agents', kw='AI voice agent in Bangalore', title='AI Voice Agent & AI Calling Agent in Bangalore | By2Pixels',
  desc='AI voice agents in Bangalore (Bengaluru) that answer calls, call back enquiries, qualify leads and book appointments, for clinics, real estate and more.',
  h1=['AI voice agents', 'in Bangalore'], faqs=[])
page('crm-development', name='CRM Development', kw='CRM development company in Bangalore', title='CRM Development Company in Bangalore | Custom CRM | By2Pixels',
  desc='CRM development in Bangalore (Bengaluru): leads from your website, ads, WhatsApp and calls in one place, with a pipeline, reminders and reports. From ₹9,999 plus taxes.',
  h1=['CRM development', 'in Bangalore'], faqs=[])

page('reels-video-production', name='Reels & Video Production', kw='reels video production in Bangalore', title='Reels & Video Production in Bangalore | By2Pixels',
  desc='Reels and short video production in Bangalore (Bengaluru): Instagram reels, YouTube shorts and video ads, planned, shot and edited every month for your brand.',
  h1=['Reels and video production', 'in Bangalore'], faqs=[])
page('shopify-store-development', name='Shopify Store Development', kw='Shopify developer in Bangalore', title='Shopify Store Development in Bangalore | Shopify Developer | By2Pixels',
  desc='Shopify store development in Bangalore (Bengaluru): Shopify setup, theme design, Indian payment gateways, shipping, apps and store migration for D2C brands.',
  h1=['Shopify store development', 'in Bangalore'], faqs=[])
page('ai-ad-creatives', name='AI Ad Creatives', kw='AI ad creatives in Bangalore', title='AI Ad Creatives & AI Product Photos in Bangalore | By2Pixels',
  desc='AI ad creatives and AI product photos in Bangalore (Bengaluru): ad images, banners and short video ads made with AI and checked by designers, for Meta and Google ads.',
  h1=['AI ad creatives', 'in Bangalore'], faqs=[])

# ---------- company & legal ----------
page('about-us', kind='about', name='About Us', kw='about By2Pixels', title='About By2Pixels | Digital Marketing Agency in Bangalore',
  desc='By2Pixels is a Bengaluru digital agency, founded in 2025, building websites, marketing and influencer campaigns and AI automation for growing brands.',
  h1=['About', 'By2Pixels'], tag='We build digital experiences that help businesses grow.',
  faqs=[('When was By2Pixels founded?', 'By2Pixels was founded in 2025 in Bengaluru.'),
        ('Where are you based?', 'In Bengaluru (Bangalore), Karnataka, India.'),
        ('Who do you work with?', 'Local businesses and growing brands in 4 countries: India, UK, USA and Australia.')])
page('why-choose-us', kind='why', name='Why Choose Us', kw='why choose By2Pixels', title='Why Choose By2Pixels | Bengaluru Digital Agency',
  desc='Why brands choose By2Pixels: one team for web, marketing, influencers and AI, data-led decisions, a dedicated manager and plain-language reporting.',
  h1=['Why choose', 'By2Pixels'], tag='The team that answers the phone, hits deadlines and shows where the money went.',
  faqs=[('Will I have one point of contact?', 'Yes. You get a dedicated project manager who knows your account.'),
        ('How often will I get reports?', 'You get plain-language monthly reports, with updates in between while work is in progress.'),
        ('Can you handle web, marketing and automation together?', 'Yes. One team plans and runs all four, so your website, campaigns and automation work together.')])
page('pricing', kind='pricing', name='Pricing', kw='website, SEO and AI automation prices in Bangalore', title='Website, SEO & AI Automation Prices in Bangalore | By2Pixels',
  desc='By2Pixels starting prices (plus taxes): websites from ₹9,999, SEO from ₹6,999/month, AEO & GEO from ₹6,999/month, AI automation from ₹7,999, apps from ₹19,999, CRM from ₹9,999.',
  h1=['Clear', 'starting prices'], tag='What websites, SEO, AEO and GEO, AI automation, apps and CRM cost at By2Pixels in Bengaluru.',
  faqs=[('How much does a website cost in Bangalore?', 'At By2Pixels, business websites start from ₹9,999 plus taxes. The final price depends on the number of pages, the features and whether you need an online store or a web app.'),
        ('How much does SEO cost per month in Bangalore?', 'SEO starts from ₹6,999 per month plus taxes. The final price depends on the size of your site, how competitive your searches are and how much content is needed.'),
        ('What are AEO and GEO, and what do they cost?', 'AEO (answer engine optimisation) and GEO (generative engine optimisation) help your business get named in answers from ChatGPT, Gemini, Perplexity and Google AI Overviews. At By2Pixels it starts from ₹6,999 per month plus taxes.'),
        ('How much does AI automation cost?', 'AI automation for WhatsApp, Instagram, your website or phone starts from ₹7,999 plus taxes. The final price depends on the channels, the number of flows and the tools it connects to.'),
        ('How much does mobile app development cost?', 'Mobile app development starts from ₹19,999 plus taxes. The final price depends on the features, the number of user types and the integrations.'),
        ('How much does a CRM cost?', 'A CRM set up for your business starts from ₹9,999 plus taxes. The final price depends on your sales process, the number of users and the tools it connects to.'),
        ('Are these prices with GST?', 'No. All prices are starting prices plus taxes (GST). Your written quote shows the final price and the taxes before any work starts.'),
        ('How much does an e-commerce website cost?', 'E-commerce websites are priced per project, because the cost depends on the number of products, payments, delivery and the features you need. Contact us for a quote.'),
        ('Can I combine services?', 'Yes. Many businesses start with a website and add SEO, AEO and GEO or automation later. Ask for a combined quote on the free call.')])
page('privacy-policy', kind='legal', name='Privacy Policy', title='Privacy Policy | By2Pixels', desc='How By2Pixels collects, uses and protects the information you share through www.by2pixels.com.', h1=['Privacy', 'policy'])
page('terms', kind='legal', name='Terms of Service', title='Terms of Service | By2Pixels', desc='The terms that apply when you use www.by2pixels.com and By2Pixels services.', h1=['Terms of', 'service'])
