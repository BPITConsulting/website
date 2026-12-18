"""VMware page: the BP IT VMware vSphere Management Pack for SCOM (own product)."""
from __future__ import annotations

from icons import icon
from page_monitoring import REPO, DOWNLOAD, OVERVIEW_PDF, INSTALL_PDF, RELEASES, TRIAL_FORM, eur

b = None  # set by build.py to the running build module (shared LANG state)


def page_vmware(c: b.Ctx) -> str:
    t, e = b.t, b.e
    shots = [
        ("scom-active-alerts", t("Mockup in de stijl van de SCOM-console", "Mockup in the style of the SCOM console"), t("Actieve alerts", "Active alerts"),
         t("Elke alertnaam begint met \u201cVMware -\u201d. De beschrijving zegt wat er mis is en waarom, bijvoorbeeld dat een cluster zijn grootste host niet kan verliezen.",
           "Every alert name starts with \u201cVMware -\u201d. The description says what is wrong and why, for example that a cluster cannot lose its largest host.")),
        ("scom-esxi-hosts", t("Mockup in de stijl van de SCOM-console", "Mockup in the style of the SCOM console"), t("ESXi-hosts", "ESXi hosts"),
         t("De status van elke host, met cluster, ESXi-versie en build, hardwaremodel, CPU-cores en geheugen.",
           "The state of every host, with its cluster, ESXi version and build, hardware model, CPU cores and memory.")),
        ("dashboard-vsphere-overview", t("Mockup van een dashboard", "Mockup of a dashboard"), t("vSphere-overzicht", "vSphere overview"),
         t("Gezondheid per objecttype, CPU en geheugen per cluster, failovercapaciteit, de datastores met de minste vrije ruimte en de actieve alerts.",
           "Health per object type, CPU and memory per cluster, failover capacity, the datastores with the least free space and the active alerts.")),
        ("dashboard-cluster", t("Mockup van een dashboard", "Mockup of a dashboard"), t("Eén cluster", "One cluster"),
         t("De hosts van een cluster, de failovercapaciteit over 24 uur, geheugen en CPU per host, de virtuele machines en de alerts.",
           "The hosts of a cluster, its failover capacity over 24 hours, memory and CPU per host, its virtual machines and its alerts.")),
    ]
    shots_html = "".join(
        f'<figure class="shot" data-reveal><a href="{c.asset("img/vmware/" + k + ".webp")}" target="_blank" rel="noopener">'
        f'<img src="{c.asset("img/vmware/" + k + ".webp")}" width="2400" height="1350" loading="lazy" alt="{e(lab + ": " + title)}"></a>'
        f'<figcaption><span class="shot-label">{lab}</span><b>{title}</b><span>{txt}</span></figcaption></figure>'
        for k, lab, title, txt in shots)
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


    body = f"""
<section class="hero">
  <div class="container split">
    <div class="hero-copy">
      <span class="eyebrow">{t("Eigen product · Management pack voor SCOM", "In-house product · Management pack for SCOM")}</span>
      <h1 class="display">{t("VMware vSphere, <em>bewaakt in SCOM.</em>", "VMware vSphere, <em>monitored in SCOM.</em>")}</h1>
      <p class="lead">{t("Het BP IT VMware vSphere Management Pack brengt uw volledige vSphere-omgeving in System Center Operations Manager: inventaris, gezondheid, vCenter-alarmen en prestatiedata, vanaf één Windows-server, zonder agents op de ESXi-hosts of in de VM's.",
                         "The BP IT VMware vSphere Management Pack brings your entire vSphere environment into System Center Operations Manager: inventory, health, vCenter alarms and performance data, from one Windows server, with no agents on the ESXi hosts or in the VMs.")}</p>
      <div class="cluster">
        <a class="btn btn--primary" href="{TRIAL_FORM}" target="_blank" rel="noopener">{t("Vraag een proeflicentie aan", "Request a trial licence")} {icon('arrow-up-right', 'arrow')}</a>
        <a class="btn btn--secondary" href="{REPO}" target="_blank" rel="noopener">{t("Bekijk op GitHub", "View on GitHub")}</a>
      </div>
      <div class="cluster"><span class="status status--progress">{t("Testfase", "Test phase")}</span><span class="tag">SCOM 2019 · 2022 · 2025</span><span class="tag">vCenter 8.0 U1+</span><span class="tag">{t("30 dagen gratis", "30 days free")}</span></div>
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
  </div>
</section>

<section class="section section--muted" id="pricing" aria-labelledby="pricing-title">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">{t("Prijzen", "Pricing")}</span>
      <h2 id="pricing-title">{t("Eén licentie per vCenter", "One licence per vCenter")}</h2>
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


<section class="section" aria-labelledby="help-title">
  <div class="container">
    <div class="callout callout--accent" data-reveal>
      <span class="icon-tile">{icon('server')}</span>
      <div>
        <h2 id="help-title" style="font-size: var(--font-size-lg)">{t("Meer nodig dan VMware?", "Need more than VMware?")}</h2>
        <p>{t("Ik bouw ook management packs op maat, kijk bestaande SCOM-omgevingen na met een health check en migreer naar SCOM 2022 of 2025.",
              "I also build custom management packs, review existing SCOM environments with a health check and migrate to SCOM 2022 or 2025.")}</p>
      </div>
      <a class="btn btn--secondary" href="{c.url('monitoring')}">{t("Monitoring met SCOM", "Monitoring with SCOM")}</a>
    </div>
  </div>
</section>
{b.cta_band(c)}"""
    url = c.abs_url(c.key, c.lang)
    c.crumbs = [(t("Monitoring", "Monitoring"), c.abs_url("monitoring", c.lang))]
    c.crumb_name = t("VMware-management pack", "VMware management pack")
    c.ld.append({"@type": "SoftwareApplication", "@id": f"{url}#software", "name": "BP IT VMware vSphere Management Pack for SCOM",
                 "description": t("Management pack voor System Center Operations Manager dat VMware vSphere bewaakt: inventaris, 47 monitors, vCenter-alarmen en 35 prestatietellers, zonder agents op ESXi.",
                                  "Management pack for System Center Operations Manager that monitors VMware vSphere: inventory, 47 monitors, vCenter alarms and 35 performance counters, with no agents on ESXi."),
                 "applicationCategory": "BusinessApplication", "applicationSubCategory": "IT monitoring",
                 "operatingSystem": "Windows Server", "url": url, "downloadUrl": DOWNLOAD, "softwareHelp": OVERVIEW_PDF,
                 "publisher": {"@id": b.ORG_ID}, "author": {"@id": b.PERSON_ID},
                 "offers": {"@type": "AggregateOffer", "lowPrice": "1200", "highPrice": "12000", "priceCurrency": "EUR", "offerCount": 6,
                            "url": f"{url}#pricing"}})
    return b.layout(c, t("VMware-management pack voor SCOM", "VMware management pack for SCOM"),
                    t("VMware vSphere bewaken in SCOM: inventaris, 47 monitors, vCenter-alarmen en prestatiedata, zonder agents op ESXi. 30 dagen gratis te proberen.",
                      "Monitor VMware vSphere in SCOM: inventory, 47 monitors, vCenter alarms and performance data, with no agents on ESXi. Free 30-day trial."),
                    body)
