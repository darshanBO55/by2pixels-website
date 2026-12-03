// By2Pixels home page interactions
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* reveal on scroll (stagger children with data-r via --d) */
  const io = new IntersectionObserver((es) => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { threshold: 0.15, rootMargin: '0px 0px -40px 0px' });
  $$('[data-stagger]').forEach(g => $$('[data-r]', g).forEach((el, i) => el.style.setProperty('--d', (i * 0.08) + 's')));
  $$('[data-r], .bar').forEach(el => io.observe(el));

  /* header menu (phone) */
  const hdr = $('.hdr');
  $('.burger').addEventListener('click', () => {
    const open = hdr.classList.toggle('open');
    $('.burger').setAttribute('aria-expanded', open);
  });
  $$('.menu a').forEach(a => a.addEventListener('click', () => { hdr.classList.remove('open'); $('.burger').setAttribute('aria-expanded', false); }));

  /* section menu: shows after the hero, marks the section in view */
  const sub = $('.subnav'), hero = $('.hero'), top = $('.fab--top');
  const links = $$('.subnav a');
  const targets = links.map(a => $(a.getAttribute('href')));
  const onScroll = () => {
    const past = hero ? hero.getBoundingClientRect().bottom < 80 : scrollY > 400;
    sub && sub.classList.toggle('show', past);
    top.classList.toggle('show', scrollY > 900);
    let cur = -1;
    targets.forEach((t, i) => { if (t && t.getBoundingClientRect().top < innerHeight * 0.35) cur = i; });
    links.forEach((a, i) => a.classList.toggle('on', i === cur));
    const curA = links[cur];
    if (curA && sub && sub.classList.contains('show')) {
      const ul = curA.parentElement.parentElement;
      const l = curA.offsetLeft - ul.clientWidth / 2 + curA.clientWidth / 2;
      if (Math.abs(ul.scrollLeft - l) > 40) ul.scrollTo({ left: l, behavior: 'smooth' });
    }
  };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  top.addEventListener('click', () => scrollTo({ top: 0, behavior: reduced ? 'auto' : 'smooth' }));

  /* count up */
  const countIO = new IntersectionObserver((es) => es.forEach(e => {
    if (!e.isIntersecting) return; countIO.unobserve(e.target);
    const el = e.target, end = +el.dataset.count, suf = el.dataset.suffix || '';
    if (reduced) { el.textContent = end + suf; return; }
    const t0 = performance.now(), dur = 1600;
    const step = (t) => { const p = Math.min(1, (t - t0) / dur); el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3))) + suf; if (p < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  }), { threshold: 0.6 });
  $$('[data-count]').forEach(el => countIO.observe(el));

  /* live feed in the problem section */
  const feed = $$('.feed li');
  if (feed.length) { let k = 0; feed[0].classList.add('on'); setInterval(() => { k = (k + 1) % feed.length; if (k === 0) feed.forEach(li => li.classList.remove('on')); feed[k].classList.add('on'); }, 1400); }

  /* card glow follows the pointer */
  $$('.pcard').forEach(c => c.addEventListener('pointermove', (e) => {
    const r = c.getBoundingClientRect(); c.style.setProperty('--mx', (e.clientX - r.left) + 'px'); c.style.setProperty('--my', (e.clientY - r.top) + 'px');
  }));

  /* service tabs */
  const tabs = $$('[role="tab"]');
  const select = (t, focus) => {
    tabs.forEach(x => { const on = x === t; x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1; $('#' + x.getAttribute('aria-controls')).classList.toggle('on', on); });
    if (focus) t.focus();
  };
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => select(t));
    t.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { e.preventDefault(); select(tabs[(i + (e.key === 'ArrowRight' ? 1 : tabs.length - 1)) % tabs.length], true); }
    });
  });

  /* process steps light up in turn while on screen */
  const steps = $$('.step'), line = $('.steps__line');
  let si = 0, timer = null;
  const showStep = (n) => { steps.forEach((s, i) => s.classList.toggle('on', i === n)); line && line.style.setProperty('--p', (n / (steps.length - 1) * 100) + '%'); };
  steps.forEach((s, i) => s.addEventListener('pointerenter', () => { si = i; showStep(i); }));
  if ($('.steps')) {
    new IntersectionObserver((es) => es.forEach(e => {
      clearInterval(timer);
      if (e.isIntersecting && !reduced) timer = setInterval(() => { si = (si + 1) % steps.length; showStep(si); }, 2400);
    }), { threshold: 0.4 }).observe($('.steps'));
    showStep(0);
  }

  /* FAQ */
  $$('.qa button').forEach(b => b.addEventListener('click', () => {
    const qa = b.parentElement, open = !qa.classList.contains('open');
    qa.classList.toggle('open', open); b.setAttribute('aria-expanded', open);
  }));

  /* analytics key events: leads, calls, WhatsApp and email taps (no personal details are sent) */
  const track = (name, params) => { try { window.gtag && gtag('event', name, params || {}); } catch {} };
  document.addEventListener('click', (e) => {
    const a = e.target.closest && e.target.closest('a[href]'); if (!a) return;
    const h = a.getAttribute('href'), where = a.closest('header') ? 'header' : a.closest('footer') ? 'footer' : a.closest('#contact') ? 'contact' : a.closest('.bot') ? 'chatbot' : 'page';
    if (h.startsWith('tel:')) track('click_call', { link_location: where });
    else if (h.includes('wa.me/')) track('click_whatsapp', { link_location: where });
    else if (h.startsWith('mailto:')) track('click_email', { link_location: where });
  });

  /* forms: check on submit, post to Formspree, success only after a real answer */
  const wire = (form, onDone) => form && form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const status = $('.form__status', form);
    let first = null;
    $$('.f', form).forEach(f => {
      const inp = $('input,select,textarea', f); if (!inp || !inp.required) return;
      const v = inp.value.trim();
      const bad = !v || (inp.type === 'email' && !/^\S+@\S+\.\S+$/.test(v)) || (inp.type === 'tel' && v.replace(/\D/g, '').length < 7);
      f.classList.toggle('bad', bad); inp.setAttribute('aria-invalid', bad);
      if (bad && !first) first = inp;
    });
    if (first) { first.focus(); status.className = 'form__status no'; status.textContent = 'Please fix the highlighted fields.'; return; }
    const btn = $('button[type="submit"]', form); btn.disabled = true;
    status.className = 'form__status'; status.textContent = 'Sending…';
    try {
      const res = await fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } });
      if (!res.ok) throw new Error(res.status);
      form.reset(); status.className = 'form__status ok';
      status.textContent = 'Thank you. Your request is in and we will call you back soon.';
      try { sessionStorage.setItem('b2p-lead', '1'); } catch {}
      track('generate_lead', { form_id: form.id || 'form' });
      onDone && onDone();
    } catch {
      status.className = 'form__status no';
      status.textContent = 'That did not send. Please try again, or WhatsApp us on +91 97313 56699.';
    } finally { btn.disabled = false; }
  });
  wire($('#lead-form'));

  /* popup: once per visit, when the visitor has reached the end and scrolls back up */
  const pop = $('#pop');
  if (pop && pop.showModal) {
    const seen = () => { try { return sessionStorage.getItem('b2p-pop') || sessionStorage.getItem('b2p-lead'); } catch { return false; } };
    let reachedEnd = false, maxY = 0, done = false;
    const close = () => pop.close();
    const watch = () => {
      if (done || seen()) return;
      const docH = document.documentElement.scrollHeight;
      if (scrollY + innerHeight >= docH - 160) { reachedEnd = true; maxY = scrollY; }
      if (reachedEnd && maxY - scrollY > 280 && document.querySelector('.bot[hidden]')) {
        done = true;
        try { sessionStorage.setItem('b2p-pop', '1'); } catch {}
        pop.showModal();
      }
    };
    addEventListener('scroll', watch, { passive: true });
    $('.pop__x', pop).addEventListener('click', close);
    $('.pop__no', pop).addEventListener('click', close);
    pop.addEventListener('click', (e) => { if (e.target === pop) close(); });
    wire($('#pop-form'), () => setTimeout(close, 2200));
  }

  /* FAQ assistant */
  const bot = $('#bot'), botBtn = $('.fab--bot');
  if (bot) {
    const log = $('.bot__log', bot), chips = $('.bot__chips', bot);
    const WA = 'https://wa.me/919731356699';
    const wa = (t) => `<a class="act" href="${WA}?text=${encodeURIComponent(t || 'Hi By2Pixels, I have a question.')}" target="_blank" rel="noopener"><img src="assets/icons/whatsapp.svg" alt="">WhatsApp us</a>`;
    const call = '<a class="act" href="#contact" data-close>Request a free call</a>';
    const FAQ = [
      { q: 'What services do you offer?', k: /service|offer|what do you do|provide/i,
        a: 'We do four things under one roof: <b>website development</b>, <b>digital marketing</b> (Google and Meta ads, SEO, social media), <b>influencer marketing</b> and <b>AI automation</b> (WhatsApp and Instagram bots, booking and reminders).<br><a class="act" href="#solutions" data-close>See all services</a>' },
      { q: 'Do you do SEO and Google ads?', k: /seo|rank|google|ads|meta|facebook|marketing|lead/i,
        a: 'Yes. We run <b>SEO</b> for your city and services, <b>Google Search and Maps ads</b> and <b>Meta lead ads</b>, with conversion tracking set up from day one.<br><a class="act" href="../seo-services.html">SEO</a><a class="act" href="../google-meta-ads.html">Google &amp; Meta ads</a>' },
      { q: 'How much does a website cost?', k: /cost|price|pricing|charge|budget|fee|rate|quote|how much|expensive|cheap/i,
        a: 'Every project is priced on its scope, so we do not guess a number here. Book a free call and we will send you a clear quote.<br>' + call + wa('Hi By2Pixels, I would like a quote.') },
      { q: 'Do you work outside Bengaluru?', k: /outside|bengaluru|bangalore|india|\buk\b|country|location|where|office|address/i,
        a: 'Yes. Our office is at Maruthi Complex, BEML Layout 3rd Stage, Rajarajeshwari Nagar, Bengaluru, and we work with clients in 4 countries: India, UK, USA and Australia.' },
      { q: 'Can I hire you for just one service?', k: /one service|just one|only one|single/i,
        a: 'Yes. Many clients start with a website or one ad campaign and add marketing, influencers or automation later.' },
      { q: 'Do you maintain the website after launch?', k: /maint|after launch|hosting|support|update|secur/i,
        a: 'Yes. We offer hosting, security updates and monthly maintenance, so your site stays fast and safe.' },
      { q: 'How does WhatsApp automation work?', k: /whatsapp|bot|automat|instagram|\bdm\b|booking|remind/i,
        a: 'We connect a bot to your WhatsApp Business number. It answers common questions, books appointments, sends reminders and hands over to your team when needed.<br><a class="act" href="../whatsapp-automation.html">WhatsApp automation</a>' },
      { q: 'What happens on the free call?', k: /free call|consult|meeting|audit/i,
        a: 'We look at your business, your website and your current marketing, then tell you what we would fix first. There is no obligation.<br>' + call },
      { q: 'Talk to a person', k: /human|person|someone|talk|contact|phone|number|email|reach|call/i,
        a: 'Of course. Call or WhatsApp <b>+91 97313 56699</b>, or email <b>contact@by2pixels.com</b>.<br>' + wa() + '<a class="act" href="tel:+919731356699">Call now</a>' },
    ];
    const say = (html, who = 'bot') => { const m = document.createElement('div'); m.className = 'bm bm--' + who; m.innerHTML = html; log.appendChild(m); log.scrollTop = log.scrollHeight; return m; };
    const reply = (html) => {
      const t = say('<span class="typing"><i></i><i></i><i></i></span>'); t.style.padding = '0';
      setTimeout(() => { t.style.padding = ''; t.innerHTML = html; log.scrollTop = log.scrollHeight; }, reduced ? 0 : 650);
    };
    const esc = (t) => t.replace(/[<>&"]/g, c => ({ '<': '&lt;', '>': '&gt;', '&': '&amp;', '"': '&quot;' }[c]));
    const ask = (text) => {
      say(esc(text), 'me');
      const hit = FAQ.find(f => f.q === text) || FAQ.find(f => f.k.test(text));
      reply(hit ? hit.a : 'Good question. Someone from our team can answer that properly. Send it to us on WhatsApp and we will reply soon.<br>' + wa('Hi By2Pixels, ' + text));
    };
    FAQ.forEach(f => { const b = document.createElement('button'); b.type = 'button'; b.textContent = f.q; b.addEventListener('click', () => ask(f.q)); chips.appendChild(b); });
    let started = false;
    const open = (on) => {
      bot.hidden = !on; botBtn.setAttribute('aria-expanded', on);
      if (on && !started) { started = true; say('Hi, I am Pixel 👋 I can answer common questions about By2Pixels. Pick one below or type your own.'); }
      if (on) $('#bot-q').focus({ preventScroll: true });
    };
    botBtn.addEventListener('click', () => open(bot.hidden));
    $('.bot__x', bot).addEventListener('click', () => { open(false); botBtn.focus(); });
    bot.addEventListener('keydown', (e) => { if (e.key === 'Escape') { open(false); botBtn.focus(); } });
    log.addEventListener('click', (e) => { if (e.target.closest('[data-close]')) open(false); });
    $('.bot__in', bot).addEventListener('submit', (e) => { e.preventDefault(); const v = $('#bot-q').value.trim(); if (!v) return; $('#bot-q').value = ''; ask(v); });
  }

})();
