# By2Pixels website

Static site for [by2pixels.com](https://www.by2pixels.com/), a website, digital marketing, influencer marketing and AI automation agency in Bengaluru. It has 34 pages plus a 404 page: home, 4 service groups, 25 service pages, About, Why choose us, Privacy and Terms.

## Edit and build

The HTML pages are generated. Edit the sources, then rebuild:

```bash
python3 _src/build.py        # needs Python 3 with Pillow (pip install pillow)
```

| What | Where |
|---|---|
| Home page | `index.src.html` |
| Header, contact form, footer, chat + popup | `_src/partials/` |
| Page titles, descriptions, H1s, FAQs (SEO copy) | `_src/content/seo.py` |
| Body copy of the inner pages | `_src/content/old.json` |
| Page templates and generator | `_src/build.py` |
| Styles and scripts | `assets/css/style.css`, `assets/js/main.js` |

## Preview

```bash
python3 _src/serve.py 8766   # http://127.0.0.1:8766 ; serves /seo-services like the live host
```

## Deploy

Hosted as the Cloudflare Worker `by2pixels-website` (static assets). `wrangler.jsonc` holds the config, `.assetsignore` keeps the sources out of the upload, and `_headers` sets security and cache headers.

```bash
npx wrangler deploy
```

Forms post to Formspree. Links use clean URLs (`/seo-services`), and the host redirects old `.html` addresses to them.
