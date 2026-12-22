"""Monitoring page: System Center / SCOM services, health check and migration offers."""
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
        ("shield", t("Healthcheck & optimalisatie", "Health check & optimisation"),
         t("Best practices toepassen, alerting verbeteren en ruis wegwerken, zodat een melding betekent dat er iets moet gebeuren.",
           "Applying best practices, improving alerting and removing noise, so every alert actually matters.")),
        ("box", t("Maatwerk management packs", "Custom management packs"),
         t("Voor onderdelen zonder (goed) management pack: ik bouw het, test het in uw omgeving en houd het desgewenst actueel. "
           f'<a href="#maatwerk">Meer over maatwerk</a>',
           "For components without a (good) management pack: I build it, test it in your environment and, if you want, keep it up to date. "
           f'<a href="#maatwerk">More about custom work</a>')),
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
        <a class="btn btn--primary" href="#health-check">{t("Plan een healthcheck", "Book a health check")} {icon('arrow-right', 'arrow')}</a>
        <a class="btn btn--secondary" href="{c.url('vmware')}">{t("VMware-management pack", "VMware management pack")}</a>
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

<section class="section" aria-labelledby="vmware">
  <div class="container">
    <a class="card card--link vmware-teaser" href="{c.url('vmware')}" data-reveal>
      <span class="icon-tile">{icon('box')}</span>
      <span class="stack" style="--stack-gap: var(--spacing-2)">
        <span class="eyebrow">{t("Eigen product", "In-house product")}</span>
        <h2 id="vmware">BP IT VMware vSphere Management Pack</h2>
        <span class="text-secondary">{t("Uw volledige vSphere-omgeving in SCOM: inventaris, 47 monitors, vCenter-alarmen en prestatiedata, zonder agents op ESXi. Vanaf € 1.200 per vCenter per jaar, met een gratis proefperiode van 30 dagen.",
                                        "Your entire vSphere environment in SCOM: inventory, 47 monitors, vCenter alarms and performance data, with no agents on ESXi. From € 1,200 per vCenter per year, with a free 30-day trial.")}</span>
      </span>
      <span class="more">{t("Bekijk het management pack", "View the management pack")} {icon('arrow-right')}</span>
    </a>
    <a class="card card--link vmware-teaser" href="{c.url('veeam')}" data-reveal style="margin-top: var(--spacing-4)">
      <span class="icon-tile">{icon('database')}</span>
      <span class="stack" style="--stack-gap: var(--spacing-2)">
        <span class="eyebrow">{t("Eigen product · testfase", "In-house product · test phase")}</span>
        <h2 id="veeam">BP IT Veeam Backup &amp; Replication Management Pack</h2>
        <span class="text-secondary">{t("Back-upjobs, repositories, services en de Veeam-licentie in SCOM: 21 monitors, op de back-upserver zelf en met leesrechten. Nu in testfase, met een gratis proefperiode van 30 dagen.",
                                        "Backup jobs, repositories, services and the Veeam licence in SCOM: 21 monitors, on the backup server itself and read-only. Now in test phase, with a free 30-day trial.")}</span>
      </span>
      <span class="more">{t("Bekijk het management pack", "View the management pack")} {icon('arrow-right')}</span>
    </a>
    <a class="card card--link vmware-teaser" href="{c.url('cisco')}" data-reveal style="margin-top: var(--spacing-4)">
      <span class="icon-tile">{icon('plug')}</span>
      <span class="stack" style="--stack-gap: var(--spacing-2)">
        <span class="eyebrow">{t("Eigen product · testfase", "In-house product · test phase")}</span>
        <h2 id="cisco">BP IT Cisco Catalyst Center Management Pack</h2>
        <span class="text-secondary">{t("Catalyst Center en uw campusnetwerk in SCOM: switches, access points, wireless controllers en routers, met 15 monitors, P1-issues en prestatiedata, zonder agents. Vanaf € 2.400 per Catalyst Center per jaar, met een gratis proefperiode van 30 dagen.",
                                        "Catalyst Center and your campus network in SCOM: switches, access points, wireless controllers and routers, with 15 monitors, P1 issues and performance data, without agents. From € 2,400 per Catalyst Center per year, with a free 30-day trial.")}</span>
      </span>
      <span class="more">{t("Bekijk het management pack", "View the management pack")} {icon('arrow-right')}</span>
    </a>
  </div>
</section>

<section class="section" id="maatwerk" aria-labelledby="custom-title">
  <div class="container split">
    <div class="stack">
      <span class="eyebrow">{t("Maatwerk", "Custom work")}</span>
      <h2 id="custom-title">{t("Maatwerk management packs", "Custom management packs")}</h2>
      <p class="lead">{t("Een applicatie, appliance of dienst zonder management pack, of met een pack dat vooral ruis geeft? Ik bouw een management pack dat bewaakt wat voor uw team telt, en houd het desgewenst actueel.",
                         "An application, appliance or service without a management pack, or with one that mostly produces noise? I build a management pack that monitors what matters to your team, and keep it up to date if you want.")}</p>
      <ol class="numbered">
        <li>{t("Intake: welke onderdelen, welke storingen een alert moeten geven, en welke niet.", "Intake: which components, which failures should raise an alert, and which should not.")}</li>
        <li>{t("Bouw in Visual Studio en test in uw omgeving.", "Build in Visual Studio and test in your environment.")}</li>
        <li>{t("Ingebruikname en overdracht, met documentatie van monitors, drempels en overrides.", "Go-live and handover, with documentation of the monitors, thresholds and overrides.")}</li>
        <li>{t("Optioneel: onderhoud per jaar.", "Optional: yearly maintenance.")}</li>
      </ol>
      <p class="supporting">{t("Zo bouw ik ook mijn eigen management packs voor", "This is also how I build my own management packs for")} <a href="{c.url('vmware')}">VMware</a>, <a href="{c.url('veeam')}">Veeam</a> {t("en", "and")} <a href="{c.url('cisco')}">Cisco</a>.</p>
    </div>
    <article class="card offer" data-reveal>
      <span class="icon-tile">{icon('refresh')}</span>
      <h3>{t("Onderhoud (optioneel)", "Maintenance (optional)")}</h3>
      <p class="price-amount"><span>{t("Per jaar, prijs op aanvraag na de intake", "Per year, price on request after the intake")}</span></p>
      <ul class="checklist">
        <li>{icon('check-circle')}<span>{t("Aanpassingen wanneer de applicatie of SCOM een nieuwe versie krijgt", "Changes when the application or SCOM gets a new version")}</span></li>
        <li>{icon('check-circle')}<span>{t("Bijsturen van monitors en drempels die te veel of te weinig melden", "Tuning monitors and thresholds that alert too much or too little")}</span></li>
        <li>{icon('check-circle')}<span>{t("Nieuwe versies van het management pack", "New versions of the management pack")}</span></li>
        <li>{icon('check-circle')}<span>{t("Support via e-mail", "Support by e-mail")}</span></li>
      </ul>
      <div class="offer-note">
        <p><strong>{t("Stopt u met onderhoud?", "Stopping maintenance?")}</strong>
        {t("Het management pack blijft werken met de laatste versie die u kreeg. Support via e-mail en nieuwe versies stoppen dan.",
           "The management pack keeps working with the last version you received. Support by e-mail and new versions stop then.")}</p>
        <p><strong>{t("Hergebruik.", "Reuse.")}</strong>
        {t("Blijkt het management pack ook nuttig voor andere organisaties, dan mag ik het hergebruiken, zonder gegevens of namen uit uw omgeving. Verbeteringen die daaruit voortkomen, krijgt u met onderhoud ook.",
           "If the management pack turns out to be useful for other organisations too, I may reuse it, without any data or names from your environment. Improvements that come out of that reach you as well, with maintenance.")}</p>
      </div>
      <div>{b.book_button("intro", t("Bespreek uw idee", "Discuss your idea"), "btn--primary")}</div>
    </article>
  </div>
</section>

<section class="section section--muted" aria-labelledby="services-title">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">{t("Diensten", "Services")}</span>
      <h2 id="services-title">{t("SCOM-expertise, van opzet tot dagelijkse werking", "SCOM expertise, from set-up to daily operation")}</h2>
    </div>
    <div class="grid">{service_cards}</div>
    <div class="zabbix-note" data-reveal>
      <span class="icon-tile">{icon('chart')}</span>
      <div class="stack" style="--stack-gap: var(--spacing-2)">
        <h3>{t("Geen System Center? Ook met Zabbix", "No System Center? Zabbix works too")}</h3>
        <p>{t("Voor Linux-servers, Odoo en webapplicaties gebruik ik Zabbix 7.0: agents die zelf naar buiten verbinden (geen open poort op uw server), een check van uw site elke minuut, en alerts per mail of als ticket in de Odoo Helpdesk.",
              "For Linux servers, Odoo and web applications I use Zabbix 7.0: agents that connect outward themselves (no open port on your server), a check of your site every minute, and alerts by mail or as a ticket in the Odoo Helpdesk.")}</p>
        <a class="case-link" href="{c.url('blog:zabbix-eigen-apps-bewaken-11')}">{t("Zo bewaak ik mijn eigen apps", "How I monitor my own apps")} {icon('arrow-right')}</a>
      </div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="offers-title">
  <div class="container stack" style="--stack-gap: var(--spacing-8)">
    <div class="section-head" style="margin-bottom: 0">
      <span class="eyebrow">{t("Aanbod", "Offers")}</span>
      <h2 id="offers-title">{t("Healthcheck of migratie: een duidelijk afgebakende opdracht", "Health check or migration: a clearly scoped assignment")}</h2>
      <p class="lead">{t("De twee vragen die ik het vaakst krijg, allebei volledig op afstand. De healthcheck heeft een vaste prijs; voor een migratie krijgt u na een kort intakegesprek een voorstel.",
                         "The two questions I get most often, both fully remote. The health check has a fixed price; for a migration you get a proposal after a short intake call.")}</p>
    </div>
    <div class="grid" style="--min-child: 22rem">
      <article class="card offer" id="health-check" data-reveal>
        <span class="icon-tile">{icon('shield')}</span>
        <h3>{t("SCOM-healthcheck", "SCOM health check")}</h3>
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
        <div>{b.book_button("health", t("Plan een gesprek over de healthcheck", "Book a call about the health check"), "btn--primary")}</div>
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
    <div class="cluster"><a class="btn btn--primary" href="{c.url('contact')}">{t("Vraag een voorstel aan", "Ask for a proposal")} {icon('arrow-right', 'arrow')}</a>
      {b.book_button("intro", t("Plan een kennismaking", "Book an introductory call"))}</div>
  </div>
</section>

<section class="section section--muted" aria-labelledby="experience-title">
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
{b.page_blog.latest_block(c, ("scom-4", "squaredup-5", "zabbix-7"))}
{b.cta_band(c, "monitoring")}"""
    url = c.abs_url(c.key, c.lang)
    c.ld.append(b.service_node(
        c, t("Monitoring met SCOM", "Monitoring with SCOM"), "System Center Operations Manager consultancy",
        t("SCOM-implementatie, migratie naar SCOM 2022 en 2025, healthchecks, maatwerk management packs en SquaredUp-dashboards.",
          "SCOM implementation, migration to SCOM 2022 and 2025, health checks, custom management packs and SquaredUp dashboards."),
        offers={"@type": "Offer", "name": t("SCOM-healthcheck", "SCOM health check"), "price": "1950", "priceCurrency": "EUR",
                "url": f"{url}#health-check", "valueAddedTaxIncluded": False,
                "description": t("Vaste prijs voor één management group tot 500 agents, volledig op afstand.",
                                 "Fixed price for one management group up to 500 agents, fully remote.")}))
    return b.layout(c, t("SCOM-consultant: monitoring met SCOM", "SCOM consultant: monitoring with SCOM"),
                    t("SCOM-consultant voor implementatie, migratie naar 2022 en 2025, healthchecks met vaste prijs, maatwerk management packs en SquaredUp-dashboards.",
                      "SCOM consultant for implementation, migration to 2022 and 2025, fixed-price health checks, custom management packs and SquaredUp dashboards."),
                    body)
