# Builds the site: index.html from index.src.html, and every inner page from _src/content.
# Run: python3 _src/build.py
import re, pathlib, html, json, random, shutil, sys, datetime
from PIL import Image
root = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root/'_src/content'))
from seo import P, HUBS, HUB_NAMES, HUB_ICON
OLD_RAW = (root/'_src/content/old.json').read_text()
for a, b in [('by an established in-house team', 'by one in-house team'), ('for established businesses and ambitious challengers alike', 'for growing businesses')]:
    OLD_RAW = OLD_RAW.replace(a, b)
OLD_RAW = OLD_RAW.replace('\\u2014', '\u2014')
OLD = json.loads(OLD_RAW)
def undash(v):
    # em dashes read as machine-written copy: use a comma, or a colon before a closing list
    if isinstance(v, str):
        # a pair of dashes around a list becomes brackets; a dash before a closing list becomes a colon; any other dash a comma
        v = re.sub(r'\s*\u2014\s*([^\u2014.]+?)\s*\u2014\s*', lambda m: f' ({m.group(1)}) ' if ',' in m.group(1) else f', {m.group(1)}, ', v)
        v = re.sub(r'\s*\u2014\s*not\s[^.]*(?=[.]|$)', '', v)
        v = re.sub(r'\s*\u2014\s*(?=\S)(?!(?:run|let|brands|instantly|instantly|trained|so|from|with|they|any|answering|and|but|which|that)\b)([^\u2014.]*,[^\u2014.]*)(?=[.]|$)', r': \1', v)
        v = re.sub(r'\s*\u2014\s*', ', ', v)
        v = re.sub(r',\s*,', ',', v).replace(' )', ')')
        # drop trailing contrast clauses ("..., not just X." / "... instead of X.") and keep the positive fact
        v = re.sub(r'(?:,\s+(?:not just|not)|\s+(?:rather than|instead of))\s+[^.,;:!?()]*(?=[.;!?]|$)', '', v)
        return v.replace('escalate seamlessly', 'hand over to your team')
    if isinstance(v, list): return [undash(x) for x in v]
    if isinstance(v, dict): return {k: undash(x) for k, x in v.items()}
    return v
OLD = {k: {**undash(v), 'eyebrow': v.get('eyebrow', '')} for k, v in OLD.items()}

# rewritten copy (_src/content/pagecopy.py) wins over old.json and seo.py
from pagecopy import C as COPY
for _slug in COPY:
    if _slug not in OLD:  # new pages (Dec 2026) have no old.json body: start from an empty intro + process section
        OLD[_slug] = {'title': '', 'desc': '', 'eyebrow': P[_slug]['name'], 'h1': '', 'sub': '', 'sections': [
            {'cls': '', 'eyebrow': P[_slug]['name'], 'h2': '', 'p': '', 'cards': [], 'links': [], 'steps': [], 'paras': []},
            {'cls': '', 'eyebrow': 'Our Process', 'h2': 'How we deliver it', 'p': '', 'cards': [], 'links': [], 'steps': [['', '']], 'paras': []}]}
def _sec(o, n, **k):
    return {'cls': '', 'eyebrow': k.get('eyebrow', ''), 'h2': k.get('h2', ''), 'p': k.get('p', ''), 'cards': [list(c) for c in k.get('cards', [])], 'links': [], 'steps': [], 'paras': []}
for slug, c in COPY.items():
    o = OLD[slug]; d = P[slug]
    for key in ('h1', 'tag', 'kw', 'desc', 'title', 'faqs', 'more'):
        if key in c: d[key] = c[key]
    if 'sub' in c: o['sub'] = c['sub']
    secs = [s for s in o['sections'] if s['cls'] != 'stats-band']
    if slug == 'about-us':
        s = o['sections']
        s[0]['eyebrow'], s[0]['h2'] = c['story'][0]; s[0]['p'] = c['story'][1]; s[2]['p'] = c['story'][2]
        s[3]['eyebrow'], s[3]['h2'] = c['values'][0]; s[3]['p'] = c['values'][1]; s[3]['cards'] = [list(x) for x in c['values'][2]]
        continue
    if slug == 'why-choose-us':
        o['sections'][0]['p'] = c['reasons_lead']; o['sections'][0]['cards'] = [list(x) for x in c['cards']]
        continue
    intro = secs[0] if slug in HUBS else next((s for s in secs if s['cards'] and not s['links']), None)
    if intro is None:
        intro = _sec(o, 0, eyebrow=o['eyebrow'].split('\u2014')[-1].strip()); o['sections'].insert(0, intro)
    if 'h2' in c: intro['h2'] = c['h2']
    if 'p' in c: intro['p'] = c['p']
    if 'cards' in c: intro['cards'] = [list(x) for x in c['cards']]
    if 'tiers' in c:
        t = next(s for s in secs if s['cards'] and s is not intro); t['cards'] = [list(x) for x in c['tiers']]
    if 'steps' in c:
        proc = next(s for s in o['sections'] if s['steps']); proc['steps'] = [list(x) for x in c['steps']]; proc['paras'] = [b for a, b in c['steps']]
KIT = pathlib.Path.home()/'.claude/skills/design-taste-frontend/assets/icons/demo'
U = 'https://www.by2pixels.com/'
E = html.escape

# ---------- small parts ----------
def icon(name):
    f = root/f'assets/ui/ui-{name}.svg'
    if not f.exists():
        k = KIT/f'ui-{name}.svg'
        if not k.exists(): raise SystemExit(f'missing icon {name}')
        shutil.copy(k, f)
    svg = f.read_text()
    svg = re.sub(r'<\?xml.*?\?>|<!--.*?-->', '', svg, flags=re.S).strip()
    svg = re.sub(r'<svg[^>]*>', lambda t: re.sub(r'\s(width|height|class)="[^"]*"', '', t.group(0)), svg, count=1)
    return '<span class="i">' + svg.replace('<svg', '<svg aria-hidden="true" focusable="false"', 1) + '</span>'

def drops(seed, n=12, edge=False):
    r = random.Random(seed); o = ''
    for k in range(n):
        if edge:
            side = k % 3
            x, y = (r.randint(1,6), r.randint(10,95)) if side == 0 else ((r.randint(94,99), r.randint(10,95)) if side == 1 else (r.randint(5,95), r.randint(2,9)))
        else:
            x, y = r.randint(3,95), r.randint(8,92)
        o += f'<i style="--x:{x}%;--y:{y}%;--s:{r.choice([5,6,8,9,11,13])}px;--t:{r.uniform(4.5,8):.1f}s;--dl:-{r.uniform(0,8):.1f}s"></i>'
    return f'<span class="drops" aria-hidden="true">{o}</span>'

WORK = {
  'relgrow-lead-generation': ('Real estate · Lead generation', 'Relgrow', 'Website and lead-generation ads for a Bengaluru real estate firm.', 'google-meta-ads.html'),
  'mb-quantity-surveying-digital-marketing': ('Construction · UK', 'MB Quantity Surveying', 'Website and digital marketing for a UK surveying firm.', 'digital-marketing.html'),
  'sri-sai-gold-palace-influencer-marketing': ('Jewellery · Influencers', 'Sri Sai Gold Palace', 'Creator campaigns for a Bengaluru jeweller.', 'influencer-marketing.html'),
  'detailing-daddy-influencer-marketing': ('Automotive · Influencers', 'Detailing Daddy', 'Influencer marketing for a car detailing brand.', 'influencer-marketing.html'),
  'the-tribe-website': ('Fitness · Website', 'The Tribe', 'Website for a movement and martial arts studio.', 'custom-web-development.html'),
  'taneira-ecommerce': ('Fashion · E-commerce', 'Taneira', 'Online saree store with filters and fast checkout.', 'ecommerce-website-development.html'),
}
def workcard(slug, link=True):
    tag, title, desc, href = WORK[slug]
    w, h = Image.open(root/f'assets/img/work/{slug}-600.jpg').size
    W, _ = Image.open(root/f'assets/img/work/{slug}.jpg').size
    return (f'<a class="wcard" href="{href}" data-r><div class="wcard__img">{drops(slug, 14, True)}<div class="browser"><div class="browser__bar"><i></i><i></i><i></i></div>'
            f'<img src="assets/img/work/{slug}-600.jpg" srcset="assets/img/work/{slug}-600.jpg {w}w, assets/img/work/{slug}.jpg {W}w" sizes="(max-width:860px) 92vw, 540px" alt="{E(title)} website by By2Pixels" width="{w}" height="{h}" loading="lazy"></div></div>'
            f'<div class="wcard__b"><div><span class="mono">{tag}</span><h3>{title}</h3><p>{desc}</p></div><span class="arr">{icon("arrow-right")}</span></div></a>')

def qa_html(faqs, start=0):
    o = ''
    for n, (q, a) in enumerate(faqs, start + 1):
        o += (f'<div class="qa"><button type="button" aria-expanded="false" aria-controls="qa{n}">{E(q)}<span class="pl">{icon("plus")}</span></button>'
              f'<div class="qa__a" id="qa{n}"><div><p>{E(a)}</p></div></div></div>')
    return o
def faq_schema(faqs, url):
    return {'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs]}

def name_of(slug):
    if slug in P and P[slug].get('name'): return P[slug]['name']
    return OLD[slug]['eyebrow'].split('—')[-1].strip() if slug in OLD else slug
def hub_of(slug):
    for h, subs in HUBS.items():
        if slug in subs: return h
    return None

# icons for cards, chosen from the words in their titles
ICONS = [(r'audit|crawl|technical', 'scan-search'), (r'keyword|research|discover|sourcing|find', 'search'), (r'local|map|business profile', 'map-pin'),
  (r'content|calendar|writ', 'pen-line'), (r'link|authority|backlink', 'link'), (r'report|dashboard|analytic|track|measure|insight', 'chart-column'),
  (r'google|search ads|ppc', 'target'), (r'meta|facebook|social', 'share-2'), (r'linkedin|b2b|account', 'handshake'),
  (r'email|newsletter|inbox', 'mail'), (r'crm|pipeline|sync|integrat|api|connect', 'plug'), (r'ecommerce|e-commerce|store|checkout|cart|product', 'shopping-cart'),
  (r'payment|pay', 'credit-card'), (r'speed|fast|performance|core web', 'gauge'), (r'secur|ssl|backup|protect', 'shield-check'), (r'host|server|uptime|cloud', 'server'),
  (r'design|ux|ui|wireframe|prototype|interface|brand', 'palette'), (r'mobile|app|pwa|responsive|cross-platform', 'smartphone'), (r'code|develop|custom|build|cms', 'code'),
  (r'landing|page|convert|cta|a/b|test', 'mouse-pointer-click'), (r'video|ugc|film|reel|shoot', 'clapperboard'), (r'contract|negotiat|rights|legal|usage', 'file-text'),
  (r'celebrit|star|talent|ambassador|long-term', 'star'), (r'creator|influencer|campaign', 'users'), (r'whatsapp|chat|dm|message|repl', 'message-circle'),
  (r'voice|call|phone', 'phone'), (r'bot|ai|automat', 'bot'), (r'book|appointment|calendar|schedul', 'calendar-check'), (r'remind|no-show|alert|notif', 'bell'),
  (r'review|rating|reputation', 'star'), (r'lead|qualif|score|capture', 'filter'), (r'hand-?off|human|team|manager|contact', 'users'),
  (r'strategy|plan|roadmap|data', 'compass'), (r'transparen|plain', 'eye'), (r'deliver|launch|quick|reliab', 'rocket'), (r'roi|revenue|sales|growth', 'trending-up'),
  (r'support|maint|update|iterat', 'wrench'), (r'broadcast|catalog', 'megaphone'), (r'story|engagement|comment', 'heart'), (r'mvp|product', 'package')]
def pick_icon(text, used):
    t = text.lower()
    for rx, ic in ICONS:
        if re.search(rx, t) and ic not in used: used.add(ic); return ic
    for ic in ['sparkles', 'zap', 'layers', 'check-check', 'target']:
        if ic not in used: used.add(ic); return ic
    return 'sparkles'

# ---------- page visuals (right side of the page hero) ----------
CHATS = {
  'whatsapp-automation': ('Your business on WhatsApp', [('me', 'Hi, do you have the blue kurta in M size?'), ('bot', 'Yes, it is in stock in M. Here is the link to order, with free delivery in Bengaluru.'), ('me', 'Great, ordering now'), ('bot', 'Thank you! You will get order updates right here on WhatsApp.')]),
  'instagram-automation': ('Instagram DM', [('me', 'Commented “price” on your reel'), ('bot', 'Hi! The weekend package starts from the rates on this page. Want me to hold a slot?'), ('me', 'Yes please, Saturday'), ('bot', 'Done. Share your number and we will confirm on WhatsApp.')]),
  'appointment-reminders': ('Clinic reminders', [('bot', 'Reminder: your appointment is tomorrow at 11:00 am. Reply 1 to confirm or 2 to reschedule.'), ('me', '1'), ('bot', 'Confirmed. See you tomorrow at 11:00 am.')]),
  'review-generation': ('Thank-you message', [('bot', 'Thanks for visiting today! Could you share a quick Google review? It takes 30 seconds.'), ('me', 'Sure, just posted ⭐⭐⭐⭐⭐'), ('bot', 'Thank you so much, it really helps us.')]),
  'lead-qualification': ('Lead check', [('me', 'I am looking for a 2BHK flat'), ('bot', 'Happy to help. Which area, and what budget range are you considering?'), ('me', 'RR Nagar, ready to move'), ('bot', 'Thanks. Our advisor will call you today with matching options.')]),
  'automated-booking-systems': ('Online booking', [('me', 'Can I book a haircut tomorrow evening?'), ('bot', 'Tomorrow has 5:30 pm and 7:00 pm free. Which suits you?'), ('me', '7 pm'), ('bot', 'Booked for 7:00 pm tomorrow. You will get a reminder an hour before.')]),
}
CHATS['ai-chatbots-voice-bots'] = ('Website assistant', [('me', 'Do you offer weekend appointments?'), ('bot', 'Yes, we are open Saturday and Sunday from 10 am. Shall I book one for you?'), ('me', 'Sunday morning'), ('bot', 'Sunday 10:30 am is free. Booked, and the details are on WhatsApp.')])
CHATS['ai-automation'] = CHATS['automated-booking-systems']
CHATS['ai-ad-creatives'] = ('Creative request', [('me', 'Need new ads for our summer sale, 3 products'), ('bot', 'Got it. Send the product photos and the offer, and we will share the first versions for review.'), ('me', 'Sent. Square and story sizes please'), ('bot', 'Done. Your ads are ready in square, portrait and story sizes.')])
CHATS['ai-voice-agents'] = ('AI call · Incoming', [('bot', 'Hello, thanks for calling. I am the clinic’s automated assistant. How can I help?'), ('me', 'I want an appointment this Saturday'), ('bot', 'Saturday 11:30 am is free. Shall I book it?'), ('me', 'Yes please'), ('bot', 'Booked. The details are on your WhatsApp now.')])
WEBPAIRS = [('the-tribe-website', 'taneira-ecommerce'), ('relgrow-lead-generation', 'mb-quantity-surveying-digital-marketing'), ('taneira-ecommerce', 'sri-sai-gold-palace-influencer-marketing'),
            ('mb-quantity-surveying-digital-marketing', 'the-tribe-website'), ('detailing-daddy-influencer-marketing', 'relgrow-lead-generation'), ('sri-sai-gold-palace-influencer-marketing', 'taneira-ecommerce'), ('relgrow-lead-generation', 'the-tribe-website')]

def chat(slug):
    title, msgs = CHATS.get(slug, CHATS['ai-chatbots-voice-bots'])
    body = ''.join(f'<p class="msg{" me" if w == "me" else ""}">{E(t)}<small>{"9:4" + str(i) + " pm"}</small></p>' for i, (w, t) in enumerate(msgs))
    return f'<div class="chat"><div class="chat__top"><span class="av">{icon("bot")}</span><div>{E(title)}<small>Automated replies, 24 hours</small></div></div><div class="chat__body">{body}</div></div>'

def rows_mock(slug, cards, scheme='campaign'):
    st = ['Live', 'Live', 'Ongoing']; w = [86, 72, 58]
    rows = ''.join(f'<div class="row"><p class="row__h"><span class="st">{st[i]}</span><span class="lv">0{i+1}</span></p><b>{E(c[0])}</b><div class="bar__t"><i style="--w:{w[i]}%"></i></div></div>' for i, c in enumerate(cards[:3]))
    return f'<div class="mock"><div class="mock__search">{icon("search")} {scheme}://{slug.split("-")[0]} <span class="caret"></span></div>{rows}</div>'

def creators_mock():
    return (f'<div class="mock creators"><div class="mock__search">{icon("search")} creators://fashion · food · fitness <span class="caret"></span></div>'
      '<div class="creator"><span class="av" style="--c1:#f472b6;--c2:#fb923c"></span><div><b>Lifestyle creator</b><small>Reel · Bengaluru</small></div><img src="assets/icons/instagram.svg" alt="" width="18" height="18"><span class="st">Posted</span></div>'
      '<div class="creator"><span class="av" style="--c1:#22d3ee;--c2:#6366f1"></span><div><b>Tech reviewer</b><small>Video · Karnataka</small></div><img src="assets/icons/youtube.svg" alt="" width="18" height="18"><span class="st">Posted</span></div>'
      '<div class="creator"><span class="av" style="--c1:#facc15;--c2:#f97316"></span><div><b>Food creator</b><small>Reel + story</small></div><img src="assets/icons/instagram.svg" alt="" width="18" height="18"><span class="st wait">In review</span></div></div>')

def browsers(slug):
    a, b = WEBPAIRS[abs(hash(slug)) % len(WEBPAIRS)] if False else WEBPAIRS[sum(map(ord, slug)) % len(WEBPAIRS)]
    def br(s):
        W, H = Image.open(root/f'assets/img/work/{s}.jpg').size
        return f'<div class="browser"><div class="browser__bar"><i></i><i></i><i></i></div><img src="assets/img/work/{s}.jpg" alt="{E(WORK[s][1])} website" width="{W}" height="{H}"></div>'
    return f'<div class="stack">{br(a)}{br(b)}</div>'

def visual(slug, family, cards):
    if family == 'website-development': inner, hud = browsers(slug), ('Build status', 'Live')
    elif family == 'digital-marketing': inner, hud = rows_mock(slug, cards), ('Campaigns', 'Running')
    elif family == 'influencer-marketing': inner, hud = creators_mock(), ('Campaign board', 'Active')
    elif family == 'ai-automation': inner, hud = chat(slug), ('Bot status', 'Online')
    else:
        inner = '<img class="vis__ninja" src="assets/img/ninja.png" alt="Pixel, the By2Pixels ninja" width="236" height="480">'; hud = ('By2Pixels', 'Bengaluru')
    return f'<div class="vis dots-bg" data-r="zoom" style="--d:.2s">{drops(slug + "v", 12)}<p class="hud mono">{hud[0]}<br><b>{hud[1]}</b></p>{inner}</div>'

# ---------- shared chrome ----------
def megamenu():
    cols = ''
    for h, subs in HUBS.items():
        items = ''.join(f'<li><a href="{s}.html">{E(name_of(s))}</a></li>' for s in subs)
        cols += f'<div class="mm__col"><a class="mm__hub" href="{h}.html"><span class="ibox">{icon(HUB_ICON[h])}</span>{HUB_NAMES[h]}</a><ul>{items}</ul></div>'
    return cols
def footcols():
    o = ''
    for h, subs in HUBS.items():
        o += f'<div><a class="foot__h" href="{h}.html">{HUB_NAMES[h]}</a><ul>' + ''.join(f'<li><a href="{s}.html">{E(name_of(s))}</a></li>' for s in subs) + '</ul></div>'
    o += '<div><span class="foot__h">Company</span><ul><li><a href="/">Home</a></li><li><a href="about-us.html">About us</a></li><li><a href="why-choose-us.html">Why choose us</a></li><li><a href="pricing.html">Pricing</a></li><li><a href="/#work">Our work</a></li><li><a href="/#contact">Contact</a></li></ul></div>'
    return f'<nav class="foot__cols" aria-label="Footer">{o}</nav>'

PARTS = {p.stem: p.read_text() for p in (root/'_src/partials').glob('*.html')}

def expand(t, faqs_for_schema=None):
    for k, v in PARTS.items(): t = t.replace('{{part:' + k + '}}', v)
    t = t.replace('{{megamenu}}', megamenu()).replace('{{footcols}}', footcols())
    t = t.replace('{{drops}}', drops('panel', 11))
    t = re.sub(r'\{\{i:([a-z0-9-]+)\}\}', lambda m: icon(m.group(1)), t)
    return t

# ---------- home ----------
def build_home():
    src = (root/'index.src.html').read_text()
    def blip(m):
        name, x, y = m.group(1), m.group(2), m.group(3)
        # pop when the sweep line reaches the icon: the line starts at 12 o'clock and turns clockwise once every 4 s
        import math
        ang = math.degrees(math.atan2(int(x) - 50, 50 - int(y))) % 360
        delay = round(ang / 360 * 4 - 4, 2)
        return f'<span class="blip" style="--x:{x}%;--y:{y}%;--dl:{delay}s"><img src="assets/icons/{name}.svg" alt="" width="20" height="20"></span>'
    ticker = ''.join(f'<div class="tick"><b>{a}</b><span class="mono">{b}</span></div>' for a, b in [('50+', 'brands served'), ('4', 'core services'), ('25+', 'specialist services'), ('4', 'countries with clients'), ('24/7', 'automated replies'), ('1', 'team for web, ads, creators and AI')])
    clients = ''.join(f'<span>{c}</span>' for c in ['Relgrow', 'Taneira', 'Clove Dental', 'OVUM', 'Sri Sai Gold Palace', 'Yashvi', 'The Tribe', 'One Tap', 'IAS BABA', 'MAAC', 'MBQS', 'Voomet', 'Detailing Daddy', 'Samson Solar'])
    out = src.replace('{{ticker}}', ticker).replace('{{clients}}', clients)
    out = re.sub(r'\{\{blip:([a-z-]+):(\d+):(\d+)\}\}', blip, out)
    out = re.sub(r'\{\{work:([a-z-]+):[^}]+\}\}', lambda m: workcard(m.group(1)), out)
    faqs = []
    def qa(m):
        faqs.append((m.group(1), m.group(2))); return qa_html([faqs[-1]], len(faqs) - 1)
    out = re.sub(r'\{\{qa:([^?]+\?):([^}]+)\}\}', qa, out)
    out = expand(out)
    out = out.replace('"{{faqschema}}"', json.dumps(faq_schema(faqs, U), ensure_ascii=False))
    out = out.replace('{{contact_select}}', '')
    assert '{{' not in out, re.findall(r'\{\{[^}]*\}\}', out)[:5]
    (root/'index.html').write_text(clean_urls(out))

# ---------- inner pages ----------
SERVICE_OPT = {'website-development': 'Website development', 'digital-marketing': 'Digital marketing', 'influencer-marketing': 'Influencer marketing', 'ai-automation': 'AI automation'}

# one Organization entity for every page: who runs the business, when it started, what it knows (helps AI answer engines tie mentions to us)
ORG = {'@type': 'Organization', '@id': U + '#org', 'name': 'By2Pixels', 'alternateName': 'By2 Pixels', 'url': U, 'logo': U + 'assets/img/logo-ninja.png',
       'description': 'Digital agency in Bengaluru (Bangalore), India: website development, digital marketing, influencer marketing and AI automation for growing businesses.',
       'slogan': 'One team. Every lead won.', 'foundingDate': '2025', 'foundingLocation': {'@type': 'Place', 'name': 'Bengaluru, Karnataka, India'},
       'founder': {'@type': 'Person', '@id': U + '#founder', 'name': 'Dharshan R', 'jobTitle': 'Managing Director', 'worksFor': {'@id': U + '#org'}, 'sameAs': ['https://www.linkedin.com/in/dharshanweb/']},
       'email': 'contact@by2pixels.com', 'telephone': '+91-9731356699',
       'areaServed': ['India', 'United Kingdom', 'United States', 'Australia'],
       'knowsAbout': ['Website development', 'E-commerce website development', 'Search engine optimisation (SEO)', 'Google Ads', 'Meta ads', 'Social media marketing', 'LinkedIn B2B marketing', 'Shopify store development', 'Influencer marketing', 'Reels and video production', 'WhatsApp automation', 'Instagram DM automation', 'AI chatbots', 'AI voice agents', 'AI ad creatives', 'Appointment booking automation'],
       'sameAs': ['https://www.instagram.com/by2pixels/', 'https://www.facebook.com/profile.php?id=61598045633045', 'https://www.linkedin.com/company/by2pixels/', 'https://x.com/by2pixels', 'https://clutch.co/profile/by2pixels', 'https://www.goodfirms.co/company/by2pixels']}

def head(slug, d, crumbs, extra_graph):
    url = U + slug + '.html'
    graph = [{'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': d['title'], 'description': d['desc'], 'isPartOf': {'@id': U + '#website'}, 'about': {'@id': U + '#business'}, 'inLanguage': 'en-IN', 'breadcrumb': {'@id': url + '#breadcrumb'}},
             {'@type': 'BreadcrumbList', '@id': url + '#breadcrumb', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': U + (h if h != '/' else '')} for i, (n, h) in enumerate(crumbs)]},
             ORG] + extra_graph
    ld = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False)
    t, ds = E(d['title']), E(d['desc'])
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t}</title>
<meta name="description" content="{ds}">
<meta name="robots" content="{'index, follow, max-image-preview:large, max-snippet:-1' if d.get('kind') != 'legal' else 'index, follow'}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en-in" href="{url}">
<link rel="alternate" hreflang="x-default" href="{url}">
<meta name="geo.region" content="IN-KA">
<meta name="geo.placename" content="Bengaluru">
<meta property="og:type" content="website">
<meta property="og:site_name" content="By2Pixels">
<meta property="og:locale" content="en_IN">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{ds}">
<meta property="og:image" content="{U}assets/img/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@by2pixels">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{ds}">
<meta name="twitter:image" content="{U}assets/img/share.jpg">
<meta name="theme-color" content="#020617">
<meta name="format-detection" content="telephone=no">
<link rel="icon" href="assets/img/favicon-32.png" sizes="32x32">
<link rel="icon" href="assets/img/favicon-48.png" sizes="48x48">
<link rel="icon" href="assets/img/favicon-192.png" sizes="192x192">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-X7RWEV2Y71"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-X7RWEV2Y71');</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@500;700&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css?v=20261230b">
<script type="application/ld+json">{ld}</script>
</head>
<body class="inner">
<a class="skip" href="#main">Skip to content</a>
{{{{part:header}}}}
'''

def subnav(items):
    return '<nav class="subnav" aria-label="Sections"><ul>' + ''.join(f'<li><a href="#{i}">{E(n)}</a></li>' for i, n in items) + '</ul></nav>'

def hero(slug, d, crumbs, family, cards, pill):
    bc = ' <span aria-hidden="true">/</span> '.join((f'<a href="{h}">{E(n)}</a>' if h != slug + '.html' else f'<span aria-current="page">{E(n)}</span>') for n, h in crumbs)
    o = OLD.get(slug, {})
    tag = d.get('tag') or o.get('h1', '')
    body = o.get('sub', '')
    return f'''<section class="hero hero--page" id="top">
  <div class="wrap">
    <div>
      <nav class="crumbs mono" aria-label="Breadcrumb" data-r>{bc}</nav>
      <span class="pill" data-r>{E(pill)} <span class="dot"></span></span>
      <h1 class="page-h1" data-r style="--d:.08s"><span>{E(d['h1'][0])}</span> <span class="g">{E(d['h1'][1])}</span></h1>
      <p class="sub" data-r style="--d:.16s">{E(tag)}</p>
      {f'<p class="body" data-r style="--d:.22s">{E(body)}</p>' if body else ''}
      {price_note(slug)}
      <div class="cta" data-r style="--d:.3s">
        <a class="btn btn--glow" href="#contact">Get a free consultation {{{{i:arrow-right}}}}</a>
        <a class="link" href="https://wa.me/919731356699" target="_blank" rel="noopener">WhatsApp us {{{{i:arrow-right}}}}</a>
      </div>
      {TRUST}
    </div>
    {visual(slug, family, cards)}
  </div>
</section>'''

def sec_head(pill, h2, lead='', center=False, caps=False):
    return (f'<div class="head{" head--c" if center else ""}"><span class="pill" data-r>{E(pill)} <span class="dot"></span></span>'
            f'<h2 class="h2{" h2--caps" if caps else ""}" data-r style="--d:.08s">{h2}</h2>' + (f'<p class="lead" data-r style="--d:.16s">{E(lead)}</p>' if lead else '') + '</div>')

def accent(h2):
    # colour the second half of a heading green, split at the first full stop or comma, else the last two words
    h2 = E(h2)
    m = re.match(r'(.+?[.,])\s+(.+)$', h2)
    if m: return f'{m.group(1)} <span class="g">{m.group(2)}</span>'
    w = h2.split()
    return ' '.join(w[:-2]) + f' <span class="g">{" ".join(w[-2:])}</span>' if len(w) > 3 else h2

def cards_grid(cards, cols=3):
    used = set(); o = ''
    for t, p in cards:
        o += f'<article class="pcard" data-r><div class="pcard__t"><span class="ibox">{{{{i:{pick_icon(t + " " + p, used)}}}}}</span><h3>{E(t)}</h3></div><p>{E(p)}</p></article>'
    return f'<div class="cards3 cards3--{cols}" data-stagger>{o}</div>'

def steps(st):
    o = ''.join(f'<div class="step" data-r><div class="step__c">{{{{i:{ic}}}}}<em>{i+1:02d}</em></div><h3>{E(a)}</h3><p>{E(b)}</p></div>'
                for i, ((a, b), ic) in enumerate(zip(st, ['search', 'compass', 'pen-line', 'rocket', 'chart-column', 'refresh-cw', 'check-check'])))
    return f'<div class="steps" style="--n:{len(st)}" data-stagger><div class="steps__line" aria-hidden="true"><i></i></div>{o}</div>'

SLUG_ICON = {'custom-web-development': 'code', 'ecommerce-website-development': 'shopping-cart', 'landing-page-design': 'mouse-pointer-click', 'ux-ui-design': 'palette',
  'web-mobile-app-development': 'smartphone', 'website-hosting-maintenance': 'server', 'seo-services': 'search', 'google-meta-ads': 'target', 'social-media-marketing': 'share-2',
  'linkedin-b2b-marketing': 'handshake', 'email-crm-marketing': 'mail', 'analytics-reporting': 'chart-column', 'creator-celebrity-sourcing': 'star', 'influencer-campaign-management': 'users',
  'ugc-video-production': 'clapperboard', 'talent-ambassador-programs': 'heart-handshake', 'influencer-contracts-negotiation': 'file-text', 'influencer-performance-tracking': 'trending-up',
  'ai-chatbots-voice-bots': 'bot', 'whatsapp-automation': 'message-circle', 'instagram-automation': 'heart', 'lead-qualification': 'filter', 'automated-booking-systems': 'calendar-check',
  'appointment-reminders': 'bell', 'review-generation': 'star', 'aeo-geo-services': 'sparkles', 'local-seo-google-business-profile': 'map-pin',
  'ai-voice-agents': 'headphones', 'crm-development': 'database', 'reels-video-production': 'clapperboard', 'shopify-store-development': 'store', 'ai-ad-creatives': 'wand-sparkles'}
def svc_cards(slugs):
    o = ''
    used = set()
    for s in slugs:
        d = OLD.get(s, {}); p = d.get('sub') or P[s]['desc']
        ic = HUB_ICON.get(s) or SLUG_ICON.get(s) or pick_icon(name_of(s) + ' ' + p, used)
        o += (f'<a class="svc" href="{s}.html" data-r><span class="corner">{{{{i:arrow-up}}}}</span><div class="svc__h"><span class="logo-tile">{{{{i:{ic}}}}}</span>'
              f'<div><h3>{E(name_of(s))}</h3><span class="mono">{E(P[s]["kw"])}</span></div></div><p>{E(p)}</p></a>')
    return f'<div class="svc2" data-stagger>{o}</div>'

def chips(items):
    return '<ul class="chips" data-stagger>' + ''.join(f'<li data-r>{E(x)}</li>' for x in items) + '</ul>'

def faq_block(faqs, title='Questions, <span class="g">answered.</span>'):
    return f'''<section class="sec light" id="faq">
  <div class="wrap faq">
    <div class="head"><span class="pill" data-r>FAQ <span class="dot"></span></span><h2 class="h2" data-r style="--d:.08s">{title}</h2>
      <p class="lead" data-r style="--d:.16s">Anything else? Call or WhatsApp us on +91 97313 56699.</p></div>
    <div data-r style="--d:.1s">{qa_html(faqs)}</div>
  </div>
</section>'''

def tail(service=None):
    c = PARTS['contact']
    if service:
        c = c.replace(f'<option>{service}</option>', f'<option selected>{service}</option>')
    return c + '\n' + '{{part:final}}\n</main>\n{{part:floats}}\n<script src="assets/js/main.js?v=20261207" defer></script>\n</body>\n</html>\n'

def service_schema(slug, d, family):
    return {'@type': 'Service', '@id': U + slug + '.html#service', 'name': d.get('name') or name_of(slug), 'serviceType': d['kw'], 'description': d['desc'],
            'url': U + slug + '.html', 'provider': {'@id': U + '#business'}, 'areaServed': [{'@type': 'City', 'name': 'Bengaluru'}, {'@type': 'Country', 'name': 'India'}, {'@type': 'Country', 'name': 'United Kingdom'}, {'@type': 'Country', 'name': 'United States'}, {'@type': 'Country', 'name': 'Australia'}],
            **({'isRelatedTo': {'@id': U + family + '.html#service'}} if family and family != slug else {}),
            **({'offers': price_offer(PAGE_PRICE[slug])} if PRICE_OF.get(PAGE_PRICE.get(slug), (0, 0))[1] else {})}

# starting prices set by the owner (Dec 18 2026); shown as 'starting from', final price comes in a written quote
PRICES = [  # key, name, INR, per, link, one-line description
  ('website', 'Website development', 9999, '', 'website-development', 'Business websites that are mobile-first, fast and ready for Google, built to bring enquiries.'),
  ('seo', 'SEO', 6999, 'month', 'seo-services', 'Technical fixes, on-page SEO, local SEO and Google Business Profile work, every month.'),
  ('aeo', 'AEO & GEO (AI search)', 6999, 'month', 'aeo-geo-services', 'Get your business named in ChatGPT, Gemini, Perplexity and Google AI answers.'),
  ('ai', 'AI automation', 7999, '', 'ai-automation', 'WhatsApp, Instagram and website bots that reply, qualify leads and book appointments.'),
  ('app', 'Mobile app development', 19999, '', 'web-mobile-app-development', 'Mobile and web apps, from a first version to dashboards and integrations.'),
  ('crm', 'CRM development', 9999, '', 'crm-development', 'A CRM set up around your sales process: every lead in one place, with follow-ups and reports.'),
  ('voice', 'AI voice agents', 0, '', 'ai-voice-agents', 'AI calling agents that answer calls, call back enquiries and book appointments. Priced per project.'),
  ('ecom', 'E-commerce website', 0, '', 'ecommerce-website-development', 'Online stores with payments, product filters and fast mobile checkout. Priced per project.'),
  ('shopify', 'Shopify store', 0, '', 'shopify-store-development', 'Shopify stores with Indian payments, COD, shipping and the apps you need. Priced per project.'),
  ('reels', 'Reels & video production', 0, '', 'reels-video-production', 'Reels, shorts and video ads planned, shot and edited for you. Priced per project or per month.'),
  ('adcreative', 'AI ad creatives', 0, '', 'ai-ad-creatives', 'AI-made ad images, product photos and short video ads, finished by designers. Priced per project or per month.')]  # 0 = contact for price
PRICE_OF = {k: (n, a, per) for k, n, a, per, _, _ in PRICES}
PAGE_PRICE = {'ai-voice-agents': 'voice', 'ecommerce-website-development': 'ecom', 'website-development': 'website', 'custom-web-development': 'website', 'seo-services': 'seo', 'aeo-geo-services': 'aeo', 'local-seo-google-business-profile': 'seo', 'crm-development': 'crm', 'ai-automation': 'ai', 'web-mobile-app-development': 'app', 'shopify-store-development': 'shopify', 'reels-video-production': 'reels', 'ai-ad-creatives': 'adcreative'}
def inr(a): return '₹' + f'{a:,}'
def price_offer(key):
    n, a, per = PRICE_OF[key]
    spec = {'@type': 'UnitPriceSpecification' if per else 'PriceSpecification', 'minPrice': a, 'priceCurrency': 'INR', 'valueAddedTaxIncluded': False, **({'unitText': 'per month', 'unitCode': 'MON'} if per else {})}
    return {'@type': 'Offer', 'name': n + ' (starting price)', 'url': U + 'pricing', 'priceCurrency': 'INR', 'price': a, 'priceSpecification': spec, 'seller': {'@id': U + '#business'}}
def price_note(slug):
    key = PAGE_PRICE.get(slug)
    if not key: return ''
    n, a, per = PRICE_OF[key]
    if not a:
        return '<p class="price-note" data-r style="--d:.26s">Pricing: <b>contact us for a quote</b> <a href="#contact">Get a price</a></p>'
    extra = ' · AEO &amp; GEO from <b>' + inr(PRICE_OF['aeo'][1]) + '</b>/month' if slug == 'seo-services' else ''
    return f'<p class="price-note" data-r style="--d:.26s">Starting from <b>{inr(a)}</b>{"/" + per if per else ""}{extra} + taxes <a href="pricing.html">See all prices</a></p>'

BUSINESS = {'@type': ['ProfessionalService', 'LocalBusiness'], '@id': U + '#business', 'name': 'By2Pixels', 'url': U, 'telephone': '+91-9731356699', 'email': 'contact@by2pixels.com', 'image': U + 'assets/img/share.jpg',
  'address': {'@type': 'PostalAddress', 'addressLocality': 'Bengaluru', 'addressRegion': 'Karnataka', 'addressCountry': 'IN'}}

# links between service pages in different hubs (the related cards only cover the page's own hub)
ALSO = {
  'google-meta-ads': [('landing-page-design', 'landing page design for ads'), ('analytics-reporting', 'conversion tracking and reporting')],
  'seo-services': [('review-generation', 'Google review generation'), ('analytics-reporting', 'marketing analytics and reporting')],
  'local-seo-google-business-profile': [('review-generation', 'automated Google review requests')],
  'social-media-marketing': [('instagram-automation', 'Instagram DM automation')],
  'reels-video-production': [('instagram-automation', 'Instagram comment-to-DM automation')],
  'influencer-campaign-management': [('instagram-automation', 'Instagram DM automation')],
  'ai-ad-creatives': [('landing-page-design', 'landing page design'), ('google-meta-ads', 'Google and Meta ads management')],
  'crm-development': [('linkedin-b2b-marketing', 'LinkedIn marketing for B2B companies')],
  'custom-web-development': [('linkedin-b2b-marketing', 'LinkedIn and B2B marketing'), ('analytics-reporting', 'GA4 and conversion tracking')],
  'ecommerce-website-development': [('analytics-reporting', 'sales tracking and dashboards'), ('review-generation', 'automated review requests')],
  'landing-page-design': [('google-meta-ads', 'Google and Meta ads'), ('linkedin-b2b-marketing', 'LinkedIn ads for B2B')],
  'linkedin-b2b-marketing': [('landing-page-design', 'landing pages for LinkedIn ads'), ('crm-development', 'a custom CRM for your sales team')],
  'analytics-reporting': [('landing-page-design', 'landing page design'), ('crm-development', 'CRM development')],
  'instagram-automation': [('social-media-marketing', 'social media marketing'), ('reels-video-production', 'reels production')],
  'review-generation': [('local-seo-google-business-profile', 'local SEO and Google Business Profile services')],
}
def also(slug):
    ls = [f'<a class="tlink" href="{s}.html">{E(t)}</a>' for s, t in ALSO.get(slug, [])]
    return f'<p class="lead also" data-r>Also works well with {" and ".join(ls)}.</p>' if ls else ''

def build_service(slug):
    d = P[slug]; o = OLD[slug]; family = hub_of(slug)
    secs = [s for s in o['sections'] if s['cls'] != 'stats-band']
    intro = next((s for s in secs if s['cards'] and not s['links']), None)
    proc = next((s for s in secs if s['steps']), None)
    cards = intro['cards'] if intro else []
    crumbs = [('Home', '/'), (HUB_NAMES[family], family + '.html'), (name_of(slug), slug + '.html')]
    url = U + slug + '.html'
    sibs = [s for s in HUBS[family] if s != slug]
    nav = [('overview', 'Overview'), ('process', 'Process')] + ([('fit', 'Is it for you?')] if d.get('more') else []) + [('related', 'Related'), ('faq', 'FAQ'), ('contact', 'Contact')]
    h = head(slug, d, crumbs, [BUSINESS, service_schema(slug, d, family), faq_schema(d['faqs'], url)]) + subnav(nav) + '\n<main id="main">\n'
    h += hero(slug, d, crumbs, family, cards, HUB_NAMES[family])
    h += f'''
<section class="sec dark grid-bg" id="overview">
  <div class="wrap">
    {sec_head(intro['eyebrow'] if intro else name_of(slug), accent(intro['h2']) if intro else E(name_of(slug)), intro['p'] if intro else '')}
    {cards_grid(cards)}
  </div>
</section>'''
    if proc:
        h += f'''
<section class="sec light" id="process">
  <div class="wrap">
    {sec_head('Our process', f'How we deliver <span class="g">{E(name_of(slug))}</span>', center=True)}
    {steps(proc['steps'])}
  </div>
</section>'''
    m = d.get('more')
    if m:
        h += f'''
<section class="sec off" id="fit">
  <div class="wrap">
    {sec_head(m['pill'], accent(m['h2']), m['lead'], center=True)}
    {cards_grid(m['cards'])}
    {f'<p class="lead fit-note" data-r>{E(m["note"])}</p>' if m.get('note') else ''}
  </div>
</section>'''
    h += f'''
<section class="sec dark dark--3" id="related">
  <div class="wrap">
    {sec_head('More ' + HUB_NAMES[family], f'Related <span class="g">{E(HUB_NAMES[family])}</span> services', 'Services that work well alongside ' + name_of(slug) + '.', center=True)}
    {svc_cards(sibs)}
    {also(slug)}
    <p class="more"><a class="link" href="{family}.html">All {E(HUB_NAMES[family])} services {{{{i:arrow-right}}}}</a></p>
  </div>
</section>
{faq_block(d['faqs'])}
''' + tail(SERVICE_OPT[family])
    write(slug, h)

def build_hub(slug):
    d = P[slug]; o = OLD[slug]
    secs = [s for s in o['sections'] if s['cls'] != 'stats-band']
    intro = secs[0]; proc = next((s for s in secs if s['steps']), None)
    crumbs = [('Home', '/'), (HUB_NAMES[slug], slug + '.html')]
    url = U + slug + '.html'
    nav = [('services', 'Services'), ('fit', 'Who it is for'), ('process', 'Process')] + ([('work', 'Work')] if slug != 'ai-automation' else []) + [('faq', 'FAQ'), ('contact', 'Contact')]
    offers = {'@type': 'OfferCatalog', 'name': HUB_NAMES[slug], 'itemListElement': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': name_of(s), 'url': U + s + '.html'}} for s in HUBS[slug]]}
    sch = service_schema(slug, d, None); sch['hasOfferCatalog'] = offers
    h = head(slug, d, crumbs, [BUSINESS, sch, faq_schema(d['faqs'], url)]) + subnav(nav) + '\n<main id="main">\n'
    h += hero(slug, d, crumbs, slug, intro['cards'], 'Services')
    h += f'''
<section class="sec dark dark--3" id="services">
  <div class="wrap">
    {sec_head(HUB_NAMES[slug] + ' services', accent(intro['h2']), intro['p'], center=True)}
    {svc_cards(HUBS[slug])}
  </div>
</section>'''
    # who it is for
    fit = {
      'website-development': ('Who it is for', 'Websites for <span class="g">every kind of business</span>', 'Local businesses, growing brands and B2B firms that want a website to bring in enquiries.',
                              ['Clinics & healthcare', 'Real estate', 'Retail & e-commerce', 'Fitness studios', 'Education', 'Construction & B2B', 'Restaurants & cafes', 'Professional services']),
      'digital-marketing': ('Industries', 'Marketing for <span class="g">your industry</span>', 'Sectors where we know how customers search, compare and decide.',
                            ['Real estate', 'Healthcare', 'Travel & hospitality', 'B2B & SaaS', 'Food & D2C', 'EdTech', 'E-commerce', 'Retail']),
      'influencer-marketing': ('Creator niches', 'Creators across <span class="g">every category</span>', 'From nano creators with loyal communities to celebrity partnerships.',
                               ['Fashion', 'Tech', 'Fitness', 'Beauty', 'Lifestyle', 'Food', 'Travel', 'Gaming', 'Finance', 'Parenting', 'Home & decor', 'B2B / SaaS']),
      'ai-automation': ('Built for', 'Businesses that answer <span class="g">the same questions all day</span>', 'If your team repeats the same answers every day, automation gives those hours back.',
                        ['Clinics & salons', 'Real estate', 'Restaurants & QSR', 'Fitness studios', 'Coaching & EdTech', 'Home services', 'Automobile dealerships', 'Healthcare', 'E-commerce']),
    }[slug]
    tiers = next((s for s in secs if s['cards'] and s is not intro), None)
    h += f'''
<section class="sec light" id="fit">
  <div class="wrap">
    {sec_head(fit[0], fit[1], fit[2], center=True)}
    {chips(fit[3])}
    {('<div class="tiers">' + cards_grid(tiers['cards'], 4) + '</div>') if tiers else ''}
  </div>
</section>'''
    if proc:
        h += f'''
<section class="sec off" id="process">
  <div class="wrap">
    {sec_head('Our process', E(proc['h2']), center=True)}
    {steps(proc['steps'][:5])}
  </div>
</section>'''
    work = {'website-development': ['the-tribe-website', 'taneira-ecommerce', 'relgrow-lead-generation', 'mb-quantity-surveying-digital-marketing'],
            'digital-marketing': ['relgrow-lead-generation', 'mb-quantity-surveying-digital-marketing'],
            'influencer-marketing': ['sri-sai-gold-palace-influencer-marketing', 'detailing-daddy-influencer-marketing']}.get(slug)
    if work:
        h += f'''
<section class="sec light" id="work">
  <div class="wrap">
    {sec_head('Proof of work', f'Recent <span class="g">{E(HUB_NAMES[slug])}</span> work', center=True, caps=False)}
    <div class="work" data-stagger>{''.join(workcard(w) for w in work)}</div>
  </div>
</section>'''
    h += faq_block(d['faqs']) + tail(SERVICE_OPT[slug])
    write(slug, h)

def build_company(slug):
    d = P[slug]; o = OLD[slug]
    crumbs = [('Home', '/'), (d['name'], slug + '.html')]
    url = U + slug + '.html'
    h = head(slug, d, crumbs, [BUSINESS, faq_schema(d['faqs'], url)])
    numbers = '''<section class="sec dark dark--2" id="numbers"><div class="wrap">''' + sec_head('By2Pixels in numbers', 'Our work <span class="aq">in numbers</span>', 'Counts from our own client list.', center=True, caps=True) + '''
    <div class="nums" data-stagger>
      <div class="num" data-r><b>2025</b><p>founded in Bengaluru</p></div>
      <div class="num" data-r><b data-count="50" data-suffix="+">50+</b><p>brands served across real estate, healthcare, retail, fitness and education</p></div>
      <div class="num" data-r><b data-count="4">4</b><p>core services under one roof</p></div>
      <div class="num" data-r><b data-count="4">4</b><p>countries with live clients: India, UK, USA and Australia</p></div>
    </div></div></section>'''
    if slug == 'about-us':
        s = o['sections']
        h += subnav([('story', 'Our story'), ('what', 'What we do'), ('values', 'How we work'), ('numbers', 'Numbers'), ('faq', 'FAQ'), ('contact', 'Contact')]) + '\n<main id="main">\n'
        h += hero(slug, d, crumbs, None, [], 'About us')
        h += f'''
<section class="sec light" id="story">
  <div class="wrap story">
    {sec_head(s[0]['eyebrow'], accent(s[0]['h2']))}
    <div class="story__txt" data-r><p>{E(s[0]['p'])}</p><p>{E(s[2]['p'])}</p></div>
  </div>
</section>
<section class="sec dark dark--3" id="what">
  <div class="wrap">
    {sec_head('What we do', 'Four services. <span class="g">One team.</span>', 'Websites, marketing, influencers and AI automation, planned together so they work together.', center=True)}
    {svc_cards(list(HUBS))}
  </div>
</section>
<section class="sec dark grid-bg" id="values">
  <div class="wrap">
    {sec_head(s[3]['eyebrow'], accent(s[3]['h2']), s[3]['p'])}
    {cards_grid(s[3]['cards'])}
  </div>
</section>
{numbers}
<section class="sec light mission"><div class="wrap"><div class="head head--c"><span class="pill" data-r>Our mission <span class="dot"></span></span>
  <p class="mission__q" data-r style="--d:.08s">Help businesses use technology to attract more customers, save time and <span class="g">grow without making it complicated.</span></p></div></div></section>
'''
    else:
        s = o['sections']
        h += subnav([('reasons', 'Six reasons'), ('numbers', 'Numbers'), ('process', 'Process'), ('faq', 'FAQ'), ('contact', 'Contact')]) + '\n<main id="main">\n'
        h += hero(slug, d, crumbs, None, [], 'Why By2Pixels')
        h += f'''
<section class="sec dark grid-bg" id="reasons">
  <div class="wrap">
    {sec_head('Our difference', 'Six reasons brands <span class="g">choose By2Pixels.</span>', s[0]['p'])}
    {cards_grid(s[0]['cards'])}
  </div>
</section>
{numbers}
<section class="sec light" id="process">
  <div class="wrap">
    {sec_head('How we work', 'How we <span class="g">work with you</span>', center=True)}
    {steps([('Discovery', 'A free call and an audit of your website, ads, socials and how enquiries reach you.'), ('Strategy', 'A clear plan: which channels, what budget and what result to expect each month.'), ('Build & launch', 'We design, build and launch the site, campaigns, creators and bots.'), ('Grow & report', 'We optimise every week and report in plain language every month.')])}
  </div>
</section>
'''
    h += faq_block(d['faqs']) + tail()
    write(slug, h)

def build_pricing():
    slug = 'pricing'; d = P[slug]
    crumbs = [('Home', '/'), ('Pricing', slug + '.html')]
    url = U + slug + '.html'
    answer = ('At By2Pixels in Bengaluru, a business website starts from ' + inr(9999) + ', SEO from ' + inr(6999) + ' per month, AEO and GEO (AI search optimisation) from ' + inr(6999) +
              ' per month, AI automation from ' + inr(7999) + ', a mobile app from ' + inr(19999) + ' and a CRM from ' + inr(9999) + ', all plus taxes. E-commerce websites, Shopify stores, AI voice agents, reels and video production and AI ad creatives are priced per project. You get a written quote after a free call.')
    catalog = {'@type': 'OfferCatalog', '@id': url + '#prices', 'name': 'By2Pixels starting prices', 'itemListElement': [price_offer(k) for k, n, a, *_ in PRICES if a]}
    h = head(slug, d, crumbs, [BUSINESS, catalog, faq_schema(d['faqs'], url)]) + subnav([('offer', 'New Year offer'), ('prices', 'Prices'), ('factors', 'What changes the price'), ('faq', 'FAQ'), ('contact', 'Contact')]) + '\n<main id="main">\n'
    h += hero(slug, d, crumbs, None, [], 'Pricing')
    cards = ''.join(f'''<article class="pcard price" data-r><h3>{E(n)}</h3><p class="price__a">{f'<span>Starting from</span> <b>{inr(a)}</b>' + (f'<em>/{per}</em>' if per else '') + '<em>+ taxes</em>' if a else '<b class="price__ask">Contact for price</b>'}</p><p>{E(t)}</p>{f'<a class="link" href="{l}.html">About this service {{{{i:arrow-right}}}}</a>' if l else ''}</article>''' for k, n, a, per, l, t in PRICES)
    h += f'''
<section class="sec light" id="offer">
  <div class="wrap">
    {sec_head('New Year offer', 'A business website for <span class="g">₹7,999</span>', 'Our starter website package is ₹2,000 off for the New Year, until 15 January 2027. Same package, same quality, delivered in two weeks.', center=True)}
    <div class="offer" data-r>
      <div class="offer__card"><span class="pill">New Year offer <span class="dot"></span></span>
        <p class="offer__price"><s>₹9,999</s>₹7,999</p><p>plus taxes (GST) · offer ends 15 January 2027</p>
        <ul><li>8 to 10 pages, designed for mobile first</li><li>1 year of hosting included</li><li>Basic SEO setup, so Google can find and read every page</li><li>Live within 2 weeks of getting your content</li></ul>
        <div class="offer__cta"><a class="btn" href="https://wa.me/919731356699?text=Hi%20By2Pixels%2C%20I%20want%20the%20New%20Year%20website%20offer%20at%20%E2%82%B97%2C999." target="_blank" rel="noopener">Claim on WhatsApp {{{{i:arrow-right}}}}</a><a class="btn btn--ghost" href="#contact">Send an enquiry</a></div></div>
      <div class="offer__x"><h3>Not included in this package</h3><p>So your quote has no surprises, these are priced separately if you need them:</p>
        <ul><li>Domain name (or use the one you already have)</li><li>Payment gateway or online store</li><li>Google Analytics and conversion tracking setup</li><li>Full on-page SEO and monthly SEO</li><li>AI chatbot or WhatsApp automation</li><li>Custom dashboards or members areas</li></ul>
        <p>Need any of these? Ask on the free call and we put them in one written quote.</p></div>
    </div>
  </div>
</section>
<section class="sec dark grid-bg" id="prices">
  <div class="wrap">
    {sec_head('Starting prices', 'What it <span class="g">costs</span>', answer)}
    <div class="cards3 cards3--3 prices" data-stagger>{cards}</div>
    <p class="lead fit-note" data-r>Prices are in Indian rupees and are starting prices plus taxes (GST). Your written quote shows the final price and the taxes before work starts.</p>
  </div>
</section>
<section class="sec light" id="factors">
  <div class="wrap">
    {sec_head('Your quote', 'What changes <span class="g">the price</span>', 'Every quote starts from the prices above and depends on a few things.', center=True)}
    {cards_grid([('Pages and features', 'How many pages, and extras such as booking, payments, an online store or a members area.'),
                 ('Integrations', 'Connections to WhatsApp, your CRM, calendar, payment gateway or other tools you already use.'),
                 ('Content', 'Whether you supply the text, photos and videos, or we write and produce them.'),
                 ('Competition', 'For SEO, AEO and GEO: how competitive your searches are and how much content is needed.'),
                 ('Channels and flows', 'For automation: how many channels (WhatsApp, Instagram, website, phone) and conversation flows.'),
                 ('Users and data', 'For apps and CRM: the number of user types, users and the data you need to move in.')])}
  </div>
</section>
{faq_block(d['faqs'])}
''' + tail()
    write(slug, h)

def build_legal(slug):
    d = P[slug]; crumbs = [('Home', '/'), (d['name'], slug + '.html')]
    raw = open(root/'_src/content/legal'/f'{slug}.html').read()
    m = re.search(r'<section class="section-tight">(.*?)</section>', raw, re.S)
    body = m.group(1)
    body = re.sub(r'<svg.*?</svg>', '', body, flags=re.S)
    body = re.sub(r'\s(class|style)="[^"]*"', '', body)
    body = re.sub(r'<div[^>]*>|</div>', '', body)
    body = re.sub(r'<(/?)h3', r'<\1h2', body).replace(' — ', ': ')
    body = body.replace('href="index.html"', 'href="/"').replace('Our team replies within one business day.', '').replace(' Pvt. Ltd.', '')
    h = head(slug, d, crumbs, []) + '\n<main id="main">\n'
    h += f'''<section class="hero hero--legal" id="top"><div class="wrap"><div>
  <nav class="crumbs mono" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">/</span> <span aria-current="page">{E(d['name'])}</span></nav>
  <h1 class="page-h1"><span>{E(d['h1'][0])}</span> <span class="g">{E(d['h1'][1])}</span></h1></div></div></section>
<section class="sec light legal"><div class="wrap"><article class="prose">{body}</article></div></section>
''' + '{{part:final}}\n</main>\n{{part:floats}}\n<script src="assets/js/main.js?v=20261207" defer></script>\n</body>\n</html>\n'
    write(slug, h)

def write(slug, h):
    out = clean_urls(expand(h))
    if 'id="contact"' not in out: out = out.replace('href="#contact"', 'href="/#contact"')
    assert '{{' not in out, (slug, re.findall(r'\{\{[^}]*\}\}', out)[:5])
    (root/f'{slug}.html').write_text(out)

def clean_urls(out):
    # the host (Cloudflare Workers static assets) serves /page and redirects /page.html, so link and declare the final URL
    out = re.sub(r'href="([a-z0-9-]+)\.html(#[^"]*)?"', lambda m: f'href="/{m.group(1)}{m.group(2) or ""}"', out)
    out = re.sub(r'(https://www\.by2pixels\.com/[a-z0-9-]+)\.html', r'\1', out)
    return out

TRUST = '<p class="trustline" data-r style="--d:.36s"><span class="trustline__n"><b>50+</b> brands</span><span class="trustline__n"><b>4</b> countries</span><span class="trustline__c mono">Relgrow · Taneira · Clove Dental · The Tribe · MBQS</span></p>'

def build_404():
    d = {'title': 'Page not found | By2Pixels', 'desc': 'This page has moved or no longer exists. Find website, marketing, influencer and AI automation services from By2Pixels, Bengaluru.', 'kind': 'legal', 'h1': ['Page not', 'found']}
    h = head('404', d, [('Home', '/')], []).replace('content="index, follow"', 'content="noindex"')
    h = re.sub(r'<link rel="(canonical|alternate)"[^>]*>\n', '', h)
    h += f"""\n<main id="main">\n<section class="hero hero--legal" id="top"><div class="wrap"><div>
  <span class="pill">Error 404 <span class="dot"></span></span>
  <h1 class="page-h1"><span>{d['h1'][0]}</span> <span class="g">{d['h1'][1]}</span></h1>
  <p class="sub">The page you opened has moved or no longer exists. These are the most visited pages:</p></div></div></section>
<section class="sec dark dark--3"><div class="wrap"><div class="head head--c"><h2 class="h2">Our <span class="g">services</span></h2></div>{svc_cards(list(HUBS))}<p class="more"><a class="btn" href="/">Back to the home page {{{{i:arrow-right}}}}</a></p></div></section>
""" + '{{part:final}}\n</main>\n{{part:floats}}\n<script src="/assets/js/main.js?v=20261207" defer></script>\n</body>\n</html>\n'
    # the 404 is served at any depth, so its own links must start at the root
    out = clean_urls(expand(h))
    out = re.sub(r'(src|href|srcset)="assets/', r'\1="/assets/', out)
    assert '{{' not in out
    (root/'404.html').write_text(out)

def sitemap():
    today = datetime.date.today().isoformat()
    urls = [('', '1.0')] + [(h, '0.9') for h in HUBS] + [(s, '0.8') for subs in HUBS.values() for s in subs] + [('pricing', '0.8'), ('about-us', '0.6'), ('why-choose-us', '0.6'), ('privacy-policy', '0.2'), ('terms', '0.2')]
    x = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{U}{u}</loc><lastmod>{today}</lastmod><priority>{p}</priority></url>\n' for u, p in urls) + '</urlset>\n'
    (root/'sitemap.xml').write_text(x)

def llms_txt():
    # plain-text summary for AI assistants (llmstxt.org); facts only, generated from the same data as the pages
    L = ['# By2Pixels', '',
         '> By2Pixels is a digital agency in Bengaluru, India, offering website development, digital marketing, influencer marketing and AI automation (WhatsApp, Instagram and website chatbots). It works with 50+ clients across India, the UK, the USA and Australia.', '',
         '- Based in: Bengaluru (Bangalore), Karnataka, India',
         '- Founded: 2025 by Dharshan R (Managing Director)',
         '- Phone and WhatsApp: +91 97313 56699',
         '- Email: contact@by2pixels.com',
         '- Instagram: https://www.instagram.com/by2pixels/',
         '- Facebook: https://www.facebook.com/profile.php?id=61598045633045',
         '- LinkedIn: https://www.linkedin.com/company/by2pixels/',
         '- X: https://x.com/by2pixels',
         '- Clutch: https://clutch.co/profile/by2pixels',
         '- GoodFirms: https://www.goodfirms.co/company/by2pixels',
         '- Clients include Relgrow, MBQS (UK), Sri Sai Gold Palace, Samson Solar Energy, Detailing Daddy, Clove Dental, Taneira, The Tribe, IAS BABA and MAAC.', '']
    for h, subs in HUBS.items():
        L += [f'## {HUB_NAMES[h]}', '', f'- [{HUB_NAMES[h]}]({U}{h}): {P[h]["desc"]}']
        L += [f'- [{name_of(s)}]({U}{s}): {P[s]["desc"]}' for s in subs]
        L.append('')
    L += ['## Starting prices (INR, plus taxes)', ''] + [(f'- {n}: from {inr(a)}' + (f' per {per}' if per else '') + ' plus taxes') if a else f'- {n}: priced per project (contact for price)' for k, n, a, per, l, t in PRICES] + [f'- Full list and FAQs: {U}pricing', '']
    L += ['## Company', '', f'- [Home]({U}): services overview, work, process and FAQs',
          f'- [About By2Pixels]({U}about-us): {P["about-us"]["desc"]}',
          f'- [Why choose By2Pixels]({U}why-choose-us): {P["why-choose-us"]["desc"]}', '',
          '## Optional', '', f'- [Privacy policy]({U}privacy-policy)', f'- [Terms]({U}terms)', '']
    (root/'llms.txt').write_text('\n'.join(L))

# pages merged or renamed on Dec 19 2026: old address -> the page that now covers it
MERGED = {'creator-celebrity-sourcing': 'influencer-marketing', 'talent-ambassador-programs': 'influencer-marketing', 'influencer-contracts-negotiation': 'influencer-marketing',
          'influencer-performance-tracking': 'influencer-marketing', 'lead-qualification': 'whatsapp-automation', 'ugc-video-production': 'reels-video-production'}
def redirects():
    # permanent 301s from the old .html addresses to the clean URLs (the host's own .html handling only sends a temporary 307)
    pages = list(HUBS) + [s for subs in HUBS.values() for s in subs] + ['pricing', 'about-us', 'why-choose-us', 'privacy-policy', 'terms']
    merged = ''.join(f'/{o} /{n} 301\n/{o}.html /{n} 301\n' for o, n in MERGED.items())
    (root/'_redirects').write_text('/index.html / 301\n' + merged + ''.join(f'/{p}.html /{p} 301\n' for p in pages))
    for o in MERGED:  # the old built files must go, or the host would keep serving them
        (root/f'{o}.html').unlink(missing_ok=True)

def check_csp():
    # _headers only lets known inline scripts run. If one is edited, its new hash must go into script-src or Analytics stops.
    import base64, hashlib, re
    allowed = (root/'_headers').read_text()
    for page in root.glob('*.html'):
        for attrs, body in re.findall(r'<script([^>]*)>(.*?)</script>', page.read_text(), re.S):
            if 'src=' in attrs or 'ld+json' in attrs: continue
            digest = 'sha256-' + base64.b64encode(hashlib.sha256(body.encode()).digest()).decode()
            if digest not in allowed: raise SystemExit(f"{page.name}: add '{digest}' to script-src in _headers")

if __name__ == '__main__':
    build_home()
    for h in HUBS: build_hub(h)
    for subs in HUBS.values():
        for s in subs: build_service(s)
    for s in ['about-us', 'why-choose-us']: build_company(s)
    build_pricing()
    for s in ['privacy-policy', 'terms']: build_legal(s)
    build_404()
    sitemap()
    llms_txt()
    redirects()
    check_csp()
    print('built', 1 + len(HUBS) + sum(map(len, HUBS.values())) + 5, 'pages')
