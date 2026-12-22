"""Cisco page: the BP IT Cisco Catalyst Center Management Pack for SCOM (own product)."""
from __future__ import annotations

from icons import icon
from page_monitoring import eur

REPO = "https://github.com/BPITConsulting/cisco-catalyst-scom"
DOWNLOAD = f"{REPO}/releases/latest/download/BPIT.CiscoDNA.zip"
OVERVIEW_PDF = f"{REPO}/releases/latest/download/BPIT-CatalystCenter-Overview-EN.pdf"
INSTALL_PDF = f"{REPO}/releases/latest/download/BPIT-CatalystCenter-Installation-Guide-EN.pdf"
RELEASES = f"{REPO}/releases"
TRIAL_FORM = "https://forms.cloud.microsoft/e/UwtXutZXkr"

b = None  # set by build.py to the running build module (shared LANG state)


def page_cisco(c: b.Ctx) -> str:
    t, e = b.t, b.e
    shots = [
        ("dashboard-catalyst-center-overview", t("Mockup van een dashboard", "Mockup of a dashboard"), t("Catalyst Center-overzicht", "Catalyst Center overview"),
         t("Gezondheid per objecttype, netwerk- en clientgezondheid, de Catalyst Center-appliance, de sites met de minst gezonde toestellen, de toestellen met de laagste healthscore, P1-issues en de actieve alerts.",
           "Health per object type, network and client health, the Catalyst Center appliance, the sites with the fewest healthy devices, the devices with the lowest health score, P1 issues and the active alerts.")),
        ("dashboard-site", t("Mockup van een dashboard", "Mockup of a dashboard"), t("Eén site", "One site"),
         t("De toestellen van een gebouw, gezonde toestellen en clients over 24 uur, de healthscore van de switches, de access points met de meeste clients en de alerts.",
           "The devices of a building, healthy devices and clients over 24 hours, the health score of its switches, the access points with the most clients and its alerts.")),
        ("scom-active-alerts", t("Mockup in de stijl van de SCOM-console", "Mockup in the style of the SCOM console"), t("Actieve alerts", "Active alerts"),
         t("Elke alertnaam begint met \u201cCatalyst Center\u201d. De beschrijving toont de P1-issues die Catalyst Center meldt, en de site van het toestel.",
           "Every alert name starts with \u201cCatalyst Center\u201d. The description shows the P1 issues Catalyst Center reports, and the site of the device.")),
        ("scom-switches", t("Mockup in de stijl van de SCOM-console", "Mockup in the style of the SCOM console"), t("Switches", "Switches"),
         t("De status van elke switch, met management-IP-adres, site, platform, rol en softwareversie.",
           "The state of every switch, with its management IP address, site, platform, role and software version.")),
    ]
    shots_html = "".join(
        f'<figure class="shot" data-reveal><a href="{c.asset("img/cisco/" + k + ".webp")}" data-lightbox>'
        f'<img src="{c.asset("img/cisco/" + k + ".webp")}" width="2400" height="1350" loading="lazy" alt="{e(lab + ": " + title)}"></a>'
        f'<figcaption><span class="shot-label">{lab}</span><b>{title}</b><span>{txt}</span></figcaption></figure>'
        for k, lab, title, txt in shots)
    features = [
        (t("Inventaris", "Inventory"),
         t("Catalyst Center, de sites (gebouwen) en alle netwerktoestellen die het beheert: switches, access points, wireless controllers, routers, firewalls en andere toestellen, in SCOM-views en diagrammen. Getest met meer dan 1.000 toestellen.",
           "Catalyst Center, its sites (buildings) and all network devices it manages: switches, access points, wireless controllers, routers, firewalls and other devices, in SCOM views and diagrams. Tested with more than 1,000 devices.")),
        (t("Gezondheid", "Health"),
         t("15 monitors: beschikbaarheid van de API, systeemgezondheid van de appliance (hardware, services, certificaten, back-up), CPU en geheugen, vervaldatum van het certificaat, en per toestel: bereikbaarheid, actieve P1-issues, de Assurance-healthscore en synchronisatieproblemen.",
           "15 monitors: API availability, system health of the appliance (hardware, services, certificates, backup), CPU and memory, certificate expiry, and per device: reachability, active P1 issues, the Assurance health score and synchronisation problems.")),
        (t("Alerts met context", "Alerts with context"),
         t("Een P1-alert somt de issues van het toestel op, bijvoorbeeld een interface die down is, en sluit vanzelf zodra Catalyst Center ze sluit.",
           "A P1 alert lists the issues of the device, for example an interface that is down, and closes by itself when Catalyst Center closes them.")),
        (t("Prestatiedata", "Performance data"),
         t("26 tellers voor rapporten en dashboards, bijvoorbeeld in SquaredUp: netwerk- en clientgezondheid, clients, healthscores, CPU en geheugen, gezonde toestellen per site en responstijden van de API.",
           "26 counters for reports and dashboards, for example in SquaredUp: network and client health, clients, health scores, CPU and memory, healthy devices per site and API response times.")),
        (t("Configuratie vanuit de SCOM-console", "Configuration from the SCOM console"),
         t("Taken om Catalyst Centers toe te voegen, te testen en te verwijderen op een watcher node, en om de licentie te installeren. Meerdere Catalyst Centers per watcher node.",
           "Tasks to add, test and remove Catalyst Centers on a watcher node, and to install the licence. Several Catalyst Centers per watcher node.")),
        (t("Licht en alleen-lezen", "Light and read-only"),
         t("Eén logon en een twaalftal API-calls per Catalyst Center om de 5 minuten. Een alleen-lezen account (Observer-rol) volstaat. Niets geïnstalleerd op Catalyst Center of op de netwerktoestellen, niets gewijzigd.",
           "One logon and about a dozen API calls per Catalyst Center every 5 minutes. A read-only account (Observer role) is enough. Nothing installed on Catalyst Center or on the network devices, nothing changed.")),
    ]
    feature_rows = "".join(f'<div class="row"><h3>{a}</h3><p>{d}</p></div>' for a, d in features)

    reqs = [
        ("Catalyst Center", t("Cisco Catalyst Center 2.3.7 (getest met 2.3.7.11)", "Cisco Catalyst Center 2.3.7 (tested with 2.3.7.11)")),
        ("SCOM", "SCOM 2019, 2022 " + t("of", "or") + " 2025"),
        (t("Watcher node", "Watcher node"), t("Windows Server met SCOM-agent en Windows PowerShell 5.1", "Windows Server with a SCOM agent and Windows PowerShell 5.1")),
        (t("Netwerk", "Network"), t("HTTPS (TCP 443) van de watcher node naar Catalyst Center", "HTTPS (TCP 443) from the watcher node to Catalyst Center")),
        (t("Serviceaccount", "Service account"), t("Catalyst Center-account met de alleen-lezen rol OBSERVER-ROLE", "Catalyst Center account with the read-only role OBSERVER-ROLE")),
    ]
    req_html = "".join(f"<div><dt>{a}</dt><dd>{d}</dd></div>" for a, d in reqs)

    tiers = [("Small", t("tot 250 netwerktoestellen", "up to 250 network devices"), 2400, 6000),
             ("Medium", t("tot 1.500 netwerktoestellen", "up to 1,500 network devices"), 4800, 12000),
             ("Large", t("onbeperkt", "unlimited"), 9600, 24000)]
    tier_cards = "".join(
        f'<article class="card price" data-reveal style="--reveal-delay:{i * 80}ms">'
        f'<span class="tag">{name}</span><p class="supporting">{hosts}</p>'
        f'<p class="price-amount"><b>{eur(year)}</b> <span>{t("per Catalyst Center per jaar", "per Catalyst Center per year")}</span></p>'
        f'<p class="supporting">{t("Of eeuwigdurend", "Or perpetual")}: {eur(perp)} {t("eenmalig", "once")}</p></article>'
        for i, (name, hosts, year, perp) in enumerate(tiers)
    )


    body = f"""
<section class="hero">
  <div class="container split">
    <div class="hero-copy">
      <span class="eyebrow">{t("Eigen product · Management pack voor SCOM", "In-house product · Management pack for SCOM")}</span>
      <h1 class="display">{t("Cisco Catalyst Center, <em>bewaakt in SCOM.</em>", "Cisco Catalyst Center, <em>monitored in SCOM.</em>")}</h1>
      <p class="lead">{t("Het BP IT Cisco Catalyst Center Management Pack brengt Catalyst Center en uw campusnetwerk in System Center Operations Manager: de appliance, de sites en alle switches, access points, wireless controllers en routers, met hun gezondheid, P1-issues en prestatiedata. Vanaf één Windows-server, zonder agents en zonder de netwerktoestellen aan te raken.",
                         "The BP IT Cisco Catalyst Center Management Pack brings Catalyst Center and your campus network into System Center Operations Manager: the appliance, its sites and all switches, access points, wireless controllers and routers, with their health, P1 issues and performance data. From one Windows server, without agents and without touching the network devices.")}</p>
      <div class="cluster">
        <a class="btn btn--primary" href="{TRIAL_FORM}" target="_blank" rel="noopener">{t("Vraag een proeflicentie aan", "Request a trial licence")} {icon('arrow-up-right', 'arrow')}</a>
        <a class="btn btn--secondary" href="{REPO}" target="_blank" rel="noopener">{t("Bekijk op GitHub", "View on GitHub")}</a>
      </div>
      <div class="cluster"><span class="status status--progress">{t("Testfase", "Test phase")}</span><span class="tag">SCOM 2019 · 2022 · 2025</span><span class="tag">Catalyst Center 2.3.7</span><span class="tag">{t("30 dagen gratis", "30 days free")}</span></div>
    </div>
    <div class="board" aria-hidden="true">
      <div class="board-inner">
        <div class="board-head"><strong>Catalyst Center · {t("gezondheid", "health")}</strong><span class="tag">SCOM</span></div>
        <div class="board-rows">
          <div class="board-row"><span class="app-icon">{icon('server')}</span><span><b>Catalyst Center appliance</b><small>{t("Hardware, services en back-up", "Hardware, services and backup")}</small></span><span class="status status--live">{t("Gezond", "Healthy")}</span></div>
          <div class="board-row"><span class="app-icon">{icon('layers')}</span><span><b>Site HQ</b><small>{t("97 % gezonde toestellen", "97% healthy devices")}</small></span><span class="status status--live">{t("Gezond", "Healthy")}</span></div>
          <div class="board-row"><span class="app-icon">{icon('plug')}</span><span><b>Access point</b><small>{t("Synchronisatie mislukt", "Cannot be synchronised")}</small></span><span class="status status--warning">{t("Waarschuwing", "Warning")}</span></div>
          <div class="board-row"><span class="app-icon">{icon('shield')}</span><span><b>{t("Certificaat", "Certificate")}</b><small>{t("Vervalt binnenkort", "Expires soon")}</small></span><span class="status status--progress">Info</span></div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section--muted" aria-labelledby="features-title">
  <div class="container stack" style="--stack-gap: var(--spacing-12)">
    <div class="split">
      <div class="stack">
        <h2 id="features-title">{t("Wat het doet", "What it does")}</h2>
        <div class="rows rows--compact">{feature_rows}</div>
      </div>
      <div class="stack">
        <h2 style="font-size: var(--font-size-xl)">{t("Vereisten", "Requirements")}</h2>
        <dl class="facts">{req_html}</dl>
        <h2 style="font-size: var(--font-size-xl); margin-top: var(--spacing-6)">{t("Aan de slag", "Getting started")}</h2>
        <ol class="numbered">
          <li>{t("Download de release en importeer de management packs in SCOM.", "Download the release and import the management packs into SCOM.")}</li>
          <li>{t("Registreer uw Catalyst Center op de watcher node met een consoletaak en maak het Run As-account aan.", "Register your Catalyst Center on the watcher node with a console task and create the Run As account.")}</li>
          <li>{t("Vraag een proeflicentie van 30 dagen aan met de id van de site Global van uw Catalyst Center: de alert van de licentiemonitor toont die.", "Request a 30-day trial licence with the id of the site Global of your Catalyst Center: the alert of the licence monitor shows it.")}</li>
          <li>{t("Installeer de licentie. De eerste gezondheidsstatussen verschijnen binnen enkele minuten.", "Install the licence. The first health states appear within minutes.")}</li>
        </ol>
        <p class="supporting">{t("De licentie wordt lokaal gecontroleerd: het management pack contacteert BP IT Consulting of het internet niet, en stuurt geen data buiten uw netwerk.",
                                  "The licence is checked locally: the management pack does not contact BP IT Consulting or the internet, and sends no data outside your network.")}</p>
      </div>
    </div>
  </div>
</section>

<section class="section" id="screenshots" aria-labelledby="shots-title">
  <div class="container stack" style="--stack-gap: var(--spacing-8)">
    <div class="section-head" style="margin-bottom: 0">
      <h2 id="shots-title">{t("Zo ziet het eruit", "What it looks like")}</h2>
    </div>
    <div class="callout callout--accent mockup-note">
      <span class="icon-tile">{icon('info')}</span>
      <div><h3>{t("Mockups, geen echte schermafbeeldingen", "Mockups, not real screenshots")}</h3>
        <p>{t("Deze afbeeldingen zijn nagemaakt met fictieve gegevens (contoso.local). Ze zijn geen echte weergave van de SCOM-console of van SquaredUp, en tonen enkel welke informatie het management pack aanlevert.",
              "These images were recreated with fictitious data (contoso.local). They are not a real view of the SCOM console or of SquaredUp, and only show what information the management pack provides.")}</p></div>
    </div>
    <div class="shots">{shots_html}</div>
  </div>
</section>

<section class="section" aria-labelledby="downloads-title">
  <div class="container split">
    <div class="stack">
      <span class="eyebrow">Downloads</span>
      <h2 id="downloads-title">{t("Release en documentatie", "Release and documentation")}</h2>
      <p class="text-secondary">{t("De laatste versie, de documentatie en de release notes staan op GitHub.", "The latest version, the documentation and the release notes are on GitHub.")}</p>
    </div>
      <div class="stack">
        <div class="board-stats" style="grid-template-columns: repeat(2, 1fr)">
          <div class="stat"><b>15</b><span>{t("monitors", "monitors")}</span></div>
          <div class="stat"><b>26</b><span>{t("prestatietellers", "performance counters")}</span></div>
          <div class="stat"><b>5 min</b><span>{t("verzamelinterval", "collection interval")}</span></div>
          <div class="stat"><b>30 {t("dagen", "days")}</b><span>{t("gratis proefperiode", "free trial")}</span></div>
        </div>
        <ul class="contact-list">
          <li><span class="app-icon">{icon('upload')}</span><span><small>{t("Laatste release", "Latest release")}</small><a href="{DOWNLOAD}">BPIT.CiscoDNA.zip</a></span></li>
          <li><span class="app-icon">{icon('file-text')}</span><span><small>{t("Documentatie (Engels, pdf)", "Documentation (PDF)")}</small><a href="{OVERVIEW_PDF}" target="_blank" rel="noopener">{t("Overzicht", "Overview")}</a> · <a href="{INSTALL_PDF}" target="_blank" rel="noopener">{t("Installatie- en licentiegids", "Installation and licensing guide")}</a></span></li>
          <li><span class="app-icon">{icon('refresh')}</span><span><small>{t("Release notes en eerdere versies", "Release notes and earlier versions")}</small><a href="{RELEASES}" target="_blank" rel="noopener">GitHub Releases</a></span></li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="section section--muted" id="pricing" aria-labelledby="pricing-title">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">{t("Prijzen", "Pricing")}</span>
      <h2 id="pricing-title">{t("Eén licentie per Catalyst Center", "One licence per Catalyst Center")}</h2>
      <p class="lead">{t("Jaarabonnement per Catalyst Center, volgens het aantal netwerktoestellen dat het beheert. Inbegrepen: alle nieuwe versies en support via e-mail (antwoord binnen 2 werkdagen).",
                         "A yearly subscription per Catalyst Center, based on the number of network devices it manages. Included: all new versions and support by e-mail (answer within 2 business days).")}</p>
    </div>
    <div class="grid">{tier_cards}</div>
    <div class="grid" style="margin-top: var(--spacing-6)">
      <div class="callout callout--accent" data-reveal>
        <span class="icon-tile">{icon('zap')}</span>
        <div><h3>{t("Early-adopteraanbod", "Early adopter offer")}</h3>
        <p>{t("De eerste 5 klanten krijgen 50 % korting op het eerste jaar, in ruil voor feedback en toestemming om hen (anoniem) als referentie te vermelden.",
              "The first 5 customers get 50% off the first year, in return for feedback and permission to mention them as an (anonymous) reference.")}</p></div>
      </div>
      <div class="callout" data-reveal style="--reveal-delay: 80ms">
        <span class="icon-tile">{icon('wrench')}</span>
        <div><h3>{t("Installatiepakket", "Installation package")}: {eur(899)}</h3>
        <p>{t("Installatie op afstand voor één management group en tot twee Catalyst Centers: controle van de vereisten (serviceaccount, certificaat, netwerktoegang), setup, import, licentie, overdracht en een opvolgcall na een week om drempels bij te stellen.",
              "Remote installation for one management group and up to two Catalyst Centers: requirements check (service account, certificate, network access), set-up, import, licence, a handover and a follow-up call after one week to tune thresholds.")}</p></div>
      </div>
    </div>
    <ul class="checklist checklist--muted" style="margin-top: var(--spacing-8)">
      <li>{icon('check-circle')}<span>{t("Extra productie-Catalyst Center: 25 % korting · DR/standby: 50 % korting · lab of test (tot 50 toestellen): gratis.",
                                         "Additional production Catalyst Center: 25% off · DR/standby: 50% off · lab or test (up to 50 devices): free.")}</span></li>
      <li>{icon('check-circle')}<span>{t("Eeuwigdurende licentie: 2,5 × de jaarprijs, eenmalig. Onderhoud vanaf het tweede jaar 20 % per jaar (optioneel).",
                                         "Perpetual licence: 2.5 × the yearly price, paid once. Maintenance from the second year at 20% per year (optional).")}</span></li>
      <li>{icon('check-circle')}<span>{t("Alle prijzen in euro, exclusief btw.", "All prices in euro, excluding VAT.")} <a href="{REPO}#pricing" target="_blank" rel="noopener">{t("Volledige prijsvoorwaarden", "Full pricing terms")}</a></span></li>
    </ul>
  </div>
</section>


<section class="section" aria-labelledby="help-title">
  <div class="container">
    <div class="callout callout--accent" data-reveal>
      <span class="icon-tile">{icon('server')}</span>
      <div>
        <h2 id="help-title" style="font-size: var(--font-size-lg)">{t("Meer nodig dan Catalyst Center?", "Need more than Catalyst Center?")}</h2>
        <p>{t("Ik bouw ook management packs op maat, kijk bestaande SCOM-omgevingen na met een healthcheck en migreer naar SCOM 2022 of 2025.",
              "I also build custom management packs, review existing SCOM environments with a health check and migrate to SCOM 2022 or 2025.")}</p>
      </div>
      <a class="btn btn--secondary" href="{c.url('monitoring')}">{t("Monitoring met SCOM", "Monitoring with SCOM")}</a>
    </div>
    <p class="supporting" style="margin-top: var(--spacing-6)">{t("Cisco, Cisco Catalyst Center en Cisco DNA Center zijn merken van Cisco Systems, Inc. Dit management pack is een eigen product van BP IT Consulting en is niet verbonden aan of goedgekeurd door Cisco.",
                                                                 "Cisco, Cisco Catalyst Center and Cisco DNA Center are trademarks of Cisco Systems, Inc. This management pack is an in-house product of BP IT Consulting and is not affiliated with or endorsed by Cisco.")}</p>
  </div>
</section>
{b.cta_band(c, "cisco")}"""
    url = c.abs_url(c.key, c.lang)
    c.crumbs = [(t("Monitoring", "Monitoring"), c.abs_url("monitoring", c.lang))]
    c.crumb_name = t("Cisco-management pack", "Cisco management pack")
    c.ld.append({"@type": "SoftwareApplication", "@id": f"{url}#software", "name": "BP IT Cisco Catalyst Center Management Pack for SCOM",
                 "description": t("Management pack voor System Center Operations Manager dat Cisco Catalyst Center en de netwerktoestellen bewaakt: inventaris, 15 monitors, P1-issues en 26 prestatietellers, zonder agents.",
                                  "Management pack for System Center Operations Manager that monitors Cisco Catalyst Center and its network devices: inventory, 15 monitors, P1 issues and 26 performance counters, without agents."),
                 "applicationCategory": "BusinessApplication", "applicationSubCategory": "IT monitoring",
                 "operatingSystem": "Windows Server", "url": url, "downloadUrl": DOWNLOAD, "softwareHelp": OVERVIEW_PDF,
                 "publisher": {"@id": b.ORG_ID}, "author": {"@id": b.PERSON_ID},
                 "offers": {"@type": "AggregateOffer", "lowPrice": "2400", "highPrice": "24000", "priceCurrency": "EUR", "offerCount": 6,
                            "url": f"{url}#pricing"}})
    return b.layout(c, t("Cisco Catalyst Center-management pack voor SCOM", "Cisco Catalyst Center management pack for SCOM"),
                    t("Cisco Catalyst Center en uw netwerktoestellen bewaken in SCOM: inventaris, 15 monitors, P1-issues en prestatiedata, zonder agents. 30 dagen gratis te proberen.",
                      "Monitor Cisco Catalyst Center and your network devices in SCOM: inventory, 15 monitors, P1 issues and performance data, without agents. Free 30-day trial."),
                    body)
