#!/usr/bin/env python3
"""Static site generator for bpitconsulting.be (Python standard library only).

Usage:  python3 tools/build.py
Writes plain HTML pages into the repository root (Dutch) and /en (English),
ready to be served as-is by GitHub Pages. All copy lives in this file: every
string is written once per language with t("Nederlands", "English").
"""
from __future__ import annotations

import datetime as _dt
import functools
import hashlib
import html
import json
import os
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from icons import icon  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE_URL = "https://www.bpitconsulting.be"
# Azure Function that mails the forms (see azure/README.md). Empty: the forms open the visitor's e-mail app.
CONTACT_ENDPOINT = os.environ.get("CONTACT_ENDPOINT", "https://func-bpitconsulting-contact.azurewebsites.net/api/contact")
YEAR = _dt.date.today().year
BASE_PATH = "/" + os.environ.get("BASE_PATH", "").strip("/") + "/" if os.environ.get("BASE_PATH", "").strip("/") else "/"

# Microsoft Bookings ("Bookings with me") pages: visitors pick a free slot in my calendar.
BOOKINGS = {
    "intro": "https://bookings.cloud.microsoft/bookwithme/user/c238cbd854d44210991df1fe0a8ef908@bpitconsulting.be/meetingtype/NBb6yANRoEqvSnGSD3MtsA2?anonymous&ismsaljsauthenabled&ep=mlink",
    "health": "https://bookings.cloud.microsoft/bookwithme/user/c238cbd854d44210991df1fe0a8ef908@bpitconsulting.be/meetingtype/3EdSF09UzE-ws9FKMgOdww2?anonymous&ismsaljsauthenabled&ep=mlink",
}


def book_button(kind: str, label: str, cls: str = "btn--secondary") -> str:
    """Button that opens a Bookings page in a new tab (no embedded third-party content)."""
    return (f'<a class="btn {cls}" href="{e(BOOKINGS[kind])}" target="_blank" rel="noopener">'
            f'{icon("calendar")} {label}</a>')


COMPANY = {
    "name": "BP IT Consulting",
    "email": "hello@bpitconsulting.be",
    "phone": "+32 491 62 12 66",
    "phone_raw": "+32491621266",
    "street": "Menenstraat 413",
    "postal": "8560",
    "city": "Wevelgem",
    "country": "BE",
    "vat": "BE0731.635.861",
    "vat_raw": "BE0731635861",
    "linkedin": "https://www.linkedin.com/in/pinoyb/",
    "maps": "https://www.openstreetmap.org/search?query=Menenstraat%20413%2C%208560%20Wevelgem",
}

# page key → (Dutch path, English path). Paths are directories (clean URLs).
PAGES = {
    "home": ("", "en/"),
    "odoo": ("odoo/", "en/odoo/"),
    "monitoring": ("monitoring/", "en/monitoring/"),
    "sccm": ("sccm-intune/", "en/sccm-intune/"),
    "vmware": ("vmware-scom-management-pack/", "en/vmware-scom-management-pack/"),
    "veeam": ("veeam-scom-management-pack/", "en/veeam-scom-management-pack/"),
    "cisco": ("cisco-catalyst-scom-management-pack/", "en/cisco-catalyst-scom-management-pack/"),
    "projects": ("projecten/", "en/projects/"),
    "print": ("3d-printen/", "en/3d-printing/"),
    "faq": ("faq/", "en/faq/"),
    "about": ("over-ons/", "en/about/"),
    "contact": ("contact/", "en/contact/"),
    "privacy": ("privacy/", "en/privacy/"),
    "terms": ("algemene-voorwaarden/", "en/terms-and-conditions/"),
}

LANG = "nl"


def t(nl: str, en: str) -> str:
    return nl if LANG == "nl" else en


def e(s: str) -> str:
    return html.escape(s, quote=True)


@functools.cache
def asset_hash(p: str) -> str:
    return hashlib.sha256((ROOT / "assets" / p).read_bytes()).hexdigest()[:10]


class Ctx:
    """Per-page rendering context: knows how to build relative URLs."""

    def __init__(self, key: str, lang: str):
        self.key, self.lang = key, lang
        self.canonical_lang = None  # set when the canonical URL is the other language
        self.ld: list[dict] = []  # page-specific schema.org nodes
        self.crumbs: list[tuple[str, str]] | None = None  # breadcrumb trail between home and this page
        self.og_type = "website"
        self.og_image = None  # (path under assets/, alt text) to replace the generic share image
        self.crumb_name = ""  # short breadcrumb label; defaults to the nav label or the title
        self.path = PAGES[key][0 if lang == "nl" else 1] if key in PAGES else ("" if lang == "nl" else "en/")
        self.depth = self.path.count("/")
        self.prefix = "../" * self.depth

    def asset(self, p: str) -> str:
        # Content-hash query string: browsers fetch the new file as soon as it changes.
        if p.startswith("fonts/"):  # referenced verbatim from tokens.css; never changes
            return f"{self.prefix}assets/{p}"
        return f"{self.prefix}assets/{p}?v={asset_hash(p)}"

    def url(self, key: str, lang: str | None = None, anchor: str = "") -> str:
        lang = lang or self.lang
        target = PAGES[key][0 if lang == "nl" else 1]
        href = f"{self.prefix}{target}" or "./"
        return href + (f"#{anchor}" if anchor else "")

    def abs_url(self, key: str, lang: str) -> str:
        return f"{SITE_URL}/{PAGES[key][0 if lang == 'nl' else 1]}"


# ---------------------------------------------------------------------------
# Shared building blocks
# ---------------------------------------------------------------------------

def nav_items(c: Ctx) -> list[tuple[str, str]]:
    return [
        ("monitoring", "Monitoring"),
        ("sccm", "SCCM & Intune"),
        ("odoo", "Odoo"),
        ("blog", "Blog"),
        ("faq", "FAQ"),
        ("about", t("Over mij", "About")),
        ("contact", "Contact"),
    ]


def logo(c: Ctx) -> str:
    """The original BP IT Consulting logo; the dark variant has light lettering."""
    def img(variant: str) -> str:
        return (f'<img class="logo logo--{variant}" src="{c.asset(f"img/logo{'-dark' if variant == 'dark' else ''}.png")}" '
                f'srcset="{c.asset(f"img/logo{'-dark' if variant == 'dark' else ''}@2x.png")} 2x" '
                f'alt="BP IT Consulting" width="72" height="72">')
    return img("light") + img("dark")


def header(c: Ctx) -> str:
    links = "".join(
        f'<a class="nav-link" href="{c.url(k)}"{" aria-current=\"page\"" if k == c.key else ""}>{e(label)}</a>'
        for k, label in nav_items(c)
    )
    other = "en" if c.lang == "nl" else "nl"
    switch_key = c.key if c.key in PAGES else "home"
    return f"""
<a class="skip-link" href="#main">{t("Ga naar de inhoud", "Skip to content")}</a>
<header class="site-header">
  <div class="container">
    <a class="brand" href="{c.url('home')}" aria-label="BP IT Consulting, {t('naar de startpagina', 'home')}">
      {logo(c)}
    </a>
    <nav class="nav" id="site-nav" aria-label="{t('Hoofdmenu', 'Main menu')}">
      {links}
      <a class="btn btn--primary nav-cta" href="{c.url('contact')}">{t("Neem contact op", "Get in touch")}</a>
    </nav>
    <div class="header-actions">
      <a class="lang-switch" href="{c.url(switch_key, other)}" hreflang="{other}" lang="{other}"
         aria-label="{other.upper()}: {t('Read this page in English', 'Lees deze pagina in het Nederlands')}">{other.upper()}</a>
      <button class="icon-btn" type="button" data-theme-toggle aria-pressed="false"
        data-label-dark="{t('Donkere modus inschakelen', 'Switch to dark mode')}"
        data-label-light="{t('Lichte modus inschakelen', 'Switch to light mode')}"
        aria-label="{t('Kleurmodus wisselen', 'Toggle color mode')}">
        <span class="theme-icon-dark">{icon('moon')}</span><span class="theme-icon-light">{icon('sun')}</span>
      </button>
      <button class="icon-btn menu-toggle" type="button" data-menu-toggle aria-expanded="false" aria-controls="site-nav"
        aria-label="{t('Menu', 'Menu')}">{icon('menu')}</button>
      <a class="btn btn--primary btn--sm header-cta" href="{c.url('contact')}">{t("Neem contact op", "Get in touch")}</a>
    </div>
  </div>
</header>"""


def footer(c: Ctx) -> str:
    return f"""
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-about">
        <a class="brand brand--footer" href="{c.url('home')}" aria-label="BP IT Consulting">{logo(c)}</a>
        <p>{t("Stabiele IT, slimme processen, één aanspreekpunt.",
              "Stable IT, smart processes, one point of contact.")}</p>
      </div>
      <div>
        <h2>{t("Diensten", "Services")}</h2>
        <ul>
          <li><a href="{c.url('monitoring')}">{t("Monitoring met SCOM", "Monitoring with SCOM")}</a></li>
          <li><a href="{c.url('sccm')}">{t("Endpointbeheer (SCCM & Intune)", "Endpoint management (SCCM & Intune)")}</a></li>
          <li><a href="{c.url('vmware')}">{t("VMware-management pack", "VMware management pack")}</a></li>
          <li><a href="{c.url('veeam')}">{t("Veeam-management pack", "Veeam management pack")}</a></li>
          <li><a href="{c.url('cisco')}">{t("Cisco-management pack", "Cisco management pack")}</a></li>
          <li><a href="{c.url('odoo')}">{t("Odoo-implementatie", "Odoo implementation")}</a></li>
          <li><a href="{c.url('odoo', anchor='hosting')}">{t("Hosting & licenties", "Hosting & licences")}</a></li>
          <li><a href="{c.url('faq', anchor='support')}">{t("Support & SLA", "Support & SLA")}</a></li>
          <li><a href="{c.url('print')}">{t("3D-printen", "3D printing")}</a></li>
        </ul>
      </div>
      <div>
        <h2>{t("Bedrijf", "Company")}</h2>
        <ul>
          <li><a href="{c.url('about')}">{t("Over mij", "About")}</a></li>
          <li><a href="{c.url('home', anchor='clients')}">{t("Klanten", "Clients")}</a></li>
          <li><a href="{c.url('blog')}">Blog</a></li>
          <li><a href="{c.url('projects')}">{t("Eigen projecten", "Side projects")}</a></li>
          <li><a href="{c.url('faq')}">FAQ</a></li>
          <li><a href="{c.url('contact')}">Contact</a></li>
        </ul>
      </div>
      <div>
        <h2>Contact</h2>
        <ul>
          <li><a href="mailto:{COMPANY['email']}">{COMPANY['email']}</a></li>
          <li><a href="tel:{COMPANY['phone_raw']}">{COMPANY['phone']}</a></li>
          <li><a href="{COMPANY['maps']}" rel="noopener" target="_blank">{COMPANY['street']}<br>{COMPANY['postal']} {COMPANY['city']}</a></li>
          <li><span class="text-secondary">{t("BTW", "VAT")} {COMPANY['vat']}</span></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© {YEAR} BP IT Consulting</span>
      <span>{t("Deze website gebruikt geen cookies en volgt u niet.", "This website uses no cookies and does not track you.")} · <a href="{c.url('privacy')}">{t("Privacyverklaring", "Privacy statement")}</a> · <a href="{c.url('terms')}">{t("Algemene voorwaarden", "Terms and conditions")}</a></span>
    </div>
  </div>
</footer>"""


CTA_TOPICS = {
    # topic: (title, text) for a page-specific closing call to action with a booking button
    "home": (("Een IT-uitdaging of Odoo-project?", "An IT challenge or an Odoo project?"),
             ("Van een gerichte SCOM-healthcheck tot een volledige Odoo-implementatie. Vertel me waar u tegenaan loopt en we bekijken samen de mogelijkheden.",
              "From a focused SCOM health check to a full Odoo implementation. Tell me what you are running into and we will look at the options together.")),
    "monitoring": (("Hulp nodig met SCOM-monitoring?", "Need help with SCOM monitoring?"),
                   ("Te veel ruis, een migratie op de planning of een management pack op maat? Plan een vrijblijvende kennismaking van 30 minuten en vertel me waar het knelt.",
                    "Too much noise, a migration on the horizon or a custom management pack? Book a free 30-minute introductory call and tell me where things get stuck.")),
    "vmware": (("Vragen over het management pack?", "Questions about the management pack?"),
               ("Over de installatie, de licentie of een management pack op maat voor een ander onderdeel: plan een kennismaking van 30 minuten of stuur me een bericht.",
                "About the installation, the licence or a custom management pack for another component: book a 30-minute introductory call or send me a message.")),
    "cisco": (("Vragen over het Cisco-management pack?", "Questions about the Cisco management pack?"),
              ("Over de installatie, de licentie of een management pack op maat voor een ander onderdeel: plan een kennismaking van 30 minuten of stuur me een bericht.",
               "About the installation, the licence or a custom management pack for another component: book a 30-minute introductory call or send me a message.")),
    "veeam": (("Interesse in het Veeam-management pack?", "Interested in the Veeam management pack?"),
              ("Wilt u het testen, of heeft u een vraag over de installatie of over een management pack op maat? Plan een kennismaking van 30 minuten of stuur me een bericht.",
               "Want to test it, or do you have a question about the installation or a custom management pack? Book a 30-minute introductory call or send me a message.")),
    "sccm": (("Hulp nodig met SCCM, Intune of uw Microsoft-omgeving?", "Need help with SCCM, Intune or your Microsoft environment?"),
             ("Updates die niet uitrollen, een Windows-migratie of de stap naar Intune? Plan een vrijblijvende kennismaking van 30 minuten en vertel me waar het knelt.",
              "Updates that won't deploy, a Windows migration or the move to Intune? Book a free 30-minute introductory call and tell me where things get stuck.")),
}


def cta_band(c: Ctx, topic: str | None = None) -> str:
    if topic:
        (title_nl, title_en), (text_nl, text_en) = CTA_TOPICS[topic]
        title, text = t(title_nl, title_en), t(text_nl, text_en)
        buttons = (book_button("intro", t("Plan een kennismaking", "Book an introductory call"), "btn--primary")
                   + f'<a class="btn btn--secondary" href="{c.url("contact")}">{t("Stuur een bericht", "Send a message")}</a>')
    else:
        title = t("Een project of een vraag?", "A project or a question?")
        text = t("Vertel me waar het vandaag knelt, in uw IT-omgeving of in uw bedrijfsprocessen. In een eerste gesprek bekijken we samen wat mogelijk is.",
                 "Tell me where things get stuck today, in your IT environment or in your business processes. In a first conversation we look at the options together.")
        buttons = (f'<a class="btn btn--primary" href="{c.url("contact")}">{t("Neem contact op", "Get in touch")} {icon("arrow-right", "arrow")}</a>'
                   f'<a class="btn btn--secondary" href="mailto:{COMPANY["email"]}">{icon("mail")} {COMPANY["email"]}</a>')
    note = ""
    if topic == "home":
        note = f'\n      <p class="cta-note">{t("Vrijblijvend kennismakingsgesprek · Rechtstreeks met mij", "No-obligation introductory call · Directly with me")}</p>'
    return f"""
<section class="section" aria-labelledby="cta-title">
  <div class="container">
    <div class="cta-band" data-reveal>
      <h2 id="cta-title">{title}</h2>
      <p>{text}</p>
      <div class="cluster">
        {buttons}
      </div>{note}
    </div>
  </div>
</section>"""


def page_header(c: Ctx, eyebrow: str, title: str, lead: str) -> str:
    return f"""
<section class="page-header">
  <div class="container">
    <span class="eyebrow">{eyebrow}</span>
    <h1>{title}</h1>
    <p class="lead">{lead}</p>
  </div>
</section>"""


ORG_ID = f"{SITE_URL}/#org"
PERSON_ID = f"{SITE_URL}/#bert"
WEBSITE_ID = f"{SITE_URL}/#website"


def org_node() -> dict:
    return {
        "@type": "ProfessionalService",
        "@id": ORG_ID,
        "name": COMPANY["name"],
        "url": SITE_URL + "/",
        "logo": {"@type": "ImageObject", "url": f"{SITE_URL}/assets/img/logo-original.jpg"},
        "image": f"{SITE_URL}/assets/img/og-nl.png",
        "description": t("IT-consultancy in Wevelgem: Microsoft System Center (monitoring met SCOM, endpointbeheer met SCCM en Intune), Windows-infrastructuur, Odoo-implementatie, en 3D-printen op aanvraag.",
                         "IT consultancy in Wevelgem, Belgium: Odoo implementation, monitoring with SCOM, endpoint management with SCCM and Intune, and 3D printing on demand."),
        "email": COMPANY["email"],
        "telephone": COMPANY["phone_raw"],
        "vatID": COMPANY["vat_raw"],
        "address": {
            "@type": "PostalAddress",
            "streetAddress": COMPANY["street"],
            "postalCode": COMPANY["postal"],
            "addressLocality": COMPANY["city"],
            "addressRegion": "West-Vlaanderen",
            "addressCountry": COMPANY["country"],
        },
        "areaServed": {"@type": "Country", "name": "Belgium"},
        "priceRange": "€€",
        "founder": {"@id": PERSON_ID},
        "sameAs": [COMPANY["linkedin"], "https://github.com/BPITConsulting"],
        "knowsAbout": ["Odoo", "ERP", "Peppol e-invoicing", "System Center Operations Manager (SCOM)",
                       "Microsoft Configuration Manager (SCCM)", "Microsoft Intune", "SquaredUp",
                       "VMware vSphere monitoring", "Windows Server", "3D printing"],
    }


def person_node(full: bool = False) -> dict:
    node = {"@type": "Person", "@id": PERSON_ID, "name": "Bert Pinoy", "sameAs": [COMPANY["linkedin"]]}
    if full:
        node |= {
            "jobTitle": t("Zaakvoerder en IT-consultant", "Managing director and IT consultant"),
            "worksFor": {"@id": ORG_ID},
            "image": f"{SITE_URL}/assets/img/bert.webp",
            "url": f"{SITE_URL}/{PAGES['about'][0 if LANG == 'nl' else 1]}",
            "knowsAbout": ["Odoo", "SCOM", "SCCM", "Intune", "SquaredUp", "PowerShell", "Windows Server"],
            "knowsLanguage": ["nl", "en", "fr"],
        }
    return node


def service_node(c: "Ctx", name: str, service_type: str, description: str, **extra) -> dict:
    return {"@type": "Service", "@id": f"{c.abs_url(c.key, c.lang)}#service", "name": name, "serviceType": service_type,
            "description": description, "provider": {"@id": ORG_ID}, "areaServed": {"@type": "Country", "name": "Belgium"},
            "url": c.abs_url(c.key, c.lang)} | extra


def og_image_url(c: Ctx) -> str:
    """Absolute URL of the page's share image (1200x630)."""
    path = c.og_image[0] if c.og_image else f"img/og-{c.lang}.png"
    return f"{SITE_URL}/assets/{path}?v={asset_hash(path)}"  # new URL when the image changes: share previews refresh


def json_ld(c: Ctx, full_title: str, description: str, page_url: str) -> str:
    lang_code = "nl-BE" if c.lang == "nl" else "en"
    home = c.abs_url("home", c.lang)
    page_types = {"about": "AboutPage", "contact": "ContactPage", "faq": "FAQPage", "blog": "CollectionPage"}
    page = {"@type": page_types.get(c.key, "CollectionPage" if c.key.startswith("blog-cat:") else "WebPage"),
            "@id": f"{page_url}#webpage", "url": page_url, "name": full_title, "description": description,
            "inLanguage": lang_code, "isPartOf": {"@id": WEBSITE_ID}, "publisher": {"@id": ORG_ID},
            "primaryImageOfPage": og_image_url(c)}
    if getattr(c, "faq", None):
        page["mainEntity"] = c.faq
    if c.key == "home":
        page["about"] = {"@id": ORG_ID}
    else:
        trail = [(t("Start", "Home"), home)] + (c.crumbs if c.crumbs is not None else []) + [(None, page_url)]
        items = []
        for i, (name, url) in enumerate(trail, 1):
            short = dict(nav_items(c)) | {"privacy": t("Privacyverklaring", "Privacy statement"), "print": t("3D-printen", "3D printing")}
            items.append({"@type": "ListItem", "position": i, "item": url,
                          "name": name or c.crumb_name or short.get(c.key) or full_title.split(" · BP IT Consulting")[0]})
        page["breadcrumb"] = {"@type": "BreadcrumbList", "itemListElement": items}
    graph = [
        org_node(),
        {"@type": "WebSite", "@id": WEBSITE_ID, "url": SITE_URL + "/", "name": COMPANY["name"],
         "inLanguage": ["nl-BE", "en"], "publisher": {"@id": ORG_ID}},
        person_node(full=c.key == "about"),
        page,
        *c.ld,
    ]
    data = {"@context": "https://schema.org", "@graph": graph}
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'


def layout(c: Ctx, title: str, description: str, body: str) -> str:
    full_title = title if c.key == "home" else f"{title} · BP IT Consulting"
    if len(full_title) > 65:  # Google cuts titles at ~60 characters; keep the page's own words
        full_title = title
    alternates = ""
    canonical = ""
    if c.key in PAGES and c.canonical_lang is None:
        canonical = f'<link rel="canonical" href="{c.abs_url(c.key, c.canonical_lang or c.lang)}">'
        alternates = (
            f'<link rel="alternate" hreflang="nl-BE" href="{c.abs_url(c.key, "nl")}">'
            f'<link rel="alternate" hreflang="en" href="{c.abs_url(c.key, "en")}">'
            f'<link rel="alternate" hreflang="x-default" href="{c.abs_url(c.key, "nl")}">'
        )
    page_url = c.abs_url(c.key, c.canonical_lang or c.lang) if c.key in PAGES else ""
    return f"""<!DOCTYPE html>
<html lang="{'nl-BE' if c.lang == 'nl' else 'en'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(description)}">
<meta name="theme-color" content="#F6F5F3" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#141518" media="(prefers-color-scheme: dark)">
{canonical}{alternates}
<meta property="og:type" content="{c.og_type}">
<meta property="og:site_name" content="BP IT Consulting">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(description)}">
{f'<meta property="og:url" content="{page_url}">' if page_url else ''}
<meta property="og:image" content="{og_image_url(c)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(c.og_image[1] if c.og_image else t("BP IT Consulting: Microsoft-infrastructuur die gewoon werkt. SCOM-monitoring, SCCM & Intune, eigen management packs en officiële Odoo Learning Partner", "BP IT Consulting: Microsoft infrastructure that simply works. SCOM monitoring, SCCM & Intune, in-house management packs and official Odoo Learning Partner"))}">
<meta property="og:locale" content="{'nl_BE' if c.lang == 'nl' else 'en_GB'}">
<meta property="og:locale:alternate" content="{'en_GB' if c.lang == 'nl' else 'nl_BE'}">
<meta name="twitter:card" content="summary_large_image">
{f'<link rel="canonical" href="{c.abs_url(c.key, c.canonical_lang)}">' if c.canonical_lang else ''}
<link rel="icon" href="{c.asset('img/favicon.png')}" type="image/png">
<link rel="apple-touch-icon" href="{c.asset('img/apple-touch-icon.png')}">
<link rel="preload" href="{c.asset('fonts/figtree-latin-wght-normal.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{c.asset('css/tokens.css')}">
<link rel="stylesheet" href="{c.asset('css/site.css')}">
<script>try{{var m=localStorage.getItem("bpit-theme");if(m)document.documentElement.dataset.theme=m}}catch(_){{}}</script>
<script src="{c.asset('js/site.js')}" defer></script>
<script async src="https://plausible.io/js/pa-h3RH0-Z1JlqJ1YJIdvRC6.js"></script>
<script>window.plausible=window.plausible||function(){{(plausible.q=plausible.q||[]).push(arguments)}},plausible.init=plausible.init||function(i){{plausible.o=i||{{}}}};plausible.init()</script>
{json_ld(c, full_title, description, page_url) if page_url else '<meta name="robots" content="noindex">'}
</head>
<body>
{header(c)}
<main id="main">
{body}
</main>
{footer(c)}
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Content
# ---------------------------------------------------------------------------

def odoo_apps() -> list[tuple[str, str, str]]:
    return [
        ("trending-up", t("Verkoop", "Sales"), t("Offertes en orders", "Quotes and orders")),
        ("contact", "CRM", t("Leads en opvolging", "Leads and follow-up")),
        ("calculator", t("Boekhouding", "Accounting"), t("Inclusief Belgische fiscaliteit", "Including Belgian tax rules")),
        ("receipt", t("(E-)facturatie", "(E-)invoicing"), t("Peppol ingebouwd", "Peppol built in")),
        ("warehouse", t("Voorraad", "Inventory"), t("Stock en logistiek", "Stock and logistics")),
        ("store", t("Kassa", "Point of Sale"), t("Winkel en horeca", "Retail and hospitality")),
        ("bag", "Webshop", t("Online verkopen", "Sell online")),
        ("globe", "Website", t("Uw site in Odoo", "Your site in Odoo")),
        ("pen", "Blog", t("Content en nieuws", "Content and news")),
        ("kanban", t("Project", "Project"), t("Taken en planning", "Tasks and planning")),
        ("clock", t("Urenstaten", "Timesheets"), t("Uren registreren", "Track time")),
        ("refresh", t("Abonnementen", "Subscriptions"), t("Terugkerende omzet", "Recurring revenue")),
        ("headset", "Helpdesk", t("Tickets met SLA", "Tickets with SLAs")),
        ("calendar", t("Afspraken", "Appointments"), t("Online boeken", "Online booking")),
        ("ticket", t("Evenementen", "Events"), t("Inschrijvingen en tickets", "Registrations and tickets")),
        ("wrench", t("Onderhoud", "Maintenance"), t("Toestellen en interventies", "Equipment and work orders")),
        ("key", t("Verhuur", "Rental"), t("Reservaties en retour", "Bookings and returns")),
        ("share", t("Sociale media", "Social marketing"), t("Posts plannen", "Schedule posts")),
    ]


CLIENTS = [
    ("the-flock-cycling", "The Flock Cycling", "https://theflockcycling.be"),
    ("heyhector", "HeyHector", "https://heyhector.be"),
    ("iv-crafted", "IV Crafted", "https://ivcrafted.be"),
    ("tritimegear", "Tritimegear", "https://tritimegear.be"),
    ("foxcon", "Foxcon", "https://foxcon.be"),
    ("olyra", "OLYRA", "https://olyra-marbella.com"),
    ("elastische-voegwerken", t("Elastische Voegwerken", "Elastische Voegwerken"), "https://elastischevoegwerkendl.be"),
    ("vlijmscherp", "Vlijmscherp", "https://www.vlijmscherp.site"),
]


def clients_grid(c: Ctx) -> str:
    tiles = "".join(
        f'<a class="logo-tile" href="{url}" target="_blank" rel="noopener" data-reveal style="--reveal-delay:{i * 50}ms">'
        f'<img src="{c.asset(f"img/clients/{slug}.webp")}" alt="{e(name)}" loading="lazy"></a>'
        for i, (slug, name, url) in enumerate(CLIENTS)
    )
    return f'<div class="logos">{tiles}</div>'


def why_cards() -> str:
    items = [
        ("users", t("Eén aanspreekpunt", "One point of contact"),
         t("U spreekt rechtstreeks met mij. Geen tussenpersonen, wel korte lijnen en duidelijke communicatie.",
           "You talk directly to me. No intermediaries, just short lines and clear communication.")),
        ("layers", t("Software én infrastructuur", "Software and infrastructure"),
         t("Ik kijk verder dan één toepassing. Van Windows-infrastructuur en monitoring tot bedrijfssoftware: oplossingen moeten niet alleen afzonderlijk goed werken, maar ook op elkaar aansluiten. Ik pak problemen aan bij de oorzaak.",
           "I look beyond a single application. From Windows infrastructure and monitoring to business software: solutions should not only work well on their own, but also fit together. I tackle problems at their root cause.")),
        ("target", t("Duidelijke afspraken, zonder verrassingen", "Clear agreements, no surprises"),
         t("Vooraf maken we heldere afspraken over de aanpak, planning en verwachtingen. Tijdens het project blijft u op de hoogte van de voortgang.",
           "Up front, we make clear agreements on the approach, planning and expectations. During the project, you stay informed of the progress.")),
    ]
    return "".join(
        f'<article class="card" data-reveal style="--reveal-delay:{i * 80}ms"><span class="icon-tile">{icon(ic)}</span>'
        f'<h3>{title}</h3><p>{text}</p></article>'
        for i, (ic, title, text) in enumerate(items)
    )


def approach_steps() -> str:
    steps = [
        (t("Analyse", "Analysis"), t("Ik breng uw processen in kaart en samen bepalen we waar de grootste winst zit.",
                                      "I map your processes and together we decide where the biggest gain is.")),
        (t("Inrichting", "Set-up"), t("Odoo wordt geconfigureerd volgens uw werkwijze, getest in een sandbox met uw eigen data.",
                                       "Odoo is configured around the way you work and tested in a sandbox with your own data.")),
        ("Go-live", t("Gefaseerde overstap, data-migratie en opleiding van uw team. Zonder kinderziektes.",
                      "A phased switch-over, data migration and training for your team. No teething problems.")),
        (t("Optimalisatie & support", "Optimise & support"), t("Na de start blijf ik bijsturen, met heldere SLA-afspraken via Odoo Helpdesk.",
                                                              "After launch I keep improving, with clear SLA agreements through Odoo Helpdesk.")),
    ]
    return "".join(
        f'<div class="step" data-reveal style="--reveal-delay:{i * 80}ms"><h3>{title}</h3><p>{text}</p></div>'
        for i, (title, text) in enumerate(steps)
    )


def about_block(c: Ctx) -> str:
    facts = [
        t("15+ jaar System Center", "15+ years of System Center"),
        "MCSE Cloud Platform &amp; Infrastructure",
        "ITIL v3",
        t("Officiële Odoo Learning Partner", "Official Odoo Learning Partner"),
        t("Nederlands, Engels, Frans", "Dutch, English, French"),
    ]
    tags = "".join(f'<span class="tag">{x}</span>' for x in facts)
    return f"""
<section class="section section--muted" id="about" aria-labelledby="about-title">
  <div class="container about-home" data-reveal>
    <figure class="portrait about-home-photo"><img src="{c.asset('img/bert.webp')}" alt="{t('Portret van Bert Pinoy', 'Portrait of Bert Pinoy')}" width="200" height="200" loading="lazy" data-lightbox></figure>
    <div class="stack" style="--stack-gap: var(--spacing-4)">
      <span class="eyebrow">{t("Over mij", "About me")}</span>
      <h2 id="about-title">{t("U werkt rechtstreeks met mij", "You work directly with me")}</h2>
      <p class="lead">{t("Ik ben Bert Pinoy, zaakvoerder en zelfstandig IT-consultant bij BP IT Consulting in Wevelgem.",
                         "I'm Bert Pinoy, managing director and independent IT consultant at BP IT Consulting in Wevelgem, Belgium.")}</p>
      <p class="text-secondary">{t("Al meer dan 15 jaar ondersteun ik organisaties bij het beheer en de optimalisatie van hun Microsoft-omgeving, met een sterke focus op SCOM, SCCM en Intune: tot 2019 bij RealDolmen, sindsdien als zelfstandige.",
                                  "For more than 15 years I've been supporting organisations in managing and optimising their Microsoft environment, with a strong focus on SCOM, SCCM and Intune: at RealDolmen until 2019, independently since then.")}</p>
      <p class="text-secondary">{t("Geen wisselende consultants of onnodige tussenpersonen. U werkt rechtstreeks met mij, van de eerste analyse tot de uitvoering en ondersteuning.",
                                  "No rotating consultants or unnecessary intermediaries. You work directly with me, from the first analysis to delivery and support.")}</p>
      <p class="text-secondary">{t("Beschikbaar voor projectmatige opdrachten, technische ondersteuning en langdurige consultancy, zowel op afstand als ter plaatse.",
                                  "Available for project-based assignments, technical support and long-term consultancy, both remotely and on site.")}</p>
      <div class="cluster" style="--cluster-gap: var(--spacing-2)">{tags}</div>
      <div class="cluster">
        <a class="btn btn--secondary" href="{c.url('about')}">{t("Meer over mij", "More about me")} {icon('arrow-right', 'arrow')}</a>
        <a class="btn btn--ghost" href="{COMPANY['linkedin']}" target="_blank" rel="noopener me">{icon('linkedin')} LinkedIn</a>
      </div>
    </div>
  </div>
</section>"""


def page_home(c: Ctx) -> str:
    def track(ic, label, title, lead, items, extra, buttons, foot=""):
        lis = "".join(f"<li>{icon('check-circle')}<span>{x}</span></li>" for x in items)
        return (f'<article class="card track" data-reveal><div class="track-head"><span class="icon-tile">{icon(ic)}</span>'
                f'<div><p class="track-for">{label}</p><h3>{title}</h3></div>{foot}</div><p>{lead}</p>'
                f'<ul class="checklist">{lis}</ul>{extra}<div class="track-foot">{buttons}'
                '</div></article>')

    odoo_track = track(
        "layers", t("Voor kmo's", "For SMEs"), t("Odoo-implementatie", "Odoo implementation"),
        t("Eén platform voor uw verkoop, boekhouding, voorraad en projecten. Ingericht volgens uw bedrijfsprocessen, zonder onnodige complexiteit.",
          "One platform for your sales, accounting, inventory and projects. Set up around your business processes, without unnecessary complexity."),
        [t("Analyse en inrichting op maat", "Tailored analysis and set-up"),
         t("Peppol-e-facturatie, verplicht sinds 2026", "Peppol e-invoicing, mandatory since 2026"),
         t("Migratie vanuit Exact, Sage of SAP", "Migration from Exact, Sage or SAP"),
         t("Opleiding en ondersteuning met duidelijke SLA-afspraken", "Training and support with clear SLA agreements")],
        "",
        f'<a class="btn btn--primary btn--sm" href="{c.url("odoo")}">{t("Odoo voor uw bedrijf", "Odoo for your business")} {icon("arrow-right", "arrow")}</a>',
        f'<a class="track-badge-link" href="https://www.odoo.com/" target="_blank" rel="noopener"><img class="track-badge" src="{c.asset("img/odoo-learning-partner.svg")}" alt="{t("Officiële Odoo Learning Partner, naar odoo.com", "Official Odoo Learning Partner, go to odoo.com")}" width="128" height="64"></a>')
    sc_track = track(
        "server", t("Voor IT-teams", "For IT teams"), t("Microsoft System Center", "Microsoft System Center"),
        t("Monitoring, beheer en optimalisatie van Windows-omgevingen. Van een gerichte healthcheck tot een volledige implementatie of migratie.",
          "Monitoring, management and optimisation of Windows environments. From a focused health check to a full implementation or migration."),
        [t("Monitoring met SCOM, van implementatie tot migratie", "Monitoring with SCOM, from implementation to migration"),
         t("SCOM-healthcheck aan een vaste prijs van ", "SCOM health check at a fixed price of ") + page_monitoring.eur(1950),
         t("Updates en toestellen beheren met SCCM en Intune", "Updates and devices managed with SCCM and Intune"),
         t("Dashboards in SquaredUp, op maat van uw team", "SquaredUp dashboards tailored to your team"),
         t("Eigen management packs voor ", "In-house management packs for ") + f'<a href="{c.url("vmware")}">VMware</a>, <a href="{c.url("veeam")}">Veeam</a> '
         + t("en", "and") + f' <a href="{c.url("cisco")}">Cisco</a>'],
        "",
        f'<a class="btn btn--primary btn--sm" href="{c.url("monitoring")}">{t("Monitoring met SCOM", "Monitoring with SCOM")} {icon("arrow-right", "arrow")}</a>'
        f'<a class="btn btn--secondary btn--sm" href="{c.url("sccm")}">SCCM &amp; Intune</a>')

    others = [
        ("life-buoy", "Support & SLA", t("Supportabonnementen met vaste reactietijden.", "Support subscriptions with fixed response times."), c.url("faq", anchor="support")),
        ("printer", t("3D-printen", "3D printing"), t("Upload uw STL- of 3MF-bestand, offerte binnen 24 uur.", "Upload your STL or 3MF file, quote within 24 hours."), c.url("print")),
    ]
    others_html = "".join(
        f'<a class="card card--link other" href="{h}" data-reveal><span class="icon-tile">{icon(i)}</span><span><b>{a}</b><small>{d}</small></span>{icon("arrow-right")}</a>'
        for i, a, d, h in others)

    sc_exp = [
        (t("Retailketen", "Retail chain"), t("SCCM, SCOM en PKI", "SCCM, SCOM and PKI"), t("Sinds 2024", "Since 2024")),
        (t("Internationale retailgroep", "International retail group"), t("SCOM en SquaredUp", "SCOM and SquaredUp"), t("Sinds 2021", "Since 2021")),
        (t("Diverse klanten", "Various clients"), t("Migraties naar SCOM 2022 en 2025", "Migrations to SCOM 2022 and 2025"), t("Sinds 2019", "Since 2019")),
        ("RealDolmen", t("SCCM- en SCOM-implementaties", "SCCM and SCOM implementations"), "2010 – 2019"),
    ]
    exp_rows = "".join(f'<div class="row"><h4>{a}</h4><p>{d}</p><span class="tag">{w}</span></div>' for a, d, w in sc_exp)

    boards = f"""
    <div class="boards" aria-hidden="true">
      <div class="board"><div class="board-inner">
        <div class="board-head"><strong>{t("Microsoft-omgeving", "Microsoft environment")}</strong><span class="tag">{t("IT-team", "IT team")}</span></div>
        <div class="board-rows">
          <div class="board-row"><span class="app-icon">{icon('server')}</span><span><b>{t("Windows-servers", "Windows servers")}</b><small>{t("SCOM · 412 agents", "SCOM · 412 agents")}</small></span><span class="status status--live">{t("Gezond", "Healthy")}</span></div>
          <div class="board-row"><span class="app-icon">{icon('monitor')}</span><span><b>{t("Software-updates", "Software updates")}</b><small>{t("SCCM · 1.850 toestellen", "SCCM · 1,850 devices")}</small></span><span class="status status--live">{t("Uitgerold", "Deployed")}</span></div>
          <div class="board-row"><span class="app-icon">{icon('cloud')}</span><span><b>VMware vSphere</b><small>3 vCenters</small></span><span class="status status--progress">{t("1 waarschuwing", "1 warning")}</span></div>
        </div>
        <p class="board-note">{t("Voorbeeld met fictieve aantallen", "Example with fictitious figures")}</p>
      </div></div>
      <div class="board board--offset"><div class="board-inner">
        <div class="board-head"><strong>{t("Odoo-omgeving", "Odoo workspace")}</strong><span class="tag">{t("Kmo", "SME")}</span></div>
        <div class="board-rows">
          <div class="board-row"><span class="app-icon">{icon('contact')}</span><span><b>{t("Verkoop &amp; CRM", "Sales &amp; CRM")}</b><small>{t("Van lead tot factuur", "From lead to invoice")}</small></span><span class="status status--live">Live</span></div>
          <div class="board-row"><span class="app-icon">{icon('receipt')}</span><span><b>{t("Boekhouding &amp; Peppol", "Accounting &amp; Peppol")}</b><small>{t("E-facturen automatisch", "E-invoices on autopilot")}</small></span><span class="status status--live">Live</span></div>
        </div>
      </div></div>
    </div>"""

    body = f"""
<section class="hero">
  <div class="container split">
    <div class="hero-copy">
      <span class="eyebrow">{t("Microsoft- en Odoo-consultant in Wevelgem", "Microsoft and Odoo consultant in Belgium")}</span>
      <h1 class="display">{t("Microsoft-infrastructuur <em>die gewoon werkt.</em>", "Microsoft infrastructure <em>that simply works.</em>")}</h1>
      <p class="lead">{t("Ik ben Bert Pinoy. Al meer dan 15 jaar help ik IT-teams met SCOM-monitoring, SCCM, Intune en Windows-infrastructuur.",
                         "I'm Bert Pinoy. For more than 15 years I've been helping IT teams with SCOM monitoring, SCCM, Intune and Windows infrastructure.")}</p>
      <p class="lead">{t("Daarnaast begeleid ik kmo's als officiële Odoo Learning Partner bij hun digitalisering.",
                         "I also guide SMEs through their digitalisation as an official Odoo Learning Partner.")}</p>
      <div class="cluster">
        <a class="btn btn--primary" href="#services">{t("Microsoft-diensten", "Microsoft services")} {icon('arrow-right', 'arrow')}</a>
        <a class="btn btn--secondary" href="{c.url('odoo')}">{t("Odoo voor kmo's", "Odoo for SMEs")}</a>
      </div>
      <div class="hero-meta">
        <span>{icon('check-circle')} {t("15+ jaar System Center", "15+ years of System Center")}</span>
        <span>{icon('check-circle')} {t("Officiële Odoo Learning Partner", "Official Odoo Learning Partner")}</span>
        <span>{icon('check-circle')} {t("Op afstand of ter plaatse", "Remote or on site")}</span>
      </div>
    </div>
    {boards}
  </div>
</section>

<section class="section section--muted" id="services" aria-labelledby="services-title">
  <div class="container stack" style="--stack-gap: var(--spacing-6)">
    <div class="section-head">
      <span class="eyebrow">{t("Diensten", "Services")}</span>
      <h2 id="services-title">{t("Twee specialisaties, één aanspreekpunt", "Two specialisms, one point of contact")}</h2>
    </div>
    <div class="tracks">{sc_track}{odoo_track}</div>
    <div class="others">{others_html}</div>
  </div>
</section>

<section class="section home-why" aria-labelledby="why-title">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">{t("Waarom BP IT Consulting", "Why BP IT Consulting")}</span>
      <h2 id="why-title">{t("Technologie die voor u werkt, niet omgekeerd", "Technology that works for you, not the other way round")}</h2>
    </div>
    <div class="grid">{why_cards()}</div>
  </div>
</section>

<section class="section section--muted home-clients" id="clients" aria-labelledby="clients-title">
  <div class="container stack" style="--stack-gap: var(--spacing-12)">
    <div class="section-head">
      <span class="eyebrow">{t("Klanten", "Clients")}</span>
      <h2 id="clients-title">{t("Vertrouwd door organisaties, groot en klein", "Trusted by organisations, large and small")}</h2>
    </div>
    <div class="stack" style="--stack-gap: var(--spacing-5)">
      <h3>{t("System Center-opdrachten", "System Center assignments")}</h3>
      <div class="rows rows--compact">{exp_rows}</div>
    </div>
    <div class="stack" style="--stack-gap: var(--spacing-5)">
      <h3>{t("Odoo-klanten", "Odoo clients")}</h3>
      {clients_grid(c)}
    </div>
  </div>
</section>
{page_cases.home_block(c)}
{about_block(c)}
{page_blog.latest_block(c, tuple(page_blog.CATEGORIES), extra_class="home-blog")}
{page_projects.home_block(c)}
{cta_band(c, "home")}"""
    return layout(c, t("BP IT Consulting · SCOM-, SCCM- en Odoo-consultant in Wevelgem", "BP IT Consulting · SCOM, SCCM and Odoo consultant, Belgium"),
                  t("SCOM-, SCCM- en Intune-consultant met 15+ jaar ervaring in Microsoft-infrastructuur, in Wevelgem. Ook officiële Odoo Learning Partner voor kmo's.",
                    "SCOM, SCCM and Intune consultant with 15+ years of experience in Microsoft infrastructure, in Belgium. Also an official Odoo Learning Partner for SMEs."),
                  body)


def page_odoo(c: Ctx) -> str:
    why = [
        ("target", t("Afgestemd op uw werking", "Fitted to how you work"),
         t("Ik vertrek vanuit uw dagelijkse realiteit, niet vanuit de software. Zo past Odoo zich aan uw bedrijf aan, en niet omgekeerd.",
           "I start from your day-to-day reality, not from the software. Odoo adapts to your business, not the other way round.")),
        ("zap", t("Minder risico, sneller resultaat", "Less risk, faster results"),
         t("Als officiële Odoo-partner heb ik korte lijnen met Odoo zelf. Problemen worden sneller opgelost en nieuwe functies vlot ingezet.",
           "As an official Odoo partner I have direct lines to Odoo itself. Issues get solved faster and new features land smoothly.")),
        ("users", t("Eén aanspreekpunt", "One point of contact"),
         t("Advies, implementatie en support bij dezelfde persoon, die ook de infrastructuur eronder kent.",
           "Advice, implementation and support from the same person, who also knows the infrastructure underneath.")),
    ]
    why_html = "".join(
        f'<article class="card" data-reveal style="--reveal-delay:{i * 80}ms"><span class="icon-tile">{icon(ic)}</span><h3>{a}</h3><p>{b}</p></article>'
        for i, (ic, a, b) in enumerate(why)
    )
    hosting = [
        ("Odoo Online", "SaaS", t("Volledig beheerd door Odoo. Snel van start, updates automatisch. Ideaal voor standaardprocessen.",
                                  "Fully managed by Odoo. Quick to start, automatic updates. Ideal for standard processes.")),
        ("Odoo.sh", "PaaS", t("Beheerde hosting met ruimte voor eigen modules en ontwikkelomgevingen.",
                              "Managed hosting with room for custom modules and staging environments.")),
        ("On-premise", t("Eigen server", "Your own server"), t("In uw eigen omgeving of private cloud, wanneer volledige controle nodig is.",
                                                              "In your own environment or private cloud, when you need full control.")),
    ]
    hosting_rows = "".join(
        f'<div class="row"><h3>{a}</h3><p>{c_}</p><span class="tag">{b}</span></div>' for a, b, c_ in hosting
    )
    licences = [
        ("One App Free", t("1 app, onbeperkt aantal gebruikers. Gratis.", "1 app, unlimited users. Free."), t("Gratis", "Free")),
        ("Standard", t("Alle apps tegen een vaste prijs per gebruiker.", "All apps for a fixed price per user."), t("Per gebruiker", "Per user")),
        ("Custom", t("Alle apps, plus Odoo.sh, maatwerk en de externe API.", "All apps, plus Odoo.sh, custom code and the external API."), t("Per gebruiker", "Per user")),
    ]
    licence_rows = "".join(
        f'<div class="row"><h3>{a}</h3><p>{b}</p><span class="tag">{c_}</span></div>' for a, b, c_ in licences
    )
    cases = [
        ("The Flock Cycling", "https://theflockcycling.be", ["Website", "eCommerce"]),
        ("Tritimegear", "https://tritimegear.be", ["Website"]),
        ("IV Crafted", "https://ivcrafted.be", ["Website", t("Facturatie", "Invoicing")]),
        ("Vlijmscherp", "https://www.vlijmscherp.site", ["Website"]),
    ]
    case_rows = "".join(
        f'<div class="row"><h3><a href="{url}" target="_blank" rel="noopener">{name}</a></h3>'
        f'<div class="cluster" style="--cluster-gap: var(--spacing-2)">{"".join(f"<span class=tag>{x}</span>" for x in tags)}</div>'
        f'<span class="status status--live">Live</span></div>'
        for name, url, tags in cases
    )
    apps = "".join(
        f'<div class="app"><span class="app-icon">{icon(ic)}</span><span><b>{name}</b><small>{desc}</small></span></div>'
        for ic, name, desc in odoo_apps()
    )
    migr = [t("Exact", "Exact"), "Sage", "SAP Business One", t("Excel en losse tools", "Spreadsheets and loose tools")]
    body = f"""
{page_header(c, t("Odoo-implementatie", "Odoo implementation"),
             t("Odoo, afgestemd op hoe uw bedrijf écht werkt", "Odoo, fitted to how your business really works"),
             t("Eén geïntegreerd platform in plaats van losse software die niet met elkaar praat. Ik zorg voor een implementatie zonder kinderziektes.",
               "One integrated platform instead of separate tools that don't talk to each other. I make sure the implementation runs without teething problems."))}

<section class="section section--muted" aria-labelledby="partner-title">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">{t("Waarom een Odoo-partner", "Why an Odoo partner")}</span>
      <h2 id="partner-title">{t("Waarom samenwerken met een Odoo-partner?", "Why work with an Odoo partner?")}</h2>
    </div>
    <div class="grid">{why_html}</div>
  </div>
</section>

<section class="section" aria-labelledby="method-title">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">{t("Methode", "Method")}</span>
      <h2 id="method-title">{t("Pragmatisch, in kleine stappen, met snel resultaat", "Pragmatic, step by step, with quick results")}</h2>
      <p class="lead">{t("Ik werk volgens de Odoo Implementation Methodology, met korte lijnen en snelle feedback.",
                         "I follow the Odoo Implementation Methodology, with short lines and quick feedback.")}</p>
    </div>
    <div class="steps">{approach_steps()}</div>
  </div>
</section>

<section class="section section--muted" aria-labelledby="apps-title">
  <div class="container split">
    <div class="section-head">
      <span class="eyebrow">{t("Apps", "Apps")}</span>
      <h2 id="apps-title">{t("Alles in één platform, enkel wat u nodig heeft", "Everything in one platform, only what you need")}</h2>
      <p class="lead">{t("Een selectie van de Odoo-apps die ik dagelijks implementeer. Ik activeer alleen wat uw bedrijf vooruit helpt.",
                         "A selection of the Odoo apps I implement every day. I only switch on what moves your business forward.")}</p>
    </div>
    <div class="apps">{apps}</div>
  </div>
</section>

<section class="section" aria-labelledby="peppol-title">
  <div class="container stack" style="--stack-gap: var(--spacing-12)">
    <div class="callout" data-reveal>
      <span class="icon-tile">{icon('receipt')}</span>
      <div>
        <h2 id="peppol-title" style="font-size: var(--font-size-lg)">{t("Klaar voor verplichte e-facturatie via Peppol", "Ready for mandatory Peppol e-invoicing")}</h2>
        <p>{t("Sinds 1 januari 2026 is B2B e-facturatie via Peppol verplicht in België. Odoo heeft een gratis ingebouwd Peppol-toegangspunt, en ik zet het mee op met uw boekhouding.",
              "Since 1 January 2026, B2B e-invoicing via Peppol is mandatory in Belgium. Odoo has a free built-in Peppol access point, and I set it up together with your accounting.")}</p>
      </div>
      <a class="btn btn--secondary" href="{c.url('faq', anchor='peppol')}">{t("Meer info", "Learn more")}</a>
    </div>

    <div class="split split--even">
      <div class="stack">
        <h2 id="hosting">{t("Hosting naar keuze", "Hosting of your choice")}</h2>
        <p class="text-secondary">{t("Ik adviseer het model dat past bij uw processen, budget en nood aan maatwerk.",
                                      "I advise the model that fits your processes, budget and need for customisation.")}</p>
        <div class="rows">{hosting_rows}</div>
      </div>
      <div class="stack">
        <h2 id="licences">{t("Licenties", "Licences")}</h2>
        <p class="text-secondary">{t("Odoo-licenties worden rechtstreeks bij Odoo afgerekend. De implementatie is maatwerk: vraag gerust een prijs op.",
                                      "Odoo licences are billed directly by Odoo. Implementation is tailored: just ask for a quote.")}</p>
        <div class="rows">{licence_rows}</div>
      </div>
    </div>
  </div>
</section>

<section class="section section--muted" aria-labelledby="migration-title">
  <div class="container split split--center">
    <div class="stack">
      <span class="eyebrow">{t("Migratie", "Migration")}</span>
      <h2 id="migration-title">{t("Overstappen zonder dataverlies", "Switch over without losing data")}</h2>
      <p class="text-secondary">{t("Via dataprofilering en opschoning, mapping, pilots in een sandbox en een gefaseerde migratie met validatie breng ik uw gegevens veilig over.",
                                    "Through data profiling and cleaning, mapping, sandbox pilots and a phased migration with validation, I move your data over safely.")}</p>
    </div>
    <ul class="checklist card">{"".join(f"<li>{icon('check-circle')}<span>{t('Van', 'From')} <b>{m}</b></span></li>" for m in migr)}</ul>
  </div>
</section>

<section class="section" aria-labelledby="cases">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">{t("Realisaties", "Work")}</span>
      <h2 id="cases">{t("Recente projecten", "Recent projects")}</h2>
    </div>
    <div class="rows">{case_rows}</div>
    <div style="margin-top: var(--spacing-10)">{clients_grid(c)}</div>
  </div>
</section>
{cta_band(c)}"""
    c.ld.append(service_node(c, t("Odoo-implementatie", "Odoo implementation"), "Odoo ERP implementation",
                             t("Analyse, inrichting, Peppol e-facturatie, migratie, opleiding en support voor Odoo.",
                               "Analysis, set-up, Peppol e-invoicing, migration, training and support for Odoo.")))
    return layout(c, t("Odoo-partner: implementatie voor kmo's", "Odoo partner: implementation for SMEs"),
                  t("Waarom samenwerken met een Odoo-partner: implementatie op maat, Peppol e-facturatie, hosting, licenties en migratie vanuit Exact, Sage of SAP.",
                    "Why work with an Odoo partner: tailored implementation, Peppol e-invoicing, hosting, licences and migration from Exact, Sage or SAP."),
                  body)


def form_extra(c: "Ctx", kind: str) -> tuple[str, str]:
    """Attributes and hidden fields shared by the forms that the Azure Function accepts."""
    attrs = f' data-endpoint="{e(CONTACT_ENDPOINT)}"' if CONTACT_ENDPOINT else ""
    hidden = (f'<input type="hidden" name="form" value="{kind}"><input type="hidden" name="lang" value="{c.lang}">'
              f'<div class="hp" aria-hidden="true"><label for="{kind}-website2">{t("Laat dit veld leeg", "Leave this field empty")}</label>'
              f'<input id="{kind}-website2" name="website2" tabindex="-1" autocomplete="off"></div>')
    return attrs, hidden


def form_messages(c: "Ctx", mailto_note: str, mailto_status: str) -> str:
    sent = t("Bedankt, uw bericht is verstuurd. U krijgt zo snel mogelijk een antwoord.",
             "Thank you, your message has been sent. I'll get back to you as soon as possible.")
    note = (t("Uw bericht komt rechtstreeks bij mij toe, uw e-mailadres gebruik ik enkel om te antwoorden.",
              "Your message comes straight to me; I only use your e-mail address to reply.") if CONTACT_ENDPOINT else mailto_note)
    if note:
        note += f' <a href="{c.url("privacy")}">{t("Privacyverklaring", "Privacy statement")}</a>'

    return ((f'<p class="form-note">{note}</p>' if note else "")
            + f'<p class="form-error" role="alert" hidden></p>'
            f'<p class="form-status" role="status" data-sent="{e(sent)}" data-mailto-text="{e(mailto_status)}">{mailto_status}</p>')


def page_print(c: Ctx) -> str:
    colors = [
        ("Black", "#1A1A1A"), ("Jade White", "#F2F2EE"), ("Orange", "#FF6A13"), ("Red", "#C12E1F"),
        ("Blue", "#0A2989"), ("Bambu Green", "#00AE42"), ("Yellow", "#F4D41E"), ("Bright Green", "#BECF00"),
    ]
    swatches = "".join(f'<li><i style="--swatch:{hx}"></i>PLA Basic {n}</li>' for n, hx in colors)
    options = "".join(f'<option>PLA Basic {n}</option>' for n, _ in colors)
    steps = [
        (t("Upload uw model", "Upload your model"), t("Stuur me uw STL- of 3MF-bestand met de gewenste kleur.", "Send me your STL or 3MF file with the colour you want.")),
        (t("Offerte binnen 24 uur", "Quote within 24 hours"), t("U ontvangt een duidelijke prijs, verzending inbegrepen.", "You get a clear price, shipping included.")),
        (t("Printen", "Printing"), t("Op een Bambu Lab A1 in PLA, in één kleur, met een strakke afwerking.", "On a Bambu Lab A1 in PLA, single colour, with a clean finish.")),
        (t("Levering", "Delivery"), t("Ik verzend naar het adres van uw keuze.", "I ship to any address you choose.")),
    ]
    steps_html = "".join(f'<div class="step" data-reveal style="--reveal-delay:{i * 80}ms"><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(steps))
    pros = [
        t("Eenvoudig te printen met nauwkeurig resultaat", "Easy to print with accurate results"),
        t("Weinig kromtrekken (warping)", "Very little warping"),
        t("Grondstof is composteerbaar (industrieel)", "Raw material is compostable (industrially)"),
        t("Geen schadelijke dampen", "No harmful fumes"),
        t("Betaalbaar, met een mooie afwerking", "Affordable, with a nice finish"),
    ]
    cons = [
        t("Minder geschikt bij hoge temperaturen", "Less suited to high temperatures"),
        t("Minder geschikt voor zware mechanische belasting", "Less suited to heavy mechanical loads"),
    ]
    prefix = t("3D-printaanvraag: ", "3D print request: ")
    footer_note = t("(Vergeet niet uw STL- of 3MF-bestand als bijlage toe te voegen.)", "(Remember to attach your STL or 3MF file.)")
    intro = (t("Vul het formulier in en voeg uw STL- of 3MF-bestand toe. U krijgt binnen 24 uur een offerte.",
               "Fill in the form and attach your STL or 3MF file. You'll get a quote within 24 hours.") if CONTACT_ENDPOINT else
             t("Vul het formulier in. Bij verzenden opent uw e-mailprogramma met een ingevuld bericht: voeg daar uw STL- of 3MF-bestand als bijlage toe.",
               "Fill in the form. When you send it, your e-mail app opens with a pre-filled message: attach your STL or 3MF file there."))
    f_attrs, f_hidden = form_extra(c, "print")
    upload = (f'''<div class="field"><label for="p-files">{t("Bestanden", "Files")}</label><input class="input" id="p-files" name="files" type="file" multiple accept=".stl,.3mf,.step,.stp,.obj,.zip,.png,.jpg,.jpeg,.pdf"><small class="form-hint">{t("STL, 3MF, STEP, OBJ, ZIP, foto of PDF. Samen hoogstens 3 MB; grotere bestanden kan u daarna mailen.", "STL, 3MF, STEP, OBJ, ZIP, photo or PDF. Up to 3 MB in total; larger files can be e-mailed afterwards.")}</small></div>'''
              if CONTACT_ENDPOINT else "")
    body = f"""
{page_header(c, t("3D-printen", "3D printing"),
             t("Uw ontwerp, geprint en tot bij u geleverd", "Your design, printed and delivered to your door"),
             t("Upload een STL- of 3MF-bestand en ontvang binnen 24 uur een offerte. Verzending is altijd inbegrepen.",
               "Upload an STL or 3MF file and get a quote within 24 hours. Shipping is always included."))}

<section class="section section--muted" aria-labelledby="how-title">
  <div class="container">
    <div class="section-head"><span class="eyebrow">{t("Zo werkt het", "How it works")}</span><h2 id="how-title">{t("In vier stappen van bestand tot object", "From file to object in four steps")}</h2></div>
    <div class="steps">{steps_html}</div>
  </div>
</section>

<section class="section" aria-labelledby="material-title">
  <div class="container split">
    <div class="stack">
      <span class="eyebrow">{t("Materiaal", "Material")}</span>
      <h2 id="material-title">PLA</h2>
      <p class="text-secondary">{t("PLA (polymelkzuur) wordt gemaakt uit plantaardige grondstoffen zoals maïszetmeel. Het is het meest gebruikte filament voor 3D-printen, en dat heeft goede redenen.",
                                    "PLA (polylactic acid) is made from plant-based raw materials such as corn starch. It is the most widely used 3D-printing filament, for good reasons.")}</p>
      <h3 style="margin-top: var(--spacing-4)">{t("Beschikbare kleuren", "Available colours")}</h3>
      <ul class="swatches">{swatches}</ul>
    </div>
    <div class="grid" style="--min-child: 15rem">
      <div class="card"><h3>{t("Voordelen", "Strengths")}</h3><ul class="checklist">{"".join(f"<li>{icon('check-circle')}<span>{x}</span></li>" for x in pros)}</ul></div>
      <div class="card"><h3>{t("Beperkingen", "Limitations")}</h3><ul class="checklist checklist--muted">{"".join(f"<li>{icon('x-circle')}<span>{x}</span></li>" for x in cons)}</ul></div>
    </div>
  </div>
</section>

<section class="section section--muted" aria-labelledby="request-title" id="aanvraag">
  <div class="container split">
    <div class="stack">
      <span class="eyebrow">{t("Aanvraag", "Request")}</span>
      <h2 id="request-title">{t("Vraag uw offerte aan", "Request your quote")}</h2>
      <p class="text-secondary">{intro}</p>
      <ul class="checklist">
        <li>{icon('clock')}<span>{t("Offerte binnen 24 uur", "Quote within 24 hours")}</span></li>
        <li>{icon('truck')}<span>{t("Verzending inbegrepen", "Shipping included")}</span></li>
        <li>{icon('upload')}<span>{t("STL of 3MF", "STL or 3MF")}</span></li>
      </ul>
    </div>
    <div class="card form-card">
      <form class="form" data-mailto="{COMPANY['email']}" data-subject-prefix="{e(prefix)}" data-subject-field="subject" data-footer="{e(footer_note)}"{f_attrs}>
        {f_hidden}
        <fieldset class="field">
          <legend>{t("Ik bestel als", "I'm ordering as")}</legend>
          <div class="segmented">
            <label><input type="radio" name="customer" value="{t('Particulier', 'Private')}" checked>{t("Particulier", "Private")}</label>
            <label><input type="radio" name="customer" value="{t('Bedrijf', 'Business')}" data-business>{t("Bedrijf", "Business")}</label>
          </div>
        </fieldset>
        <div class="form-row">
          <div class="field"><label for="p-name">{t("Naam", "Name")} <span class="req">*</span></label><input class="input" id="p-name" name="name" autocomplete="name" required></div>
          <div class="field" data-business-only><label for="p-vat">{t("BTW-nummer", "VAT number")}</label><input class="input" id="p-vat" name="vat" placeholder="BE0123.456.789"></div>
        </div>
        <div class="form-row">
          <div class="field"><label for="p-email">E-mail <span class="req">*</span></label><input class="input" id="p-email" name="email" type="email" autocomplete="email" required></div>
          <div class="field"><label for="p-phone">{t("Telefoon", "Phone")}</label><input class="input" id="p-phone" name="phone" type="tel" autocomplete="tel"></div>
        </div>
        <div class="field"><label for="p-address">{t("Leveradres", "Delivery address")} <span class="req">*</span></label><input class="input" id="p-address" name="address" autocomplete="street-address" required></div>
        <div class="form-row">
          <div class="field"><label for="p-filament">Filament</label><select class="input" id="p-filament" name="filament"><option>PLA</option></select></div>
          <div class="field"><label for="p-color">{t("Kleur", "Colour")}</label><select class="input" id="p-color" name="color">{options}</select></div>
        </div>
        <div class="field"><label for="p-subject">{t("Onderwerp", "Subject")} <span class="req">*</span></label><input class="input" id="p-subject" name="subject" required placeholder="{t('bv. vervangonderdeel voor fietsdrager', 'e.g. replacement part for a bike rack')}"></div>
        <div class="field"><label for="p-notes">{t("Toelichting", "Notes")}</label><textarea class="input" id="p-notes" name="notes" placeholder="{t('Aantal stuks, afmetingen, deadline…', 'Quantity, dimensions, deadline…')}"></textarea></div>
        {upload}
        <div class="cluster"><button class="btn btn--primary" type="submit">{t("Aanvraag verzenden", "Send request")} {icon('arrow-right', 'arrow')}</button></div>
        {form_messages(c, "", t("Uw e-mailprogramma is geopend. Vergeet uw bestand niet toe te voegen.", "Your e-mail app has opened. Don't forget to attach your file."))}
      </form>
    </div>
  </div>
</section>
{cta_band(c)}"""
    c.ld.append(service_node(c, t("3D-printen op aanvraag", "3D printing on demand"), "3D printing",
                             t("PLA-prints op een Bambu Lab A1 op basis van uw STL- of 3MF-bestand, offerte binnen 24 uur.",
                               "PLA prints on a Bambu Lab A1 from your STL or 3MF file, quote within 24 hours.")))
    return layout(c, t("3D-printen op aanvraag in Wevelgem", "3D printing on demand in Belgium"),
                  t("Upload uw STL- of 3MF-bestand en ontvang binnen 24 uur een offerte. Geprint in PLA op een Bambu Lab A1, verzending inbegrepen.",
                    "Upload your STL or 3MF file and get a quote within 24 hours. Printed in PLA on a Bambu Lab A1, shipping included."),
                  body)


def page_faq(c: Ctx) -> str:
    groups = [
        ("odoo", t("Odoo & licenties", "Odoo & licences"), [
            ("offer", t("Wat houdt uw Odoo-aanbod in?", "What does your Odoo offering include?"),
             t("<p>Een analyse van uw processen, een Odoo-oplossing zonder onnodige complexiteit en één aanspreekpunt van analyse tot go-live en verdere optimalisatie.</p>",
               "<p>An analysis of your processes, an Odoo solution without unnecessary complexity, and one point of contact from analysis through go-live and further optimisation.</p>")),
            ("apps", t("Welke Odoo-apps implementeert u?", "Which Odoo apps do you implement?"),
             t("<p>De volledige suite: verkoop en CRM, boekhouding, voorraad, project en urenstaten, helpdesk, kassa, website en webshop, en meer. Ik activeer alleen wat u echt nodig heeft.</p>",
               "<p>The full suite: sales and CRM, accounting, inventory, projects and timesheets, helpdesk, point of sale, website and eCommerce, and more. I only activate what you actually need.</p>")),
            ("licence", t("Hoe werken de Odoo-licenties?", "How does Odoo licensing work?"),
             t("<ul><li><b>One App Free</b>: één app, onbeperkt aantal gebruikers, gratis.</li><li><b>Standard</b>: alle apps tegen een vaste prijs per gebruiker.</li><li><b>Custom</b>: alle apps, plus Odoo.sh, maatwerk en de externe API. Hosting op Odoo.sh wordt apart aangerekend.</li></ul><p>De implementatie is maatwerk. Neem contact op voor een actuele prijs.</p>",
               "<ul><li><b>One App Free</b>: one app, unlimited users, free.</li><li><b>Standard</b>: all apps for a fixed price per user.</li><li><b>Custom</b>: all apps, plus Odoo.sh, custom code and the external API. Odoo.sh hosting is billed separately.</li></ul><p>Implementation is tailored. Get in touch for a current price.</p>")),
            ("peppol", t("Is Odoo klaar voor de Belgische e-facturatieplicht (Peppol)?", "Is Odoo ready for Belgian mandatory e-invoicing (Peppol)?"),
             t("<p>Ja. Sinds 1 januari 2026 is B2B e-facturatie via Peppol verplicht in België. Odoo bevat een gratis ingebouwd Peppol-toegangspunt, en ik zet dat mee op bij de inrichting van uw boekhouding.</p>",
               "<p>Yes. Since 1 January 2026, B2B e-invoicing via Peppol is mandatory in Belgium. Odoo includes a free built-in Peppol access point, and I set it up as part of configuring your accounting.</p>")),
        ]),
        ("hosting", t("Hosting & data", "Hosting & data"), [
            ("where", t("Waar draait Odoo?", "Where does Odoo run?"),
             t("<ul><li><b>Odoo Online</b> (SaaS): volledig beheerd door Odoo.</li><li><b>Odoo.sh</b> (PaaS): beheerde hosting met eigen modules.</li><li><b>On-premise</b>: in uw eigen omgeving of cloud.</li></ul>",
               "<ul><li><b>Odoo Online</b> (SaaS): fully managed by Odoo.</li><li><b>Odoo.sh</b> (PaaS): managed hosting with custom modules.</li><li><b>On-premise</b>: in your own environment or cloud.</li></ul>")),
            ("gdpr", t("Hoe zit het met GDPR?", "What about GDPR?"),
             t("<p>Ik volg de GDPR-best practices. U blijft eigenaar van uw data en kan ze altijd exporteren. Ik help met dataminimalisatie, een verwerkersovereenkomst en hosting binnen de EU.</p>",
               "<p>I follow GDPR best practice. You remain the owner of your data and can always export it. I help with data minimisation, a data processing agreement and hosting inside the EU.</p>")),
            ("api", t("Kan Odoo koppelen met andere software?", "Can Odoo connect to other software?"),
             t("<p>Ja: betaalproviders, webshops, logistiek en BI-tools. De externe API is inbegrepen in het Custom-plan.</p>",
               "<p>Yes: payment providers, webshops, logistics and BI tools. The external API is included in the Custom plan.</p>")),
        ]),
        ("project", t("Implementatie & migratie", "Implementation & migration"), [
            ("method", t("Hoe verloopt een implementatie?", "How does an implementation work?"),
             t("<p>Ik volg de Odoo Implementation Methodology: analyse, inrichting in een sandbox, een gefaseerde go-live en opvolging.</p>",
               "<p>I follow the Odoo Implementation Methodology: analysis, set-up in a sandbox, a phased go-live and follow-up.</p>")),
            ("migrate", t("Kan u migreren vanuit Exact, Sage of SAP?", "Can you migrate from Exact, Sage or SAP?"),
             t("<p>Ja, ook vanuit SAP Business One. Dat gebeurt via dataprofilering en opschoning, mapping, pilots in een sandbox, een gefaseerde migratie en validatie.</p>",
               "<p>Yes, including SAP Business One. I use data profiling and cleaning, mapping, sandbox pilots, a phased migration and validation.</p>")),
        ]),
        ("support", t("Support", "Support"), [
            ("sla", t("Hoe werkt support na de go-live?", "How does support work after go-live?"),
             t("<p>Met een supportabonnement met SLA-afspraken: duidelijke reactie- en oplostijden, opgevolgd in Odoo Helpdesk met dashboards en waarschuwingen.</p>",
               "<p>Through a support subscription with SLA agreements: clear response and resolution times, tracked in Odoo Helpdesk with dashboards and alerts.</p>")),
        ]),
        ("monitoring", "Monitoring", [
            ("scom-versions", t("Met welke SCOM-versies werkt u?", "Which SCOM versions do you work with?"),
             t("<p>Met alle recente versies, van SCOM 2012 tot 2025. Ik migreer ook bestaande omgevingen naar SCOM 2022 of 2025.</p>",
               "<p>All recent versions, from SCOM 2012 to 2025. I also migrate existing environments to SCOM 2022 or 2025.</p>")),
            ("health-check", t("Wat kost een SCOM-healthcheck?", "What does a SCOM health check cost?"),
             t("<p>€ 1.950 excl. btw, vaste prijs, voor één management group met tot 500 agents. Het werk gebeurt volledig op afstand. U krijgt een rapport met bevindingen en prioriteiten, en een online bespreking ervan.</p>"
               "<p>De verbeteringen zelf zijn niet inbegrepen: die voer ik uit in regie, en het tarief geef ik mee wanneer er verbeteringen nodig zijn. Voor grotere omgevingen (meerdere management groups, gateways of meer dan 500 agents) start de prijs bij € 2.950, vast na een kort intakegesprek. Alle details staan op de <a href=\"../monitoring/#health-check\">monitoringpagina</a>.</p>",
               "<p>€ 1,950 excl. VAT, fixed price, for one management group with up to 500 agents. The work is done fully remotely. You get a report with findings and priorities, and an online walkthrough of it.</p>"
               "<p>The improvements themselves are not included: I carry those out on a time-and-materials basis, and give you the rate if improvements are needed. For larger environments (several management groups, gateways or more than 500 agents) the price starts at € 2,950, fixed after a short intake call. All details are on the <a href=\"../monitoring/#health-check\">monitoring page</a>.</p>")),
            ("vmware-mp", t("Hoe test ik het VMware-management pack?", "How do I try the VMware management pack?"),
             t("<p>Download de laatste release op GitHub, importeer de management packs en vraag een gratis proeflicentie van 30 dagen aan. Alle info staat op de <a href=\"../vmware-scom-management-pack/\">pagina van het management pack</a>.</p>",
               "<p>Download the latest release on GitHub, import the management packs and request a free 30-day trial licence. Everything is on the <a href=\"../vmware-scom-management-pack/\">management pack page</a>.</p>")),
            ("custom-mp", t("Kan u een management pack op maat bouwen?", "Can you build a custom management pack?"),
             t("<p>Ja, voor een applicatie, appliance of dienst zonder management pack, of met een pack dat vooral ruis geeft. Na een intake bouw ik het in Visual Studio, test ik het in uw omgeving en draag ik het over met documentatie van de monitors, drempels en overrides.</p>"
               "<p>Onderhoud per jaar is optioneel: aanpassingen bij nieuwe versies van de applicatie of van SCOM, bijsturing van drempels, nieuwe versies en support via e-mail. Stopt u met onderhoud, dan blijft het management pack werken met de laatste versie die u kreeg. Blijkt het ook nuttig voor andere organisaties, dan mag ik het hergebruiken, zonder gegevens of namen uit uw omgeving. De prijs volgt na de intake. Meer op de <a href=\"../monitoring/#maatwerk\">monitoringpagina</a>.</p>",
               "<p>Yes, for an application, appliance or service without a management pack, or with one that mostly produces noise. After an intake I build it in Visual Studio, test it in your environment and hand it over with documentation of the monitors, thresholds and overrides.</p>"
               "<p>Yearly maintenance is optional: changes for new versions of the application or of SCOM, threshold tuning, new versions and support by e-mail. If you stop maintenance, the management pack keeps working with the last version you received. If it turns out to be useful for other organisations too, I may reuse it, without any data or names from your environment. The price follows after the intake. More on the <a href=\"../monitoring/#maatwerk\">monitoring page</a>.</p>")),
        ]),
        ("sccm", t("Endpointbeheer", "Endpoint management"), [
            ("sccm-intune", t("Configuration Manager (SCCM) of Intune: wat hebben we nodig?", "Configuration Manager (SCCM) or Intune: which do we need?"),
             t("<p>Dat hangt af van uw omgeving. Configuration Manager is sterk on-premises: uitrol van Windows over het netwerk, servers, en toestellen zonder vaste internetverbinding, zoals kassa's. Intune beheert toestellen vanuit de cloud, ook buiten het bedrijfsnetwerk. Met co-management combineert u beide. In een kort gesprek bekijken we samen wat bij u past.</p>",
               "<p>It depends on your environment. Configuration Manager is strong on-premises: deploying Windows over the network, servers, and devices without a permanent internet connection, such as tills. Intune manages devices from the cloud, also outside the company network. Co-management combines both. A short conversation shows what fits you.</p>")),
            ("windows-11", t("Moeten we nog naar Windows 11?", "Do we still need to move to Windows 11?"),
             t("<p>Ja: Windows 10 krijgt sinds 14 oktober 2025 geen gratis beveiligingsupdates meer. Ik breng in kaart welke toestellen klaar zijn, test met een pilotgroep en rol in golven uit.</p>",
               "<p>Yes: since 14 October 2025, Windows 10 no longer gets free security updates. I map which devices are ready, test with a pilot group and roll out in waves.</p>")),
            ("pos", t("Kan u ook kassasystemen beheren?", "Can you manage point-of-sale systems too?"),
             t("<p>Ja. Kassa's en andere speciale toestellen krijgen hun eigen Windows-installatie en updateflow, met onderhoudsvensters buiten de openingsuren. Meer op de <a href=\"../sccm-intune/\">pagina over endpointbeheer</a>.</p>",
               "<p>Yes. Tills and other special devices get their own Windows build and update flow, with maintenance windows outside opening hours. More on the <a href=\"../sccm-intune/\">endpoint management page</a>.</p>")),
        ]),
        ("print", t("3D-printen", "3D printing"), [
            ("files", t("Welke bestanden kan ik aanleveren?", "Which files can I send?"),
             t("<p>STL- of 3MF-bestanden. U ontvangt binnen 24 uur een offerte, verzending inbegrepen.</p>",
               "<p>STL or 3MF files. You'll get a quote within 24 hours, shipping included.</p>")),
            ("material", t("In welk materiaal print u?", "Which material do you print in?"),
             t("<p>In PLA, één kleur per model, op een Bambu Lab A1. PLA is minder geschikt voor hoge temperaturen of zware mechanische belasting.</p>",
               "<p>In PLA, one colour per model, on a Bambu Lab A1. PLA is less suited to high temperatures or heavy mechanical loads.</p>")),
        ]),
    ]
    out = []
    for gid, gtitle, items in groups:
        det = "".join(
            f'<details id="{qid}"><summary>{q}<span class="chev">{icon("chevron-down")}</span></summary><div class="answer">{a}</div></details>'
            for qid, q, a in items
        )
        out.append(f'<div class="faq-group" id="{gid}"><h2>{gtitle}</h2><div class="faq">{det}</div></div>')
    body = f"""
{page_header(c, "FAQ", t("Veelgestelde vragen", "Frequently asked questions"),
             t("Staat uw vraag er niet tussen? Stuur me gerust een bericht.", "Can't find your question? Just send me a message."))}
<section class="section" style="padding-top: 0">
  <div class="container split">
    <div class="stack">
      <p class="text-secondary">{t("Onderwerpen", "Topics")}</p>
      <ul class="checklist checklist--muted">{"".join(f'<li>{icon("arrow-right")}<a href="#{gid}">{gt}</a></li>' for gid, gt, _ in groups)}</ul>
    </div>
    <div>{"".join(out)}</div>
  </div>
</section>
<script>if(location.hash){{var d=document.querySelector(location.hash);if(d&&d.tagName==="DETAILS")d.open=true}}</script>
{cta_band(c)}"""
    plain = lambda h: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()
    c.faq = [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}}
             for _, _, items in groups for _, q, a in items]
    return layout(c, t("Veelgestelde vragen over Odoo, SCOM en SCCM", "FAQ: Odoo, SCOM and SCCM"),
                  t("Antwoorden over Odoo-licenties, Peppol-e-facturatie, hosting en GDPR, support, SCOM-monitoring en healthchecks, SCCM en Intune, en 3D-printen.",
                    "Answers about Odoo licences, Peppol e-invoicing, hosting and GDPR, support, SCOM monitoring and health checks, SCCM and Intune, and 3D printing."),
                  body)


def page_about(c: Ctx) -> str:
    facts = [
        (t("Rol", "Role"), t("Zaakvoerder & consultant", "Managing director & consultant")),
        (t("Ervaring", "Experience"), t("Meer dan 15 jaar in het Microsoft-ecosysteem", "More than 15 years in the Microsoft ecosystem")),
        (t("Specialisatie", "Specialism"), t("SCOM, SCCM, Intune en Odoo", "SCOM, SCCM, Intune and Odoo")),
        (t("Certificaten", "Certifications"), "MCSE Cloud Platform & Infrastructure, ITIL v3"),
        (t("Regio", "Region"), t("Wevelgem · heel België", "Wevelgem · all of Belgium")),
        (t("Talen", "Languages"), t("Nederlands, Engels, Frans", "Dutch, English, French")),
    ]
    facts_html = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in facts)
    focus = [
        (t("Eén aanspreekpunt", "One point of contact"),
         t("U spreekt rechtstreeks met mij. Wie het advies geeft, voert het ook uit en kent uw omgeving.",
           "You talk directly to me. The person who gives the advice also carries it out and knows your environment.")),
        (t("Eerst analyseren, dan bouwen", "Analyse first, then build"),
         t("Ik begin bij wat er vandaag staat: uw omgeving of uw processen. Pas daarna kiezen we samen de aanpak.",
           "I start from what is there today: your environment or your processes. Only then do we choose the approach together.")),
        (t("Overdraagbaar werk", "Work you can take over"),
         t("Ik documenteer wat ik bouw en draag het over aan uw team, zodat u er zelf mee verder kan.",
           "I document what I build and hand it over to your team, so you can carry on with it yourself.")),
    ]
    focus_html = "".join(f'<div class="row"><h3>{a}</h3><p>{b}</p><span></span></div>' for a, b in focus)
    body = f"""
{page_header(c, t("Over mij", "About"),
             t("Zelfstandig IT-consultant in Wevelgem", "Independent IT consultant in Belgium"),
             t("Ik ben Bert Pinoy, zaakvoerder van BP IT Consulting. Ik bouw, beheer en migreer Microsoft-omgevingen met SCOM, SCCM en Intune, en ik richt Odoo in voor kmo's.",
               "I'm Bert Pinoy, managing director of BP IT Consulting. I build, manage and migrate Microsoft environments with SCOM, SCCM and Intune, and I set up Odoo for SMEs."))}
<section class="section" style="padding-top: 0">
  <div class="container split">
    <aside class="profile">
      <figure class="portrait"><img src="{c.asset('img/bert.webp')}" alt="{t('Portret van Bert Pinoy', 'Portrait of Bert Pinoy')}" width="200" height="200" data-lightbox></figure>
      <div class="profile-id"><h2 style="font-size: var(--font-size-xl)">Bert Pinoy</h2><p class="text-secondary">{t("Zaakvoerder en consultant", "Managing director and consultant")}</p></div>
      <div class="cluster profile-actions" style="--cluster-gap: var(--spacing-2)">
        <a class="btn btn--primary btn--sm" href="{c.asset(t('docs/cv-bert-pinoy-nl.pdf', 'docs/cv-bert-pinoy.pdf'))}" download="CV Bert Pinoy.pdf" type="application/pdf" title="{t('CV als PDF', 'CV as PDF')}">{icon('download')} {t("Download CV", "Download CV")}</a>
        <a class="btn btn--secondary btn--sm" href="{COMPANY['linkedin']}" target="_blank" rel="noopener me" aria-label="{t('Mijn LinkedIn-profiel', 'My LinkedIn profile')}">{icon('linkedin')} LinkedIn</a>
      </div>
      <dl class="facts">{facts_html}</dl>
      <a class="partner-badge-link" href="https://www.odoo.com/" target="_blank" rel="noopener"><img class="partner-badge" src="{c.asset('img/odoo-learning-partner.svg')}" alt="{t('Odoo Learning Partner, naar odoo.com', 'Odoo Learning Partner, go to odoo.com')}" width="176" height="88"></a>
    </aside>
    <div class="stack" style="--stack-gap: var(--spacing-12)">
      <div class="prose">
        <p class="lead">{t("Al meer dan 15 jaar werk ik met Microsoft System Center.",
                           "I have been working with Microsoft System Center for more than 15 years.")}</p>
        <p>{t("Van 2010 tot 2019 bouwde ik bij RealDolmen SCCM- en SCOM-omgevingen, met nazorg en derdelijnssupport, voor omgevingen tot meer dan 2.000 endpoints en 500 servers. Sinds 2019 doe ik dat als zelfstandige: migraties naar SCOM 2022 en 2025, management packs op maat, SquaredUp-dashboards en SCCM-omgevingen.",
              "From 2010 to 2019 I built SCCM and SCOM environments at RealDolmen, with aftercare and third-line support, for environments of more than 2,000 endpoints and 500 servers. Since 2019 I have done so independently: migrations to SCOM 2022 and 2025, custom management packs, SquaredUp dashboards and SCCM environments.")}</p>
        <p>{t("Daarnaast ben ik officiële Odoo Learning Partner. Voor kmo's richt ik Odoo in, van verkoop en boekhouding met Peppol-e-facturatie tot voorraad en projecten. Omdat ik ook de infrastructuur ken, kijk ik verder dan de software alleen.",
              "I am also an official Odoo Learning Partner. For SMEs I set up Odoo, from sales and accounting with Peppol e-invoicing to inventory and projects. Because I also know the infrastructure, I look beyond the software alone.")}</p>
      </div>
      <div class="stack">
        <h2>{t("Hoe ik werk", "How I work")}</h2>
        <div class="rows">{focus_html}</div>
      </div>
      <div class="stack" style="--stack-gap: var(--spacing-4)">
        <h2>{t("Naast het werk", "Outside work")}</h2>
        <p class="text-secondary">{t("Ook in mijn vrije tijd bouw ik graag: eigen apps en extensies rond voetbal, triatlon en fietsen. Ze staan allemaal online en zijn te proberen.",
                                     "In my spare time I like to build too: apps and extensions of my own around football, triathlon and cycling. They are all online and ready to try.")}</p>
        {page_projects.teaser_cards(c)}
        <p><a href="{c.url('projects')}">{t("Meer over mijn eigen projecten", "More about my side projects")}</a></p>
      </div>
      <div class="callout callout--accent">
        <span class="icon-tile">{icon('target')}</span>
        <p>{t("Een vraag over uw Microsoft-omgeving of een Odoo-project? Vertel me waar het knelt.",
                                                        "A question about your Microsoft environment or an Odoo project? Tell me where things get stuck.")}</p>
        <a class="btn btn--primary" href="{c.url('contact')}">{t("Neem contact op", "Get in touch")}</a>
      </div>
    </div>
  </div>
</section>"""
    return layout(c, t("Over mij: Bert Pinoy", "About: Bert Pinoy"),
                  t("Bert Pinoy, zaakvoerder van BP IT Consulting: meer dan 15 jaar ervaring met System Center (SCOM, SCCM), Windows Server en Odoo. Gevestigd in Wevelgem.",
                    "Bert Pinoy, managing director of BP IT Consulting: more than 15 years of experience with System Center (SCOM, SCCM), Windows Server and Odoo. Based in Belgium."),
                  body)


def page_contact(c: Ctx) -> str:
    prefix = t("Contact via website: ", "Website enquiry: ")
    f_attrs, f_hidden = form_extra(c, "contact")
    body = f"""
{page_header(c, "Contact", t("Laten we kennismaken", "Let's get acquainted"),
             t("Een project, een vraag of een offerte? Vul het formulier in of bel me rechtstreeks. U krijgt zo snel mogelijk een antwoord.",
               "A project, a question or a quote? Fill in the form or call me directly. You'll get a reply as soon as possible."))}
<section class="section" style="padding-top: 0">
  <div class="container split">
    <div class="stack" style="--stack-gap: var(--spacing-8)">
      <ul class="contact-list">
        <li><span class="app-icon">{icon('mail')}</span><span><small>E-mail</small><a href="mailto:{COMPANY['email']}">{COMPANY['email']}</a></span></li>
        <li><span class="app-icon">{icon('phone')}</span><span><small>{t("Telefoon", "Phone")}</small><a href="tel:{COMPANY['phone_raw']}">{COMPANY['phone']}</a></span></li>
        <li><span class="app-icon">{icon('map-pin')}</span><span><small>{t("Adres", "Address")}</small><a href="{COMPANY['maps']}" target="_blank" rel="noopener">{COMPANY['street']}, {COMPANY['postal']} {COMPANY['city']}</a></span></li>
        <li><span class="app-icon">{icon('building')}</span><span><small>{t("BTW-nummer", "VAT number")}</small><span class="value">{COMPANY['vat']}</span></span></li>
      </ul>
      <div class="card book-card">
        <span class="icon-tile">{icon('calendar')}</span>
        <div class="stack" style="--stack-gap: var(--spacing-3)">
          <h2 style="font-size: var(--font-size-lg)">{t("Liever meteen een moment vastleggen?", "Rather book a time right away?")}</h2>
          <p>{t("Kies zelf een vrij moment in mijn agenda voor een vrijblijvende kennismaking van 30 minuten.",
                "Pick a free slot in my calendar for a no-obligation 30-minute introductory call.")}</p>
          <div>{book_button("intro", t("Plan een kennismaking", "Book an introductory call"), "btn--primary")}</div>
        </div>
      </div>
      <div class="stack">
        <h2 style="font-size: var(--font-size-lg)">{t("Wat u kan verwachten", "What to expect")}</h2>
        <ul class="checklist">
          <li>{icon('check-circle')}<span>{t("Een persoonlijk antwoord, geen standaardmail", "A personal reply, not a canned e-mail")}</span></li>
          <li>{icon('check-circle')}<span>{t("Een vrijblijvend kennismakingsgesprek", "A no-obligation introductory conversation")}</span></li>
          <li>{icon('check-circle')}<span>{t("Concreet advies over de volgende stap", "Concrete advice on the next step")}</span></li>
        </ul>
      </div>
    </div>
    <div class="card form-card">
      <form class="form" data-mailto="{COMPANY['email']}" data-subject-prefix="{e(prefix)}" data-subject-field="subject"{f_attrs}>
        {f_hidden}
        <div class="form-row">
          <div class="field"><label for="c-name">{t("Naam", "Name")} <span class="req">*</span></label><input class="input" id="c-name" name="name" autocomplete="name" required></div>
          <div class="field"><label for="c-company">{t("Bedrijf", "Company")}</label><input class="input" id="c-company" name="company" autocomplete="organization"></div>
        </div>
        <div class="form-row">
          <div class="field"><label for="c-email">E-mail <span class="req">*</span></label><input class="input" id="c-email" name="email" type="email" autocomplete="email" required></div>
          <div class="field"><label for="c-phone">{t("Telefoonnummer", "Phone number")}</label><input class="input" id="c-phone" name="phone" type="tel" autocomplete="tel"></div>
        </div>
        <div class="field"><label for="c-subject">{t("Onderwerp", "Subject")} <span class="req">*</span></label><input class="input" id="c-subject" name="subject" required></div>
        <div class="field"><label for="c-question">{t("Uw vraag", "Your question")} <span class="req">*</span></label><textarea class="input" id="c-question" name="question" required></textarea></div>
        <div class="cluster"><button class="btn btn--primary" type="submit">{t("Verzenden", "Send")} {icon('arrow-right', 'arrow')}</button></div>
        {form_messages(c, t("Bij verzenden opent uw e-mailprogramma met een ingevuld bericht.", "Sending opens your e-mail app with a pre-filled message."),
                       t("Uw e-mailprogramma is geopend. Verstuur het bericht daar.", "Your e-mail app has opened. Send the message from there."))}
      </form>
    </div>
  </div>
</section>"""
    return layout(c, t("Contact en offerte", "Contact and quotes"),
                  t("Vraag een offerte of stel uw vraag over Odoo, SCOM of SCCM. BP IT Consulting, Menenstraat 413, 8560 Wevelgem. Bel +32 491 62 12 66 of mail me.",
                    "Ask for a quote or a question about Odoo, SCOM or SCCM. BP IT Consulting, Menenstraat 413, 8560 Wevelgem, Belgium. Call +32 491 62 12 66 or email me."),
                  body)


# Old Odoo URLs (from the old sitemap) → (page key, anchor). Generated for "/" and "/en/".
OLD_URLS = {
    "home": ("home", ""),
    "portfolio": ("odoo", ""),
    "about-us": ("about", ""),
    "aboutus": ("about", ""),
    "contactus-thank-you": ("contact", ""),
    "cv": ("about", ""),
    "contactus": ("contact", ""),
    "appointment": ("contact", ""),
    "calendar": ("contact", ""),
    "helpdesk": ("contact", ""),
    "helpdesk/klantenservice-1": ("contact", ""),
    "helpdesk/klantenservice-1/knowledgebase": ("faq", ""),
    "3d-printing": ("print", ""),
    "terms": ("terms", ""),
    "website/info": ("home", ""),
    "shop": ("home", ""),
}

# Fallback for any other old URL, by prefix (checked in the 404 page).
OLD_PREFIXES = [("blog", "blog"), ("shop", "home"), ("helpdesk", "contact"),
                ("appointment", "contact"), ("calendar", "contact"), ("web", "home")]


def redirect_page(old: str, lang: str, key: str, anchor: str) -> str:
    """A tiny page that forwards an old Odoo URL to its new home (meta refresh + JS)."""
    depth = (old.count("/") + 1) + (1 if lang == "en" else 0)
    target_rel = "../" * depth + PAGES[key][0 if lang == "nl" else 1] + (f"#{anchor}" if anchor else "")
    target_abs = f"{SITE_URL}/{PAGES[key][0 if lang == 'nl' else 1]}"
    label = "Deze pagina is verhuisd" if lang == "nl" else "This page has moved"
    return f"""<!DOCTYPE html>
<html lang="{'nl-BE' if lang == 'nl' else 'en'}">
<head>
<meta charset="utf-8">
<title>{label} · BP IT Consulting</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{target_abs}">
<meta http-equiv="refresh" content="0; url={target_rel}">
<script>location.replace({json.dumps(target_rel)} + location.search)</script>
</head>
<body><p>{label}: <a href="{target_rel}">{target_abs}</a></p></body>
</html>
"""


def page_404(c: Ctx) -> str:
    # Served from any depth by GitHub Pages, so use absolute paths from the site root.
    # BASE_PATH is "/website/" on github.io and "/" on a custom domain (set by CI).
    c.prefix = BASE_PATH
    body = f"""
<section class="page-header" style="padding-block: var(--space-section)">
  <div class="container">
    <span class="eyebrow">404</span>
    <h1>{t("Deze pagina bestaat niet (meer)", "This page doesn't exist (anymore)")}</h1>
    <p class="lead">{t("Misschien is ze verhuisd bij de vernieuwing van de website.", "It may have moved when the website was redesigned.")}</p>
    <div class="cluster">
      <a class="btn btn--primary" href="{BASE_PATH}">{t("Naar de startpagina", "Go to the homepage")}</a>
      <a class="btn btn--secondary" href="{BASE_PATH}en/">English</a>
    </div>
  </div>
</section>"""
    targets = {key: [PAGES[key][0], PAGES[key][1]] for _, key in OLD_PREFIXES}
    script = f"""<script>(function(){{
  var base={json.dumps(BASE_PATH)}, p=location.pathname;
  if(p.indexOf(base)!==0)return; p=p.slice(base.length);
  var en=p.indexOf("en/")===0; if(en)p=p.slice(3);
  var rules={json.dumps(OLD_PREFIXES)}, t={json.dumps(targets)};
  for(var i=0;i<rules.length;i++){{var r=rules[i][0];
    if(p===r||p.indexOf(r+"/")===0||p.indexOf(r+"-")===0){{location.replace(base+t[rules[i][1]][en?1:0]);return;}}}}
}})();</script>"""
    return layout(c, t("Pagina niet gevonden", "Page not found"), t("Pagina niet gevonden", "Page not found"), script + body)


import page_blog  # noqa: E402
import page_monitoring  # noqa: E402
import page_sccm  # noqa: E402
import page_privacy  # noqa: E402
import page_terms  # noqa: E402
import page_vmware  # noqa: E402
import page_veeam  # noqa: E402
import page_cisco  # noqa: E402
import page_projects  # noqa: E402
import page_cases  # noqa: E402

page_monitoring.b = page_sccm.b = page_privacy.b = page_terms.b = page_blog.b = page_vmware.b = page_veeam.b = page_cisco.b = page_projects.b = page_cases.b = sys.modules[__name__]
BLOG_RENDERERS = page_blog.register(PAGES)

RENDERERS = {
    "home": page_home,
    "odoo": page_odoo,
    "monitoring": page_monitoring.page_monitoring,
    "sccm": page_sccm.page_sccm,
    "vmware": page_vmware.page_vmware,
    "veeam": page_veeam.page_veeam,
    "cisco": page_cisco.page_cisco,
    "projects": page_projects.page_projects,
    "print": page_print,
    "faq": page_faq,
    "about": page_about,
    "contact": page_contact,
    "privacy": page_privacy.page_privacy,
    "terms": page_terms.page_terms,
    **BLOG_RENDERERS,
}


LASTMOD_FILE = ROOT / "tools" / "sitemap_lastmod.json"


def main_fingerprint(page: str) -> str:
    """Hash of a page's <main> content, without the asset version strings: header and footer
    changes or a new CSS file do not count as a change of the page itself."""
    m = re.search(r'<main id="main">(.*)</main>', page, re.S)
    body = re.sub(r"\?v=[0-9a-f]{10}", "", m.group(1) if m else page)
    return hashlib.sha256(body.encode("utf-8")).hexdigest()[:16]


def write(rel: str, content: str) -> None:
    out = ROOT / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(content, encoding="utf-8")
    print(f"  wrote {rel}")


def main() -> None:
    global LANG
    urls, prints = [], {}
    for lang in ("nl", "en"):
        LANG = lang
        for key, render in RENDERERS.items():
            c = Ctx(key, lang)
            page = render(c)
            write(f"{c.path}index.html", page)
            if c.canonical_lang in (None, lang):  # only canonical URLs in the sitemap
                urls.append((c.abs_url(key, lang), c.canonical_lang is None and key, lang))
                prints[urls[-1][0]] = main_fingerprint(page)
    LANG = "nl"
    write("404.html", page_404(Ctx("404", "nl")))

    # Redirects from the old Odoo website, without overwriting a real page.
    real = {v for pair in PAGES.values() for v in pair}
    for old, (key, anchor) in OLD_URLS.items():
        for lang in ("nl", "en"):
            rel = (f"en/{old}/" if lang == "en" else f"{old}/")
            if rel in real:
                continue
            write(f"{rel}index.html", redirect_page(old, lang, key, anchor))

    # lastmod: the date the <main> content of a page last changed. tools/sitemap_lastmod.json keeps
    # the fingerprint and date per URL; commit it with the build so CI produces the same dates.
    old = json.loads(LASTMOD_FILE.read_text(encoding="utf-8")) if LASTMOD_FILE.exists() else {}
    today = _dt.date.today().isoformat()
    lastmod = {u: (old[u] if u in old and old[u]["hash"] == h else {"hash": h, "date": today}) for u, h in prints.items()}
    if lastmod != old:
        LASTMOD_FILE.write_text(json.dumps(lastmod, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

    def entry(u: str, key, lang: str) -> str:
        alts = ""
        if key:  # page exists in both languages: list the hreflang set (Google's sitemap method)
            nl, en = SITE_URL + "/" + PAGES[key][0], SITE_URL + "/" + PAGES[key][1]
            alts = (f'<xhtml:link rel="alternate" hreflang="nl-BE" href="{nl}"/>'
                    f'<xhtml:link rel="alternate" hreflang="en" href="{en}"/>'
                    f'<xhtml:link rel="alternate" hreflang="x-default" href="{nl}"/>')
        return f"<url><loc>{u}</loc><lastmod>{lastmod[u]['date']}</lastmod>{alts}</url>\n"
    sitemap = "".join(entry(*u) for u in urls)
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                         f'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{sitemap}</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")


if __name__ == "__main__":
    main()
