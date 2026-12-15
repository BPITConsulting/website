"""Monitoring page: System Center / SCOM services and the BP IT VMware vSphere Management Pack."""
from __future__ import annotations

from icons import icon

b = None  # set by build.py to the running build module (shared LANG state)

REPO = "https://github.com/BPITConsulting/vmware-scom"
DOWNLOAD = f"{REPO}/releases/latest/download/BPIT.VMware.zip"
OVERVIEW_PDF = f"{REPO}/releases/latest/download/BPIT-VMware-Overview-EN.pdf"
INSTALL_PDF = f"{REPO}/releases/latest/download/BPIT-VMware-Installation-Guide-EN.pdf"
RELEASES = f"{REPO}/releases"
TRIAL_FORM = "https://forms.cloud.microsoft/e/hPh8x9NZzg"


def eur(amount: int) -> str:
    s = f"{amount:,}"
    return "€ " + (s.replace(",", ".") if b.LANG == "nl" else s)


def page_monitoring(c: b.Ctx) -> str:
    t, e = b.t, b.e
    services = [
        ("server", t("SCOM-implementatie & migratie", "SCOM implementation & migration"),
         t("Nieuwe SCOM-omgevingen opzetten, of bestaande migreren naar SCOM 2022 of 2025, zonder blinde vlekken tijdens de overstap.",
           "Setting up new SCOM environments, or migrating existing ones to SCOM 2022 or 2025, without blind spots during the switch.")),
        ("shield", t("Health check & optimalisatie", "Health check & optimisation"),
         t("Best practices toepassen, alerting verbeteren en ruis wegwerken, zodat elke melding er echt toe doet.",
           "Applying best practices, improving alerting and removing noise, so every alert actually matters.")),
        ("box", t("Maatwerk management packs", "Custom management packs"),
         t("Eigen management packs, gebouwd in Visual Studio, voor componenten waarvoor geen management pack bestaat.",
           "Custom management packs, built in Visual Studio, for components that have no management pack of their own.")),
        ("kanban", t("Dashboards met SquaredUp", "Dashboards with SquaredUp"),
         t("Interactieve dashboards op maat van elke doelgroep: van het operations-team tot het management.",
           "Interactive dashboards tailored to each audience: from the operations team to management.")),
        ("plug", t("Integraties", "Integrations"),
         t("SCOM koppelen aan uw ITSM-tool, zoals TOPdesk, zodat alerts automatisch als incident opgevolgd worden.",
           "Connecting SCOM to your ITSM tool, such as TOPdesk, so alerts are followed up automatically as incidents.")),
        ("users", t("Ondersteuning & kennisoverdracht", "Support & knowledge transfer"),
         t("Ondersteuning van uw interne team rond SCOM, SCCM en SquaredUp, als vaste partner of op projectbasis.",
           "Support for your internal team on SCOM, SCCM and SquaredUp, as a long-term partner or per project.")),
    ]
    service_cards = "".join(
        f'<article class="card" data-reveal style="--reveal-delay:{(i % 3) * 80}ms"><span class="icon-tile">{icon(ic)}</span>'
        f'<h3>{a}</h3><p>{d}</p></article>'
        for i, (ic, a, d) in enumerate(services)
    )

    health_items = [
        t("Management servers, databases en de datawarehouse: grootte, groei en opkuis", "Management servers, databases and the data warehouse: size, growth and grooming"),
        t("Agents: grijze en niet-beheerde agents, versies en load balancing", "Agents: grey and unmanaged agents, versions and load balancing"),
        t("Management packs: verouderde, overbodige en ontbrekende packs, overrides", "Management packs: outdated, unnecessary and missing packs, overrides"),
        t("Alerting: de luidste regels en monitors, ruis en wat niemand opvolgt", "Alerting: the noisiest rules and monitors, noise and what nobody follows up"),
        t("Notificaties, Run As-accounts, back-up en updatestatus", "Notifications, Run As accounts, backup and update level"),
    ]
    health = "".join(f"<li>{icon('check-circle')}<span>{x}</span></li>" for x in health_items)
    get_items = [
        t("Een rapport met bevindingen, ingedeeld naar ernst, en aanbevelingen in volgorde van prioriteit",
          "A report with findings by severity and recommendations in order of priority"),
        t("Een online bespreking van het rapport (ongeveer een uur)", "An online walkthrough of the report (about an hour)"),
        t("Snelle verbeteringen en structurele werkpunten apart, zodat u weet waar u begint",
          "Quick wins and structural work listed separately, so you know where to start"),
    ]
    health_get = "".join(f"<li>{icon('check-circle')}<span>{x}</span></li>" for x in get_items)
    migration_items = [
        t("Inventaris van management packs, overrides en maatwerk, en opkuis vooraf", "Inventory of management packs, overrides and custom work, and clean-up first"),
        t("Keuze tussen een in-place upgrade en een nieuwe omgeving naast de oude", "Choosing between an in-place upgrade and a new environment side by side"),
        t("Agents tijdelijk naar beide omgevingen laten rapporteren: geen blinde vlekken", "Agents reporting to both environments for a while: no blind spots"),
        t("Dashboards (SquaredUp) en koppelingen zoals TOPdesk mee overzetten", "Moving dashboards (SquaredUp) and integrations such as TOPdesk along"),
        t("Uitfaseren van de oude omgeving en overdracht aan uw team", "Decommissioning the old environment and handover to your team"),
    ]
    migration = "".join(f"<li>{icon('check-circle')}<span>{x}</span></li>" for x in migration_items)

    features = [
        (t("Inventaris", "Inventory"),
         t("vCenter, datacenters, clusters, ESXi-hosts, datastores en virtuele machines, met hun onderlinge relaties, in SCOM-views en diagrammen.",
           "vCenter, datacenters, clusters, ESXi hosts, datastores and virtual machines, with their relationships, in SCOM views and diagrams.")),
        (t("Gezondheid", "Health"),
         t("47 monitors: vCenter-appliance en back-up, vervaldatum van certificaten en licenties, hosthardware, cluster-capaciteit (kan het cluster zijn grootste host verliezen?), datastore-ruimte en -latency, CPU ready, swapping en snapshots.",
           "47 monitors: vCenter appliance and backup, certificate and licence expiry, host hardware, cluster capacity (can the cluster lose its largest host?), datastore space and latency, CPU ready, swapping and snapshots.")),
        (t("vCenter-alarmen", "vCenter alarms"),
         t("Worden SCOM-alerts, en sluiten vanzelf zodra het alarm in vCenter verdwijnt.",
           "Become SCOM alerts, and close by themselves when the alarm clears in vCenter.")),
        (t("Prestatiedata", "Performance data"),
         t("35 tellers om de 5 minuten, voor rapporten en dashboards, bijvoorbeeld in SquaredUp.",
           "35 counters every 5 minutes, for reports and dashboards, for example in SquaredUp.")),
        (t("Koppeling met Windows", "Link with Windows"),
         t("Optioneel: elke VM wordt gekoppeld aan de Windows-computer in SCOM, en een view toont de Windows-VM's zonder SCOM-agent.",
           "Optional: every VM is linked to its Windows computer in SCOM, and a view shows the Windows VMs without a SCOM agent.")),
        (t("Licht en alleen-lezen", "Light and read-only"),
         t("Eén logon en enkele bulkqueries per vCenter om de 5 minuten. Niets geïnstalleerd op ESXi of in de VM's, geen PowerCLI nodig, niets gewijzigd in vCenter.",
           "One logon and a few bulk queries per vCenter every 5 minutes. Nothing installed on ESXi or in the VMs, no PowerCLI needed, nothing changed in vCenter.")),
    ]
    feature_rows = "".join(f'<div class="row"><h3>{a}</h3><p>{d}</p></div>' for a, d in features)

    reqs = [
        ("vCenter", t("vCenter Server 8.0 Update 1 of later", "vCenter Server 8.0 Update 1 or later")),
        ("SCOM", "SCOM 2019, 2022 " + t("of", "or") + " 2025"),
        (t("Watcher node", "Watcher node"), t("Windows Server met SCOM-agent en Windows PowerShell 5.1", "Windows Server with a SCOM agent and Windows PowerShell 5.1")),
        (t("Netwerk", "Network"), t("HTTPS (TCP 443) van de watcher node naar vCenter", "HTTPS (TCP 443) from the watcher node to vCenter")),
        (t("Serviceaccount", "Service account"), t("vCenter-account met alleen-lezen rechten", "vCenter account with read-only rights")),
    ]
    req_html = "".join(f"<div><dt>{a}</dt><dd>{d}</dd></div>" for a, d in reqs)

    tiers = [("Small", t("tot 8 ESXi-hosts", "up to 8 ESXi hosts"), 1200, 3000),
             ("Medium", t("tot 32 ESXi-hosts", "up to 32 ESXi hosts"), 2400, 6000),
             ("Large", t("onbeperkt", "unlimited"), 4800, 12000)]
    tier_cards = "".join(
        f'<article class="card price" data-reveal style="--reveal-delay:{i * 80}ms">'
        f'<span class="tag">{name}</span><p class="supporting">{hosts}</p>'
        f'<p class="price-amount"><b>{eur(year)}</b> <span>{t("per vCenter per jaar", "per vCenter per year")}</span></p>'
        f'<p class="supporting">{t("Of eeuwigdurend", "Or perpetual")}: {eur(perp)} {t("eenmalig", "once")}</p></article>'
        for i, (name, hosts, year, perp) in enumerate(tiers)
    )

    experience = [
        (t("Diverse klanten", "Various clients"), t("Sinds 2019", "Since 2019"),
         t("Migraties van SCOM 2019 naar 2022 en 2025, beheer en uitbreiding van SCOM-omgevingen, maatwerk management packs, SquaredUp-dashboards voor meerdere IT-teams en integratie met TOPdesk.",
           "Migrations from SCOM 2019 to 2022 and 2025, managing and expanding SCOM environments, custom management packs, SquaredUp dashboards for several IT teams and integration with TOPdesk.")),
        (t("Internationale retailgroep", "International retail group"), t("Sinds 2021", "Since 2021"),
         t("Opvolging en optimalisatie van de SCOM-omgeving, betere alerting, SquaredUp-dashboards per doelgroep en voorbereiding van de migratie naar SCOM 2022.",
           "Follow-up and optimisation of the SCOM environment, better alerting, SquaredUp dashboards per audience and preparing the migration to SCOM 2022.")),
        (t("Retailketen", "Retail chain"), t("Sinds 2024", "Since 2024"),
         t("Opzet van een SCOM-omgeving om kritieke onderdelen te monitoren en te visualiseren, naast SCCM en een interne PKI.",
           "Setting up a SCOM environment to monitor and visualise critical components, alongside SCCM and an internal PKI.")),
        ("RealDolmen", "2010 – 2019",
         t("SCCM- en SCOM-implementaties met nazorg en 3e-lijnsupport, voor omgevingen tot 2.000+ endpoints en 500+ servers, en maatwerk management packs.",
           "SCCM and SCOM implementations with aftercare and third-line support, for environments up to 2,000+ endpoints and 500+ servers, plus custom management packs.")),
    ]
    exp_rows = "".join(f'<div class="row"><h3>{a}</h3><p>{d}</p><span class="tag">{when}</span></div>' for a, when, d in experience)

    stack = ["SCOM 2012 – 2025", "SquaredUp", "Visual Studio (MP authoring)", "PowerShell", "SCCM / MECM", "DPM", "Orchestrator", "VMware vSphere", "TOPdesk", "Azure"]
    stack_html = "".join(f'<span class="tag">{s}</span>' for s in stack)

    body = f"""
<section class="hero">
  <div class="container split">
    <div class="hero-copy">
      <span class="eyebrow">Monitoring · Microsoft System Center</span>
      <h1 class="display">{t("Zie problemen <em>voordat uw gebruikers ze zien.</em>", "Spot problems <em>before your users do.</em>")}</h1>
      <p class="lead">{t("Al meer dan 15 jaar bouw, optimaliseer en migreer ik SCOM-omgevingen, van kmo tot enterprise. Met maatwerk management packs en heldere dashboards wordt monitoring een hulpmiddel in plaats van een stroom ruis.",
                         "For more than 15 years I have been building, optimising and migrating SCOM environments, from SMEs to enterprises. With custom management packs and clear dashboards, monitoring becomes a tool instead of a stream of noise.")}</p>
      <div class="cluster">
        <a class="btn btn--primary" href="#vmware">{t("Ontdek het VMware-management pack", "Discover the VMware management pack")} {icon('arrow-right', 'arrow')}</a>
        <a class="btn btn--secondary" href="#health-check">{t("Plan een health check", "Book a health check")}</a>
      </div>
    </div>
    <div class="board" aria-hidden="true">
      <div class="board-inner">
        <div class="board-head"><strong>vCenter · {t("gezondheid", "health")}</strong><span class="tag">SCOM</span></div>
        <div class="board-rows">
          <div class="board-row"><span class="app-icon">{icon('server')}</span><span><b>vCenter appliance</b><small>{t("Services en back-up", "Services and backup")}</small></span><span class="status status--live">{t("Gezond", "Healthy")}</span></div>
          <div class="board-row"><span class="app-icon">{icon('layers')}</span><span><b>{t("Cluster-capaciteit", "Cluster capacity")}</b><small>{t("Grootste host kan uitvallen", "Can lose largest host")}</small></span><span class="status status--live">{t("Gezond", "Healthy")}</span></div>
          <div class="board-row"><span class="app-icon">{icon('database')}</span><span><b>{t("Datastore-latency", "Datastore latency")}</b><small>DS-PROD-02</small></span><span class="status status--warning">{t("Waarschuwing", "Warning")}</span></div>
          <div class="board-row"><span class="app-icon">{icon('shield')}</span><span><b>{t("vCenter-certificaat", "vCenter certificate")}</b><small>{t("Vervalt binnen 21 dagen", "Expires in 21 days")}</small></span><span class="status status--progress">Info</span></div>
        </div>
        <div class="board-stats">
          <div class="stat"><b>47</b><span>monitors</span></div>
          <div class="stat"><b>0</b><span>{t("agents op ESXi", "agents on ESXi")}</span></div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section--muted" aria-labelledby="services-title">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">{t("Diensten", "Services")}</span>
      <h2 id="services-title">{t("SCOM-expertise, van opzet tot dagelijkse werking", "SCOM expertise, from set-up to daily operation")}</h2>
    </div>
    <div class="grid">{service_cards}</div>
  </div>
</section>

<section class="section" aria-labelledby="offers-title">
  <div class="container stack" style="--stack-gap: var(--spacing-8)">
    <div class="section-head" style="margin-bottom: 0">
      <span class="eyebrow">{t("Aanbod", "Offers")}</span>
      <h2 id="offers-title">{t("Health check of migratie: een duidelijk afgebakende opdracht", "Health check or migration: a clearly scoped assignment")}</h2>
      <p class="lead">{t("De twee vragen die ik het vaakst krijg, allebei volledig op afstand. De health check heeft een vaste prijs; voor een migratie krijgt u na een kort intakegesprek een voorstel.",
                         "The two questions I get most often, both fully remote. The health check has a fixed price; for a migration you get a proposal after a short intake call.")}</p>
    </div>
    <div class="grid" style="--min-child: 22rem">
      <article class="card offer" id="health-check" data-reveal>
        <span class="icon-tile">{icon('shield')}</span>
        <h3>{t("SCOM health check", "SCOM health check")}</h3>
        <p class="price-amount"><b>{eur(1950)}</b> <span>{t("vaste prijs, excl. btw", "fixed price, excl. VAT")}</span></p>
        <div class="cluster" style="--cluster-gap: var(--spacing-2)"><span class="tag">{t("1 management group", "1 management group")}</span><span class="tag">{t("tot 500 agents", "up to 500 agents")}</span><span class="tag">{t("volledig op afstand", "fully remote")}</span></div>
        <p>{t("Een grondige doorlichting van uw bestaande omgeving, met een rapport dat zegt wat goed zit, wat beter kan en waar u eerst aan begint.",
              "A thorough review of your existing environment, with a report that says what is fine, what can be better and where to start.")}</p>
        <h4>{t("Wat ik nakijk", "What I review")}</h4>
        <ul class="checklist">{health}</ul>
        <h4>{t("Wat u krijgt", "What you get")}</h4>
        <ul class="checklist">{health_get}</ul>
        <div class="offer-note">
          <p><strong>{t("Niet inbegrepen: de verbeteringen zelf.", "Not included: the improvements themselves.")}</strong>
          {t("Die voer ik uit in regie. Zijn er verbeteringen nodig, dan geef ik het tarief mee bij de bespreking van het rapport.",
             "I carry those out on a time-and-materials basis. If improvements are needed, I'll give you the rate when we go through the report.")}</p>
          <p>{t("Grotere omgevingen (meerdere management groups, gateways of meer dan 500 agents): vanaf", "Larger environments (several management groups, gateways or more than 500 agents): from")} {eur(2950)}, {t("vaste prijs na een kort intakegesprek.", "fixed price after a short intake call.")}</p>
        </div>
      </article>
      <article class="card" id="migratie" data-reveal style="--reveal-delay: 80ms">
        <span class="icon-tile">{icon('layers')}</span>
        <h3>{t("Migratie naar SCOM 2022 of 2025", "Migration to SCOM 2022 or 2025")}</h3>
        <p class="price-amount"><span>{t("Vaste prijs na een kort intakegesprek", "Fixed price after a short intake call")}</span></p>
        <div class="cluster" style="--cluster-gap: var(--spacing-2)"><span class="tag">{t("volledig op afstand", "fully remote")}</span></div>
        <p>{t("SCOM 2019 krijgt geen nieuwe functies meer. Ik breng uw omgeving naar een nieuwe versie, en ruim meteen op wat niet meer nodig is.",
              "SCOM 2019 no longer gets new features. I move your environment to a newer version, and clean up what is no longer needed along the way.")}</p>
        <ul class="checklist">{migration}</ul>
        <p class="supporting">{t("Ervaring: migraties van SCOM 2019 naar 2022 en 2025 bij verschillende klanten.",
                                  "Experience: migrations from SCOM 2019 to 2022 and 2025 for several clients.")}</p>
      </article>
    </div>
    <div><a class="btn btn--primary" href="{c.url('contact')}">{t("Vraag een voorstel aan", "Ask for a proposal")} {icon('arrow-right', 'arrow')}</a></div>
  </div>
</section>

<section class="section" aria-labelledby="vmware">
  <div class="container stack" style="--stack-gap: var(--spacing-12)">
    <div class="split">
      <div class="stack">
        <span class="eyebrow">{t("Eigen product", "In-house product")}</span>
        <h2 id="vmware">BP IT VMware vSphere Management Pack</h2>
        <p class="lead">{t("Breng uw volledige VMware vSphere-omgeving in System Center Operations Manager: inventaris, gezondheid, vCenter-alarmen en prestatiedata, vanaf één Windows-server, zonder agents op de ESXi-hosts of in de VM's.",
                           "Bring your entire VMware vSphere environment into System Center Operations Manager: inventory, health, vCenter alarms and performance data, from one Windows server, with no agents on the ESXi hosts or in the VMs.")}</p>
        <div class="cluster"><span class="status status--progress">{t("Testfase", "Test phase")}</span><span class="tag">SCOM 2019 · 2022 · 2025</span><span class="tag">vCenter 8.0 U1+</span></div>
        <div class="cluster">
          <a class="btn btn--primary" href="{TRIAL_FORM}" target="_blank" rel="noopener">{t("Vraag een proeflicentie aan", "Request a trial licence")} {icon('arrow-up-right', 'arrow')}</a>
          <a class="btn btn--secondary" href="{REPO}" target="_blank" rel="noopener">{t("Bekijk op GitHub", "View on GitHub")}</a>
        </div>
      </div>
      <div class="stack">
        <div class="board-stats" style="grid-template-columns: repeat(2, 1fr)">
          <div class="stat"><b>47</b><span>{t("monitors", "monitors")}</span></div>
          <div class="stat"><b>35</b><span>{t("prestatietellers", "performance counters")}</span></div>
          <div class="stat"><b>5 min</b><span>{t("verzamelinterval", "collection interval")}</span></div>
          <div class="stat"><b>30 {t("dagen", "days")}</b><span>{t("gratis proefperiode", "free trial")}</span></div>
        </div>
        <ul class="contact-list">
          <li><span class="app-icon">{icon('upload')}</span><span><small>{t("Laatste release", "Latest release")}</small><a href="{DOWNLOAD}">BPIT.VMware.zip</a></span></li>
          <li><span class="app-icon">{icon('file-text')}</span><span><small>{t("Documentatie (Engels, pdf)", "Documentation (PDF)")}</small><a href="{OVERVIEW_PDF}" target="_blank" rel="noopener">{t("Overzicht", "Overview")}</a> · <a href="{INSTALL_PDF}" target="_blank" rel="noopener">{t("Installatie- en licentiegids", "Installation and licensing guide")}</a></span></li>
          <li><span class="app-icon">{icon('refresh')}</span><span><small>{t("Release notes en eerdere versies", "Release notes and earlier versions")}</small><a href="{RELEASES}" target="_blank" rel="noopener">GitHub Releases</a></span></li>
        </ul>
      </div>
    </div>

    <div class="split">
      <div class="stack">
        <h3>{t("Wat het doet", "What it does")}</h3>
        <div class="rows rows--compact">{feature_rows}</div>
      </div>
      <div class="stack">
        <h3>{t("Vereisten", "Requirements")}</h3>
        <dl class="facts">{req_html}</dl>
        <h3 style="margin-top: var(--spacing-6)">{t("Aan de slag", "Getting started")}</h3>
        <ol class="numbered">
          <li>{t("Download de release en importeer de management packs in SCOM.", "Download the release and import the management packs into SCOM.")}</li>
          <li>{t("Registreer uw vCenter op de watcher node en maak het Run As-account aan.", "Register your vCenter on the watcher node and create the Run As account.")}</li>
          <li>{t("Vraag een proeflicentie van 30 dagen aan met de instance-UUID van uw vCenter.", "Request a 30-day trial licence with your vCenter's instance UUID.")}</li>
          <li>{t("Installeer de licentie. De eerste gezondheidsstatussen verschijnen binnen enkele minuten.", "Install the licence. The first health states appear within minutes.")}</li>
        </ol>
        <p class="supporting">{t("De licentie wordt lokaal gecontroleerd: het management pack contacteert BP IT Consulting of het internet niet, en stuurt geen data buiten uw netwerk.",
                                  "The licence is checked locally: the management pack does not contact BP IT Consulting or the internet, and sends no data outside your network.")}</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--muted" aria-labelledby="pricing">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">{t("Prijzen", "Pricing")}</span>
      <h2 id="pricing">{t("Eén licentie per vCenter", "One licence per vCenter")}</h2>
      <p class="lead">{t("Jaarabonnement per vCenter, volgens het aantal ESXi-hosts. Inbegrepen: alle nieuwe versies en support via e-mail (antwoord binnen 2 werkdagen).",
                         "A yearly subscription per vCenter, based on the number of ESXi hosts. Included: all new versions and support by e-mail (answer within 2 business days).")}</p>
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
        <p>{t("Installatie op afstand voor één management group en tot twee vCenters: controle van de vereisten, setup, import, licentie, overdracht en een opvolgcall na een week om drempels bij te stellen.",
              "Remote installation for one management group and up to two vCenters: requirements check, set-up, import, licence, a handover and a follow-up call after one week to tune thresholds.")}</p></div>
      </div>
    </div>
    <ul class="checklist checklist--muted" style="margin-top: var(--spacing-8)">
      <li>{icon('check-circle')}<span>{t("Extra productie-vCenter: 25 % korting · DR/standby-vCenter: 50 % korting · lab-vCenter (tot 4 hosts): gratis.",
                                         "Additional production vCenter: 25% off · DR/standby vCenter: 50% off · lab vCenter (up to 4 hosts): free.")}</span></li>
      <li>{icon('check-circle')}<span>{t("Eeuwigdurende licentie: 2,5 × de jaarprijs, eenmalig. Onderhoud vanaf het tweede jaar 20 % per jaar (optioneel).",
                                         "Perpetual licence: 2.5 × the yearly price, paid once. Maintenance from the second year at 20% per year (optional).")}</span></li>
      <li>{icon('check-circle')}<span>{t("Alle prijzen in euro, exclusief btw.", "All prices in euro, excluding VAT.")} <a href="{REPO}#pricing" target="_blank" rel="noopener">{t("Volledige prijsvoorwaarden", "Full pricing terms")}</a></span></li>
    </ul>
  </div>
</section>

<section class="section" aria-labelledby="experience-title">
  <div class="container split">
    <div class="stack">
      <span class="eyebrow">{t("Ervaring", "Experience")}</span>
      <h2 id="experience-title">{t("Monitoring in de praktijk", "Monitoring in practice")}</h2>
      <p class="text-secondary">{t("Een selectie van opdrachten rond System Center en SCOM.", "A selection of assignments around System Center and SCOM.")}</p>
      <div class="cluster" style="--cluster-gap: var(--spacing-2)">{stack_html}</div>
      <div><a class="btn btn--secondary btn--sm" href="{b.COMPANY['linkedin']}" target="_blank" rel="noopener">{icon('linkedin')} LinkedIn</a></div>
    </div>
    <div class="rows rows--compact">{exp_rows}</div>
  </div>
</section>
{b.page_blog.latest_block(c, ("scom-4", "squaredup-5"))}
{b.cta_band(c)}"""
    url = c.abs_url(c.key, c.lang)
    c.ld.append(b.service_node(
        c, t("Monitoring met SCOM", "Monitoring with SCOM"), "System Center Operations Manager consultancy",
        t("SCOM-implementatie, migratie naar SCOM 2022 en 2025, health checks, maatwerk management packs en SquaredUp-dashboards.",
          "SCOM implementation, migration to SCOM 2022 and 2025, health checks, custom management packs and SquaredUp dashboards."),
        offers={"@type": "Offer", "name": t("SCOM health check", "SCOM health check"), "price": "1950", "priceCurrency": "EUR",
                "url": f"{url}#health-check", "valueAddedTaxIncluded": False,
                "description": t("Vaste prijs voor één management group tot 500 agents, volledig op afstand.",
                                 "Fixed price for one management group up to 500 agents, fully remote.")}))
    c.ld.append({"@type": "SoftwareApplication", "@id": f"{url}#vmware-mp", "name": "BP IT VMware vSphere Management Pack for SCOM",
                 "applicationCategory": "BusinessApplication", "operatingSystem": "Windows Server",
                 "url": f"{url}#vmware", "publisher": {"@id": b.ORG_ID},
                 "offers": {"@type": "AggregateOffer", "lowPrice": "1200", "highPrice": "12000", "priceCurrency": "EUR", "offerCount": 6}})
    return b.layout(c, t("SCOM-consultant: monitoring met SCOM", "SCOM consultant: monitoring with SCOM"),
                    t("SCOM-consultant voor implementatie, migratie naar 2022 en 2025, health checks, management packs en SquaredUp-dashboards. Plus een VMware-management pack.",
                      "SCOM consultant for implementation, migration to 2022 and 2025, health checks, management packs and SquaredUp dashboards. Plus a VMware management pack."),
                    body)
