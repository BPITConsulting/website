# bpitconsulting.be

The BP IT Consulting website: a fast, static, bilingual (NL/EN) site hosted on GitHub Pages.

- **No framework, no runtime dependencies.** Plain HTML, CSS and a small JS file.
- **No cookies, no trackers.** The Figtree font is self-hosted. The only third-party request is the cookieless Plausible Analytics script (anonymous visitor statistics, EU-hosted).
- **Light and dark mode**, following the visitor's system setting, with a toggle.
- **Design system:** modelled on the principles of [Astryx](https://astryx.atmeta.com/docs/principles):
  semantic tokens instead of raw values, `light-dark()` colour pairs, a 4px spacing grid,
  concentric radii, short ease-out motion that respects reduced-motion, WCAG AA contrast,
  dense data as rows with dividers (cards only for discrete items).

## Structure

```
assets/css/tokens.css   design tokens (colours, spacing, radius, type, motion)
assets/css/site.css     components & layout, using tokens only
assets/js/site.js       theme toggle, mobile menu, scroll reveal, forms
assets/img              original logo (light + dark-mode variant), photos, client logos
assets/fonts
tools/build.py          ALL page content (Dutch + English) and templates
tools/icons.py          inline SVG icons
tools/page_*.py         monitoring, SCCM, VMware, privacy and blog pages
tools/blog_posts.json   blog posts migrated from the old site
tools/make_cv.py        CV content; renders assets/docs/cv-bert-pinoy.pdf (run by hand)
tools/make_og.py        Renders the social share images (assets/img/og-nl.png, og-en.png and per blog post with "og": true) (run by hand)
tools/check_links.py    Checks internal links in the generated site (also runs in the deploy workflow)
azure/                  contact form backend (Azure Function, see azure/README.md)
index.html, odoo/, …    generated Dutch pages
en/…                    generated English pages
```

## Editing content

All copy lives in `tools/build.py`, written once per language as `t("Nederlands", "English")`.
After editing, regenerate the pages:

```bash
python3 tools/build.py
```

Preview locally:

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000.

### Blog posts

Blog posts live in `tools/blog_posts.json` (newest first) and are rendered by `tools/page_blog.py`. A post can carry a `translations` entry (`{"en": {"title": ..., "body": ...}}`) to be shown in English under /en/, and `"og": true` for its own share image made by `tools/make_og.py`.
Each post has a `slug`, a `category` (`scom-4`, `squaredup-5` or `odoo-6`), its `lang` (`nl` or `en`),
a `title` and an HTML `body`. Images go in `assets/img/blog/<post>/` and are referenced in the body as
`@@IMG:blog/<post>/1.webp:<width>:<height>:<alt text>@@`. Posts keep the URLs of the old Odoo website
(`/blog/<category>/<slug>/`); the canonical URL is the version in the post's own language.

To change the brand colour, edit the `--color-accent*` tokens in `assets/css/tokens.css`.

## Hosting on GitHub Pages

1. Merge this branch into `main`.
2. In the repository: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
3. Every push to `main` runs `.github/workflows/pages.yml`, which rebuilds and deploys the site.
   It is first available at `https://<owner>.github.io/<repo>/`.

### Custom domain (www.bpitconsulting.be)

1. At the DNS provider (GoDaddy):
   - `www`: a `CNAME` record pointing to `bpitconsulting.github.io`
   - apex `bpitconsulting.be`: only the 4 `A` records `185.199.108.153`, `185.199.109.153`,
     `185.199.110.153`, `185.199.111.153` (no GoDaddy forwarding)
   - leave the Microsoft 365 records (MX, autodiscover, SPF/DMARC TXT) alone
2. In **Settings → Pages → Custom domain**, enter `www.bpitconsulting.be` and tick **Enforce HTTPS**
   once the certificate is issued. With deployment through GitHub Actions no `CNAME` file is needed.

## Forms

The contact and 3D-print forms post to an Azure Function that mails the submission from
the shared mailbox `hello@bpitconsulting.be` through Microsoft Graph (see
[`azure/README.md`](azure/README.md)). The endpoint is set in `CONTACT_ENDPOINT` in
`tools/build.py`. While it is empty, or when sending fails, the forms open the visitor's
e-mail app with a pre-filled message instead.
