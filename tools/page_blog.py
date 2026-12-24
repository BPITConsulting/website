"""Blog: index, category and post pages, built from tools/blog_posts.json.

Posts keep the URLs they had on the old Odoo website (/blog/<category>/<slug>/),
so existing links and search results keep working. Each page exists with Dutch
and English site chrome; the canonical URL is the one in the post's own language.
A post with a "translations" entry ({"en": {"title", "body"}}) is shown in that
language on that side of the site, and both URLs are canonical with hreflang.
A post with "og": true has its own share images, assets/img/blog/<slug>/og-<lang>.png
(made by tools/make_og.py).
"""
from __future__ import annotations

import html
import json
import pathlib
import re

from icons import icon

b = None  # set by build.py to the running build module (shared LANG state)

POSTS = json.loads((pathlib.Path(__file__).parent / "blog_posts.json").read_text(encoding="utf-8"))

CATEGORIES = {
    # slug: (name, related page key)
    "scom-4": ("SCOM", "monitoring"),
    "squaredup-5": ("SquaredUp", "monitoring"),
    "odoo-6": ("Odoo", "odoo"),
    "zabbix-7": ("Zabbix", "monitoring"),
    "home-assistant-8": ("Home Assistant", "projects"),
}


def post_key(p: dict) -> str:
    return f"blog:{p['slug']}"


def cat_key(cat: str) -> str:
    return f"blog-cat:{cat}"


def register(pages: dict) -> dict:
    """Add the blog URLs to PAGES and return {key: renderer}."""
    renderers = {"blog": page_index}
    pages["blog"] = ("blog/", "en/blog/")
    for cat in CATEGORIES:
        pages[cat_key(cat)] = (f"blog/{cat}/", f"en/blog/{cat}/")
        renderers[cat_key(cat)] = page_category
    for p in POSTS:
        pages[post_key(p)] = (f"blog/{p['category']}/{p['slug']}/", f"en/blog/{p['category']}/{p['slug']}/")
        renderers[post_key(p)] = page_post
    return renderers


def loc(p: dict) -> dict:
    """The post as shown on the current side of the site: translated when available."""
    tr = p.get("translations", {}).get(b.LANG)
    return p | tr | {"lang": b.LANG} if tr else p


def excerpt(p: dict, n: int = 170) -> str:
    if p.get("summary"):  # optional hand-written summary (cards and meta description)
        return p["summary"]
    text = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<pre>.*?</pre>", " ", p["body"], flags=re.S)))
    text = re.sub(r"https?://\S+", "", text)
    text = re.sub(r"\s+([:,.])", r"\1", re.sub(r"\s+", " ", text)).strip()
    text = re.sub(r"^(Hi( guys)?,?|Hello,?|Hallo,?)\s+", "", text).replace(": .", ".")
    return text if len(text) <= n else text[: text.rfind(" ", 0, n)] + "…"


def render_body(c, p: dict) -> str:
    def img(m: re.Match) -> str:
        path, w, h, alt = m.group(1), m.group(2), m.group(3), m.group(4)
        src = c.asset("img/" + path)
        return (f'<figure class="post-figure"><a href="{src}" data-lightbox>'
                f'<img src="{src}" alt="{alt}" width="{w}" height="{h}" loading="lazy"></a></figure>')
    body = re.sub(r"@@IMG:([^:]+):(\d+):(\d+):(.*?)@@", img, p["body"])
    body = body.replace("​", "")
    # An image inside a paragraph would nest <figure> in <p>: lift it out.
    body = re.sub(r"<p>(\s*<figure.*?</figure>\s*)</p>", r"\1", body, flags=re.S)
    body = re.sub(r"<p>(.*?)(<figure.*?</figure>)(.*?)</p>",
                  lambda m: (f"<p>{m.group(1)}</p>" if m.group(1).strip() else "") + m.group(2)
                  + (f"<p>{m.group(3)}</p>" if m.group(3).strip() else ""), body, flags=re.S)
    return body


MONTHS = {"nl": ["januari", "februari", "maart", "april", "mei", "juni", "juli", "augustus", "september", "oktober", "november", "december"],
          "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]}


def post_date(p: dict) -> str:
    """<time> element for posts with a known publication date (only those with a real one)."""
    if not p.get("date"):
        return ""
    y, m, d = (int(x) for x in p["date"].split("-"))
    label = f"{d} {MONTHS[b.LANG][m - 1]} {y}" if b.LANG == "nl" else f"{d} {MONTHS['en'][m - 1]} {y}"
    return f'<time datetime="{p["date"]}">{label}</time>'


def post_rows(c, posts: list[dict]) -> str:
    t = b.t
    rows = []
    for p in map(loc, posts):
        name = CATEGORIES[p["category"]][0]
        lang_tag = f'<span class="tag" title="{t("Artikel in het Engels", "Article in English")}">EN</span>' \
            if p["lang"] == "en" and b.LANG == "nl" else (
            f'<span class="tag" title="{t("Artikel in het Nederlands", "Article in Dutch")}">NL</span>' if p["lang"] == "nl" and b.LANG == "en" else "")
        rows.append(
            f'<a class="post-row" href="{c.url(post_key(p))}">'
            f'<span class="post-row__meta"><span class="tag">{name}</span>{lang_tag}'
            f'{('<span class="supporting">' + post_date(p) + "</span>") if p.get("date") else ""}</span>'
            f'<span class="post-row__text"><b lang="{p["lang"]}">{html.escape(p["title"])}</b>'
            f'<span lang="{p["lang"]}">{html.escape(excerpt(p))}</span></span>'
            f'<span class="post-row__arrow">{icon("arrow-right")}</span></a>')
    return f'<div class="post-list">{"".join(rows)}</div>'


def cat_filter(c, active: str | None) -> str:
    t = b.t
    items = [(c.url("blog"), t("Alle artikels", "All articles"), active is None)]
    items += [(c.url(cat_key(cat)), name, active == cat) for cat, (name, _) in CATEGORIES.items()]
    links = "".join(
        f'<a class="chip" href="{href}"{" aria-current=\"page\"" if on else ""}>{label}</a>' for href, label, on in items)
    return f'<nav class="cluster" style="--cluster-gap: var(--spacing-2)" aria-label="{t("Categorieën", "Categories")}">{links}</nav>'


def page_index(c) -> str:
    t = b.t
    body = f"""
{b.page_header(c, "Blog", t("Praktische tips uit het veld", "Practical tips from the field"),
               t("Oplossingen en scripts uit echte projecten rond SCOM, SquaredUp en Odoo. De meeste technische artikels zijn in het Engels geschreven.",
                 "Solutions and scripts from real projects around SCOM, SquaredUp and Odoo."))}
<section class="section" style="padding-top: 0">
  <div class="container stack" style="--stack-gap: var(--spacing-8)">
    {cat_filter(c, None)}
    {post_rows(c, POSTS)}
  </div>
</section>
{b.cta_band(c)}"""
    return b.layout(c, t("Blog over SCOM, SquaredUp en Odoo", "Blog about SCOM, SquaredUp and Odoo"),
                    t("Praktische tips, scripts en management packs uit echte projecten: SCOM-monitoring, SquaredUp-dashboards en Odoo. Gratis te gebruiken.",
                      "Practical tips, scripts and management packs from real projects: SCOM monitoring, SquaredUp dashboards and Odoo. Free to use."), body)


def page_category(c) -> str:
    t = b.t
    cat = c.key.split(":", 1)[1]
    name, related = CATEGORIES[cat]
    posts = [p for p in POSTS if p["category"] == cat]
    body = f"""
{b.page_header(c, f'<a href="{c.url("blog")}">Blog</a> · {name}', t(f"Artikels over {name}", f"Articles about {name}"),
               t(f"{len(posts)} artikel" + ("s" if len(posts) != 1 else "") + f" over {name}.", f"{len(posts)} article" + ("s" if len(posts) != 1 else "") + f" about {name}."))}
<section class="section" style="padding-top: 0">
  <div class="container stack" style="--stack-gap: var(--spacing-8)">
    {cat_filter(c, cat)}
    {post_rows(c, posts)}
  </div>
</section>
{b.cta_band(c)}"""
    c.crumbs = [("Blog", c.abs_url("blog", c.lang))]
    c.crumb_name = name
    topics = {"SCOM": t("monitors, management packs en rapporten voor System Center Operations Manager",
                        "monitors, management packs and reports for System Center Operations Manager"),
              "SquaredUp": t("dashboards in SquaredUp, onder meer met updatedata uit SCCM",
                             "dashboards in SquaredUp, including update data from SCCM"),
              "Odoo": t("Odoo, het alles-in-één ERP voor kmo's", "Odoo, the all-in-one ERP for SMEs"),
              "Zabbix": t("monitoring met Zabbix voor Linux-servers, Odoo en webapplicaties",
                          "monitoring with Zabbix for Linux servers, Odoo and web applications"),
              "Home Assistant": t("Home Assistant: energie, zonnepanelen en automatisering thuis",
                                  "Home Assistant: energy, solar panels and home automation")}
    return b.layout(c, t(f"{name}-artikels en tips", f"{name} articles and tips"),
                    t(f"Blogartikels van BP IT Consulting over {topics[name]}. Praktische tips uit echte projecten.",
                      f"Blog articles from BP IT Consulting about {topics[name]}. Practical tips from real projects."), body)


def page_post(c) -> str:
    t = b.t
    orig = next(x for x in POSTS if post_key(x) == c.key)
    p = loc(orig)
    name, related = CATEGORIES[p["category"]]
    c.canonical_lang = None if orig.get("translations") else p["lang"]
    if p.get("og"):
        c.og_image = (f"img/blog/{p['slug']}/og-{p['lang']}.png", p["title"])
    others = [x for x in POSTS if x is not orig and x["category"] in {k for k, v in CATEGORIES.items() if v[1] == related}][:3]
    others = others or [x for x in POSTS if x is not orig][:3]
    aside_link = related
    if p["slug"].startswith("iis-lekken-december"):
        aside_title = t("Patching onder controle?", "Patching under control?")
        aside_text = t("Updates uitrollen met SCCM en zien welke servers al in orde zijn, met dashboards of rapporten.",
                       "Roll out updates with SCCM and see which servers are already done, with dashboards or reports.")
        aside_link = "sccm"
    elif p["category"] == "zabbix-7":
        aside_title = t("Hulp nodig met monitoring?", "Need help with monitoring?")
        aside_text = t("Met SCOM voor Windows, of met Zabbix voor Linux, Odoo en webapplicaties.",
                       "With SCOM for Windows, or with Zabbix for Linux, Odoo and web applications.")
    elif p["category"] == "home-assistant-8":
        aside_title = t("Meer eigen projecten", "More of my own projects")
        aside_text = t("Naast mijn werk voor klanten bouw ik ook eigen projecten.",
                       "Besides my work for clients, I also build projects of my own.")
    elif related == "monitoring":
        aside_title = t("Hulp nodig met SCOM?", "Need help with SCOM?")
        aside_text = t("Van healthcheck tot maatwerk management packs en SquaredUp-dashboards.",
                       "From health checks to custom management packs and SquaredUp dashboards.")
    else:
        aside_title = t("Odoo voor uw bedrijf?", "Odoo for your business?")
        aside_text = t("Een implementatie op maat, met één vast aanspreekpunt.", "A tailored implementation, with one dedicated contact.")
    body = f"""
<article class="section post" style="padding-top: var(--spacing-12)">
  <div class="container post-layout">
    <div class="post-main">
      <p class="breadcrumb"><a href="{c.url('blog')}">Blog</a> / <a href="{c.url(cat_key(p['category']))}">{name}</a></p>
      <h1 lang="{p['lang']}">{html.escape(p['title'])}</h1>
      <p class="post-byline supporting">Bert Pinoy · BP IT Consulting{(' · ' + post_date(p)) if p.get('date') else ''}{(' · ' + t('Artikel in het Engels', 'Article in English')) if p['lang'] == 'en' and b.LANG == 'nl' else ''}</p>
      <div class="prose post-body" lang="{p['lang']}">{render_body(c, p)}</div>
    </div>
    <aside class="post-aside">
      <div class="card">
        <h2 style="font-size: var(--font-size-lg)">{aside_title}</h2>
        <p>{aside_text}</p>
        <a class="btn btn--primary btn--sm" href="{c.url(aside_link)}">{t("Meer info", "Learn more")} {icon('arrow-right', 'arrow')}</a>
      </div>
    </aside>
  </div>
</article>
<section class="section section--muted" aria-labelledby="more-title">
  <div class="container stack" style="--stack-gap: var(--spacing-6)">
    <h2 id="more-title">{t("Meer artikels", "More articles")}</h2>
    {post_rows(c, others)}
    <div><a class="btn btn--secondary" href="{c.url('blog')}">{t("Alle artikels", "All articles")} {icon('arrow-right', 'arrow')}</a></div>
  </div>
</section>"""
    url = c.abs_url(c.key, p["lang"])
    c.og_type = "article"
    c.crumbs = [("Blog", c.abs_url("blog", c.lang)), (name, c.abs_url(cat_key(p["category"]), c.lang))]
    c.ld.append({"@type": "BlogPosting", "@id": f"{url}#post", "headline": p["title"], "description": excerpt(p, 155),
                 "inLanguage": "nl-BE" if p["lang"] == "nl" else "en", "url": url, "mainEntityOfPage": {"@id": f"{url}#webpage"},
                 "image": f"{b.SITE_URL}/assets/img/og-{c.lang}.png", "author": {"@id": b.PERSON_ID},
                 "publisher": {"@id": b.ORG_ID}, "about": name}
                | ({"datePublished": p["date"]} if p.get("date") else {}))
    return b.layout(c, p["title"], excerpt(p, 155), body)


def latest_block(c, category_keys: tuple[str, ...], n: int = 3, extra_class: str = "") -> str:
    """'From the blog' block for other pages."""
    t = b.t
    posts = [p for p in POSTS if p["category"] in category_keys][:n]
    return f"""
<section class="section{(" " + extra_class) if extra_class else ""}" aria-labelledby="blog-title">
  <div class="container stack" style="--stack-gap: var(--spacing-6)">
    <div class="section-head" style="margin-bottom: 0">
      <span class="eyebrow">Blog</span>
      <h2 id="blog-title">{t("Inzichten uit de praktijk", "Insights from the field")}</h2>
    </div>
    {post_rows(c, posts)}
    <div><a class="btn btn--secondary" href="{c.url('blog')}">{t("Alle artikels", "All articles")} {icon('arrow-right', 'arrow')}</a></div>
  </div>
</section>"""
