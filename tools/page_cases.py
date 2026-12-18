"""Case studies: anonymised assignments (challenge, approach, technology, result)."""
from __future__ import annotations

from icons import icon

b = None  # set by build.py to the running build module (shared LANG state)


def cases(c) -> list[dict]:
    t = b.t
    return [
        {
            "key": "scom-migratie",
            "icon": "server",
            "sector": t("Internationale industriële groep", "International industrial group"),
            "title": t("Van SCOM 2019 naar SCOM 2025, zonder blinde vlekken", "From SCOM 2019 to SCOM 2025, without blind spots"),
            "challenge": t("De verouderde SCOM-omgeving moest vervangen worden, zonder dat de monitoring ook maar even wegviel.",
                           "The ageing SCOM environment had to be replaced without the monitoring dropping out even for a moment."),
            "approach": t("Ik bouwde een nieuwe omgeving naast de oude en zette de agents gefaseerd over. De voortgang volgde ik op met een tool die ik zelf schreef.",
                          "I built a new environment next to the old one and moved the agents over in phases, tracking progress with a tool I wrote myself."),
            "tech": ["SCOM 2025", "SQL Server 2019", "SquaredUp"],
            "results": [
                t("Minder onnodige alerts. Wat overblijft, vraagt om actie.", "Fewer unnecessary alerts. What remains needs action."),
                t("Betere opvolging van de gezondheid van de omgeving", "Better follow-up of the environment's health"),
            ],
            "link": (c.url("blog:scom-2019-naar-scom-2025-migratie-10"), t("Lees hoe de migratie verliep", "Read how the migration went")),
        },
        {
            "key": "vmware",
            "icon": "cloud",
            "sector": t("Retailketen", "Retail chain"),
            "title": t("VMware vSphere in SCOM, zonder agents", "VMware vSphere in SCOM, without agents"),
            "challenge": t("Problemen in vCenter, de ESXi-hosts en de datastores bleven onzichtbaar in SCOM.",
                           "Problems in vCenter, the ESXi hosts and the datastores stayed invisible in SCOM."),
            "approach": t("Ik ontwikkelde een eigen management pack dat vCenter elke vijf minuten uitleest. Daarvoor zijn geen agents nodig en volstaan leesrechten.",
                          "I developed my own management pack that reads vCenter every five minutes. It needs no agents, and read-only rights are enough."),
            "tech": ["SCOM", t("vCenter-API's", "vCenter APIs")],
            "results": [
                t("47 monitors en 35 prestatietellers voor de hele virtuele omgeving", "47 monitors and 35 performance counters for the whole virtual environment"),
                t("vCenter-alarmen worden SCOM-alerts die vanzelf sluiten", "vCenter alarms become SCOM alerts that close by themselves"),
            ],
            "link": (c.url("vmware"), t("Meer over het management pack", "More about the management pack")),
        },
        {
            "key": "dp-dashboard",
            "icon": "monitor",
            "sector": t("Landelijke organisatie", "Nationwide organisation"),
            "title": t("Eén overzicht van alle SCCM-distributiepunten", "One overview of all SCCM distribution points"),
            "challenge": t("Om een probleem met een distributiepunt te vinden, moest het IT-team door duizenden statusberichten zoeken.",
                           "To find a problem with a distribution point, the IT team had to dig through thousands of status messages."),
            "approach": t("Ik schreef een PowerShell-toepassing die per distributiepunt toont wat mislukt is en wat hersteld moet worden.",
                          "I wrote a PowerShell application that shows per distribution point what failed and what needs fixing."),
            "tech": ["SCCM", "PowerShell"],
            "results": [
                t("Problemen per distributiepunt in één oogopslag", "Problems per distribution point at a glance"),
                t("Minder problemen bij de installatie van updates", "Fewer problems when installing updates"),
            ],
            "link": None,
        },
        {
            "key": "patch-dashboards",
            "icon": "shield",
            "sector": t("Meerdere klanten", "Several clients"),
            "title": t("Patch-compliance in één oogopslag", "Patch compliance at a glance"),
            "challenge": t("Na een kritieke update meteen weten welke servers al gepatcht zijn, en welke nog niet.",
                           "Know right after a critical update which servers are already patched, and which are not."),
            "approach": t("Ik bouwde SquaredUp-dashboards op de SCCM-database, met per groep servers een donut en de niet-compliant servers bovenaan. Waar geen SquaredUp is, maak ik SSRS-rapporten.",
                          "I built SquaredUp dashboards on the SCCM database, with a donut per group of servers and the non-compliant servers at the top. Where there is no SquaredUp, I build SSRS reports."),
            "tech": ["SCCM", "SquaredUp", "SSRS"],
            "results": [
                t("Servers die nog updates missen of op een herstart wachten, springen er meteen uit", "Servers still missing updates or waiting for a restart stand out immediately"),
                t("Ook bruikbaar bij de gewone maandelijkse patchronde", "Just as useful in the regular monthly patch round"),
            ],
            "link": (c.url("blog:iis-lekken-december-patchcompliance-squaredup-12"), t("Lees meer over de dashboards", "Read more about the dashboards")),
        },
    ]


def case_card(c, k: dict) -> str:
    t = b.t
    tech = "".join(f'<span class="tag">{x}</span>' for x in k["tech"])
    res = "".join(f"<li>{icon('check-circle')}<span>{x}</span></li>" for x in k["results"])
    link = ""
    if k["link"]:
        href, label = k["link"]
        link = f'<a class="case-link" href="{href}">{label} {icon("arrow-right")}</a>'
    return f"""
      <article class="card case" id="case-{k['key']}" data-reveal>
        <div class="case-head"><span class="icon-tile">{icon(k['icon'])}</span><span class="case-sector">{k['sector']}</span></div>
        <h3>{k['title']}</h3>
        <div class="case-tech">{tech}</div>
        <dl class="case-body">
          <div><dt>{t("Uitdaging", "Challenge")}</dt><dd>{k['challenge']}</dd></div>
          <div><dt>{t("Aanpak", "Approach")}</dt><dd>{k['approach']}</dd></div>
          <div class="case-result"><dt>{t("Resultaat", "Result")}</dt><dd><ul class="checklist">{res}</ul></dd></div>
        </dl>
        {link}
      </article>"""


def home_block(c, keys: list[str] | None = None, muted: bool = False) -> str:
    t = b.t
    items = [k for k in cases(c) if keys is None or k["key"] in keys]
    cards = "".join(case_card(c, k) for k in items)
    cls = "section section--muted" if muted else "section"
    more_cls, more_btn = "", ""
    if len(items) > 2:  # on phones: show two cases, the rest behind a button (desktop shows all)
        more_cls = " cases--teaser"
        more_btn = (f'\n    <div class="cases-more"><button class="btn btn--secondary" type="button" data-cases-more aria-controls="cases-list" aria-expanded="false">'
                    f'{t(f"Bekijk nog {len(items) - 2} opdrachten", f"See {len(items) - 2} more assignments")}</button></div>')
    return f"""
<section class="{cls}" id="cases" aria-labelledby="cases-title">
  <div class="container stack" style="--stack-gap: var(--spacing-8)">
    <div class="section-head">
      <span class="eyebrow">{t("Praktijkcases", "Case studies")}</span>
      <h2 id="cases-title">{t("Recente opdrachten", "Recent assignments")}</h2>
      <p class="lead">{t("Een selectie van mijn recente opdrachten: van complexe migraties tot gerichte verbeteringen. Klantnamen laat ik weg, de aanpak en het resultaat niet.",
                         "A selection of my recent assignments: from complex migrations to targeted improvements. I leave out client names, not the approach and the result.")}</p>
    </div>
    <div class="cases{more_cls}" id="cases-list">{cards}</div>{more_btn}
    <div class="callout callout--accent mini-cta" data-reveal>
      <span class="icon-tile">{icon('calendar')}</span>
      <div><h3>{t("Een IT-uitdaging?", "An IT challenge?")}</h3><p>{t("Bespreek ze rechtstreeks met mij.", "Discuss it directly with me.")}</p></div>
      <a class="btn btn--primary" href="{b.e(b.BOOKINGS['intro'])}" target="_blank" rel="noopener">{t("Plan een kennismaking", "Book an introductory call")} {icon('arrow-right', 'arrow')}</a>
    </div>
  </div>
</section>"""
