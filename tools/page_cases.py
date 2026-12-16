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
            "title": t("Van SCOM 2019 naar SCOM 2025, zonder blinde vlek", "From SCOM 2019 to SCOM 2025, without a blind spot"),
            "challenge": t("Een verouderde SCOM-omgeving op SQL Server 2016 moest vervangen worden, zonder dat de monitoring van de servers ook maar even wegviel.",
                           "An ageing SCOM environment on SQL Server 2016 had to be replaced, without the server monitoring dropping out even for a moment."),
            "approach": t("Een nieuwe omgeving naast de oude gebouwd, de agents tijdelijk aan beide gekoppeld en daarna overgezet. De voortgang volgde ik op met een eigen migratietool, en ik ruimde onderweg overbodige alerts op.",
                          "Built a new environment next to the old one, connected the agents to both for a while and then moved them over. I tracked progress with a migration tool of my own and cleaned up unnecessary alerts along the way."),
            "tech": ["SCOM 2025", "SQL Server 2019", "SquaredUp", "PowerShell"],
            "results": [
                t("Minder alerts, en de alerts die overblijven vragen actie", "Fewer alerts, and the ones that remain need action"),
                t("Betere opvolging van de gezondheid van de omgeving", "Better follow-up of the environment's health"),
                t("Minder onverwachte downtime door betere monitoring", "Less unexpected downtime thanks to better monitoring"),
            ],
            "link": (c.url("blog:scom-2019-naar-scom-2025-migratie-10"), t("Lees hoe de migratie verliep", "Read how the migration went")),
        },
        {
            "key": "vmware",
            "icon": "cloud",
            "sector": t("Retailketen", "Retail chain"),
            "title": t("VMware vSphere in SCOM, zonder agents", "VMware vSphere in SCOM, without agents"),
            "challenge": t("SCOM bewaakte de Windows-servers, maar vCenter, de ESXi-hosts en de datastores eronder bleven onzichtbaar: problemen in de virtuele laag zag het IT-team niet in SCOM.",
                           "SCOM monitored the Windows servers, but vCenter, the ESXi hosts and the datastores underneath stayed invisible: the IT team could not see problems in the virtual layer in SCOM."),
            "approach": t("Een eigen management pack gebouwd dat vCenter elke 5 minuten uitleest met alleen leesrechten. Hosts in onderhoud blijven stil, en VM's die bewust uit staan krijgen gewoon een tag in vCenter.",
                          "Built a management pack of my own that reads vCenter every 5 minutes with read-only rights. Hosts in maintenance stay quiet, and VMs that are switched off on purpose simply get a tag in vCenter."),
            "tech": ["SCOM", t("vCenter-API's", "vCenter APIs"), "SquaredUp"],
            "results": [
                t("47 monitors en 35 prestatietellers voor de hele virtuele omgeving", "47 monitors and 35 performance counters for the whole virtual environment"),
                t("vCenter-alarmen worden SCOM-alerts die vanzelf sluiten", "vCenter alarms become SCOM alerts that close by themselves"),
                t("Minder onverwachte downtime door betere monitoring", "Less unexpected downtime thanks to better monitoring"),
            ],
            "link": (c.url("vmware"), t("Meer over het management pack", "More about the management pack")),
        },
        {
            "key": "dp-dashboard",
            "icon": "monitor",
            "sector": t("Landelijke organisatie", "Nationwide organisation"),
            "title": t("Eén overzicht van alle SCCM-distributiepunten", "One overview of all SCCM distribution points"),
            "challenge": t("In de SCCM-console moest het IT-team door duizenden oude statusberichten zoeken om te zien welk distributiepunt een probleem had.",
                           "In the SCCM console the IT team had to dig through thousands of old status messages to see which distribution point had a problem."),
            "approach": t("Een PowerShell-toepassing gebouwd die de status rechtstreeks uit SCCM leest en per distributiepunt toont wat mislukt is, welke pakketten getroffen zijn en wat hersteld moet worden.",
                          "Built a PowerShell application that reads the status straight from SCCM and shows per distribution point what failed, which packages are affected and what needs fixing."),
            "tech": ["SCCM", "PowerShell", "WPF", "CIM/WMI"],
            "results": [
                t("Problemen per distributiepunt in één oogopslag", "Problems per distribution point at a glance"),
                t("Minder problemen bij de installatie van updates", "Fewer problems when installing updates"),
                t("Betere opvolging van de gezondheid van de omgeving", "Better follow-up of the environment's health"),
            ],
            "link": None,
        },
        {
            "key": "patch-dashboards",
            "icon": "shield",
            "sector": t("Meerdere klanten", "Several clients"),
            "title": t("Patch-compliance in één oogopslag", "Patch compliance at a glance"),
            "challenge": t("Na een kritieke update, zoals voor de IIS-lekken van december, wil iedereen meteen weten welke servers al gepatcht zijn. In de SCCM-console is dat niet snel terug te vinden.",
                           "After a critical update, such as the one for the December IIS vulnerabilities, everyone wants to know right away which servers are already patched. The SCCM console does not show that quickly."),
            "approach": t("SquaredUp-dashboards gebouwd die via de SQL-integratie rechtstreeks de SCCM-database lezen: per groep servers een donut, en een lijst met de niet-compliant servers bovenaan. Voor klanten zonder SquaredUp: SSRS-rapporten op dezelfde gegevens.",
                          "Built SquaredUp dashboards that read the SCCM database directly through the SQL integration: a donut per group of servers, and a list with the non-compliant servers at the top. For clients without SquaredUp: SSRS reports on the same data."),
            "tech": ["SCCM", "SquaredUp", "SQL", "SSRS"],
            "results": [
                t("Servers die nog updates missen of op een herstart wachten, springen er meteen uit", "Servers still missing updates or waiting for a restart stand out immediately"),
                t("Beheerteam en management kijken naar hetzelfde overzicht", "The operations team and management look at the same overview"),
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
        <dl class="case-body">
          <div><dt>{t("Uitdaging", "Challenge")}</dt><dd>{k['challenge']}</dd></div>
          <div><dt>{t("Aanpak", "Approach")}</dt><dd>{k['approach']}</dd></div>
          <div><dt>{t("Technologie", "Technology")}</dt><dd class="case-tech">{tech}</dd></div>
          <div class="case-result"><dt>{t("Resultaat", "Result")}</dt><dd><ul class="checklist">{res}</ul></dd></div>
        </dl>
        {link}
      </article>"""


def home_block(c, keys: list[str] | None = None, muted: bool = False) -> str:
    t = b.t
    items = [k for k in cases(c) if keys is None or k["key"] in keys]
    cards = "".join(case_card(c, k) for k in items)
    cls = "section section--muted" if muted else "section"
    return f"""
<section class="{cls}" id="cases" aria-labelledby="cases-title">
  <div class="container stack" style="--stack-gap: var(--spacing-8)">
    <div class="section-head">
      <span class="eyebrow">{t("Uit de praktijk", "From practice")}</span>
      <h2 id="cases-title">{t("Recente opdrachten", "Recent assignments")}</h2>
      <p class="lead">{t("Een greep uit recente opdrachten. Klantnamen laat ik weg, de aanpak en het resultaat niet.",
                         "A selection of recent assignments. I leave out client names, not the approach and the result.")}</p>
    </div>
    <div class="cases">{cards}</div>
  </div>
</section>"""
