"""Veeam page: the BP IT Veeam Backup & Replication Management Pack for SCOM (own product, test phase)."""
from __future__ import annotations

from icons import icon

b = None  # set by build.py to the running build module (shared LANG state)

TRIAL_MAIL = "mailto:hello@bpitconsulting.be?subject=Veeam%20management%20pack%3A%20proeflicentie"


def page_veeam(c: b.Ctx) -> str:
    t = b.t
    shots = [
        ("scom-active-alerts", t("Mockup in de stijl van de SCOM-console", "Mockup in the style of the SCOM console"), t("Actieve alerts", "Active alerts"),
         t("Alerts voor jobs, repositories en proxies, met in de beschrijving het resultaat van de laatste run en de foutmelding van Veeam.",
           "Alerts for jobs, repositories and proxies, with the result of the last run and the Veeam error message in the description.")),
        ("scom-jobs", t("Mockup in de stijl van de SCOM-console", "Mockup in the style of the SCOM console"), t("Back-upjobs", "Backup jobs"),
         t("De status van elke job, met jobtype, workload, repository en beschrijving.",
           "The state of every job, with its job type, workload, repository and description.")),
        ("dashboard-veeam-overview", t("Mockup van een dashboard", "Mockup of a dashboard"), t("Veeam-overzicht", "Veeam overview"),
         t("Gezondheid per objecttype, het aantal lopende jobs, de repositories met de minste vrije ruimte, het laatste resultaat per job en de actieve alerts.",
           "Health per object type, the number of running jobs, the repositories with the least free space, the last result per job and the active alerts.")),
        ("dashboard-repositories", t("Mockup van een dashboard", "Mockup of a dashboard"), t("Repositories", "Repositories"),
         t("Vrije ruimte per repository, nu en over zeven dagen, met capaciteit en beschikbaarheid.",
           "Free space per repository, now and over seven days, with capacity and availability.")),
    ]
    shots_html = "".join(
        f'<figure class="shot" data-reveal><a href="{c.asset("img/veeam/" + k + ".webp")}" data-lightbox>'
        f'<img src="{c.asset("img/veeam/" + k + ".webp")}" width="2400" height="1350" loading="lazy" alt="{b.e(lab + ": " + title)}"></a>'
        f'<figcaption><span class="shot-label">{lab}</span><b>{title}</b><span>{txt}</span></figcaption></figure>'
        for k, lab, title, txt in shots)
    features = [
        (t("Inventaris", "Inventory"),
         t("De back-upserver met zijn versie, de back-upjobs, de repositories en de proxies. Elke job is een eigen object in SCOM, met een eigen status, eigen alerts en onderhoudsmodus.",
           "The backup server with its version, the backup jobs, the repositories and the proxies. Every job is an object of its own in SCOM, with its own state, alerts and maintenance mode.")),
        (t("Back-upjobs", "Backup jobs"),
         t("Per job: het laatste resultaat (waarschuwing of mislukt), of de job op tijd gelopen heeft volgens zijn eigen schema, ook als hij na een andere job start, en of hij te lang loopt. Het alert sluit vanzelf na de volgende geslaagde run.",
           "Per job: the last result (warning or failed), whether the job ran on time according to its own schedule, also when it starts after another job, and whether it runs too long. The alert closes by itself after the next successful run.")),
        (t("Repositories", "Repositories"),
         t("Vrije ruimte (waarschuwing onder 15 %, kritiek onder 5 %) en of de repository online is.",
           "Free space (warning below 15%, critical below 5%) and whether the repository is online.")),
        (t("Back-upserver", "Backup server"),
         t("De 10 kernservices van Veeam, de REST API en zijn certificaat, en de Veeam-licentie: status, vervaldatum en gebruikte instances.",
           "The 10 core Veeam services, the REST API and its certificate, and the Veeam licence: state, expiry date and instances used.")),
        (t("Prestatiedata", "Performance data"),
         t("Vrije ruimte per repository in % en GB, lopende jobs en gebruikte licentie-instances, voor rapporten en dashboards, bijvoorbeeld in SquaredUp.",
           "Free space per repository in % and GB, running jobs and licence instances used, for reports and dashboards, for example in SquaredUp.")),
        (t("Licht en alleen-lezen", "Light and read-only"),
         t("Het management pack draait op de back-upserver zelf en leest Veeam via de REST API op localhost: geen watcher node, geen firewallregel. Eén meting om de 5 minuten voedt alle monitors samen. Het wijzigt niets in Veeam.",
           "The management pack runs on the backup server itself and reads Veeam through the REST API on localhost: no watcher node, no firewall rule. One collection every 5 minutes feeds all monitors together. It changes nothing in Veeam.")),
    ]
    feature_rows = "".join(f'<div class="row"><h3>{a}</h3><p>{d}</p></div>' for a, d in features)

    reqs = [
        ("Veeam", t("Veeam Backup & Replication 12.3 of later", "Veeam Backup & Replication 12.3 or later")),
        ("SCOM", "SCOM 2019, 2022 " + t("of", "or") + " 2025"),
        (t("Agent", "Agent"), t("SCOM-agent op de Veeam-back-upserver, met Windows PowerShell 5.1", "SCOM agent on the Veeam backup server, with Windows PowerShell 5.1")),
        (t("Netwerk", "Network"), t("Geen extra regels: alles via localhost", "No extra rules: everything over localhost")),
        (t("Serviceaccount", "Service account"), t("Veeam-account met de rol Veeam Backup Viewer, als SCOM Run As-account", "Veeam account with the Veeam Backup Viewer role, as a SCOM Run As account")),
    ]
    req_html = "".join(f"<div><dt>{a}</dt><dd>{d}</dd></div>" for a, d in reqs)

    alerts = [
        (t("Back-upjob", "Backup job"), t("Laatste run mislukt of met waarschuwing · niet op tijd gelopen · loopt te lang",
                                          "Last run failed or with a warning · did not run on time · running too long")),
        ("Repository", t("Weinig vrije ruimte · offline", "Low on free space · offline")),
        (t("Back-upserver", "Backup server"), t("Service gestopt · REST API niet bereikbaar · certificaat vervalt",
                                                "Service stopped · REST API not reachable · certificate expires")),
        (t("Veeam-licentie", "Veeam licence"), t("Verlopen of ongeldig · vervalt binnenkort · instances bijna op",
                                                 "Expired or invalid · expires soon · instances nearly used up")),
    ]
    alert_html = "".join(f"<div><dt>{a}</dt><dd>{d}</dd></div>" for a, d in alerts)

    body = f"""
<section class="hero">
  <div class="container split">
    <div class="hero-copy">
      <span class="eyebrow">{t("Eigen product · Management pack voor SCOM", "In-house product · Management pack for SCOM")}</span>
      <h1 class="display">{t("Veeam-back-ups, <em>bewaakt in SCOM.</em>", "Veeam backups, <em>monitored in SCOM.</em>")}</h1>
      <p class="lead">{t("Het BP IT Veeam Backup & Replication Management Pack bewaakt uw back-upserver, back-upjobs en repositories in System Center Operations Manager. Het draait op de back-upserver zelf en leest Veeam alleen uit, met een account met leesrechten.",
                         "The BP IT Veeam Backup & Replication Management Pack monitors your backup server, backup jobs and repositories in System Center Operations Manager. It runs on the backup server itself and only reads Veeam, with a read-only account.")}</p>
      <div class="cluster">
        <a class="btn btn--primary" href="{TRIAL_MAIL}">{t("Vraag een proeflicentie aan", "Request a trial licence")} {icon('arrow-right', 'arrow')}</a>
        <a class="btn btn--secondary" href="#features">{t("Wat het doet", "What it does")}</a>
      </div>
      <div class="cluster"><span class="status status--progress">{t("Testfase", "Test phase")}</span><span class="tag">SCOM 2019 · 2022 · 2025</span><span class="tag">Veeam B&amp;R 12.3+</span><span class="tag">{t("30 dagen gratis", "30 days free")}</span></div>
    </div>
    <div class="stack" style="--stack-gap: var(--spacing-2)">
    <div class="board" aria-hidden="true">
      <div class="board-inner">
        <div class="board-head"><strong>Veeam · {t("gezondheid", "health")}</strong><span class="tag">SCOM</span></div>
        <div class="board-rows">
          <div class="board-row"><span class="app-icon">{icon('server')}</span><span><b>{t("Back-upserver", "Backup server")}</b><small>{t("Services en REST API", "Services and REST API")}</small></span><span class="status status--live">{t("Gezond", "Healthy")}</span></div>
          <div class="board-row"><span class="app-icon">{icon('refresh')}</span><span><b>{t("Back-upjob Fileservers", "Backup job File servers")}</b><small>{t("Laatste run geslaagd", "Last run successful")}</small></span><span class="status status--live">{t("Gezond", "Healthy")}</span></div>
          <div class="board-row"><span class="app-icon">{icon('database')}</span><span><b>Repository REPO-02</b><small>{t("12 % vrije ruimte", "12% free space")}</small></span><span class="status status--warning">{t("Waarschuwing", "Warning")}</span></div>
          <div class="board-row"><span class="app-icon">{icon('key')}</span><span><b>{t("Veeam-licentie", "Veeam licence")}</b><small>{t("Vervalt binnen 25 dagen", "Expires in 25 days")}</small></span><span class="status status--warning">{t("Waarschuwing", "Warning")}</span></div>
        </div>
      </div>
    </div>
    <p class="board-note">{t("Voorbeeld met fictieve gegevens", "Example with fictitious data")}</p>
    </div>
  </div>
</section>

<section class="section section--muted" id="features" aria-labelledby="features-title">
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
          <li>{t("Maak in Veeam een account aan met de rol Veeam Backup Viewer.", "Create an account in Veeam with the Veeam Backup Viewer role.")}</li>
          <li>{t("Vraag een proeflicentie van 30 dagen aan met de licentie-ID van uw back-upserver, en installeer ze op die server.", "Request a 30-day trial licence with your backup server's licence ID, and install it on that server.")}</li>
          <li>{t("Importeer de vier management packs en koppel het Veeam-account als Run As-account aan het profiel van het management pack.", "Import the four management packs and link the Veeam account as a Run As account to the management pack's profile.")}</li>
          <li>{t("Binnen enkele uren verschijnen de back-upserver, de jobs en de repositories in SCOM.", "Within a few hours the backup server, the jobs and the repositories appear in SCOM.")}</li>
        </ol>
        <p class="supporting">{t("De licentie wordt lokaal gecontroleerd: het management pack contacteert BP IT Consulting of het internet niet, en stuurt geen data buiten uw netwerk.",
                                  "The licence is checked locally: the management pack does not contact BP IT Consulting or the internet, and sends no data outside your network.")}</p>
      </div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="alerts-title">
  <div class="container split">
    <div class="stack">
      <span class="eyebrow">Alerts</span>
      <h2 id="alerts-title">{t("Waarvoor u een alert krijgt", "What you get an alert for")}</h2>
      <p class="text-secondary">{t("Elke alertnaam begint met \u201cVeeam Backup\u201d, zodat u er in SCOM en SquaredUp eenvoudig op kan filteren. Drempels zijn per monitor aan te passen met overrides.",
                                   "Every alert name starts with \u201cVeeam Backup\u201d, so you can easily filter on it in SCOM and SquaredUp. Thresholds can be changed per monitor with overrides.")}</p>
      <div class="board-stats" style="grid-template-columns: repeat(2, 1fr)">
        <div class="stat"><b>21</b><span>{t("monitors", "monitors")}</span></div>
        <div class="stat"><b>5</b><span>{t("prestatietellers", "performance counters")}</span></div>
        <div class="stat"><b>5 min</b><span>{t("verzamelinterval", "collection interval")}</span></div>
        <div class="stat"><b>30 {t("dagen", "days")}</b><span>{t("gratis proefperiode", "free trial")}</span></div>
      </div>
    </div>
    <dl class="facts">{alert_html}</dl>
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

<section class="section section--muted" id="availability" aria-labelledby="availability-title">
  <div class="container split">
    <div class="stack">
      <span class="eyebrow">{t("Beschikbaarheid", "Availability")}</span>
      <h2 id="availability-title">{t("In testfase", "In test phase")}</h2>
      <p class="text-secondary">{t("Versie 0.2 draait sinds december 2026 bij een eerste klant. Het management pack is nog niet publiek te downloaden: wilt u het testen, dan bezorg ik u de release en een proeflicentie van 30 dagen.",
                                   "Version 0.2 has been running at a first customer since December 2026. The management pack cannot be downloaded publicly yet: if you want to test it, I will send you the release and a 30-day trial licence.")}</p>
      <div class="cluster"><a class="btn btn--primary" href="{TRIAL_MAIL}">{t("Vraag een proeflicentie aan", "Request a trial licence")}</a></div>
    </div>
    <div class="stack">
      <h3>{t("Gepland voor volgende versies", "Planned for later versions")}</h3>
      <ul class="checklist">
        <li>{icon('check-circle')}<span>{t("Andere jobtypes: backup copy, agent, file share, tape, SureBackup en replicatie", "Other job types: backup copy, agent, file share, tape, SureBackup and replication")}</span></li>
        <li>{icon('check-circle')}<span>{t("Scale-out repositories", "Scale-out repositories")}</span></li>
        <li>{icon('check-circle')}<span>{t("Managed servers", "Managed servers")}</span></li>
      </ul>
      <p class="supporting">{t("Prijzen volgen bij de eerste publieke versie.", "Pricing will follow with the first public version.")}</p>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="help-title">
  <div class="container">
    <div class="callout callout--accent" data-reveal>
      <span class="icon-tile">{icon('server')}</span>
      <div>
        <h2 id="help-title" style="font-size: var(--font-size-lg)">{t("Ook VMware in SCOM?", "VMware in SCOM too?")}</h2>
        <p>{t("Het VMware vSphere-management pack bewaakt vCenter, de ESXi-hosts, datastores en VM's, zonder agents op ESXi.",
              "The VMware vSphere management pack monitors vCenter, the ESXi hosts, datastores and VMs, with no agents on ESXi.")}</p>
      </div>
      <a class="btn btn--secondary" href="{c.url('vmware')}">{t("VMware-management pack", "VMware management pack")}</a>
    </div>
    <p class="supporting" style="margin-top: var(--spacing-6)">{t("Veeam is een merk van Veeam Software. Dit management pack is een eigen product van BP IT Consulting en is niet verbonden aan Veeam.",
                                                                 "Veeam is a trademark of Veeam Software. This management pack is an in-house product of BP IT Consulting and is not affiliated with Veeam.")}</p>
  </div>
</section>
{b.cta_band(c, "veeam")}"""
    url = c.abs_url(c.key, c.lang)
    c.crumbs = [(t("Monitoring", "Monitoring"), c.abs_url("monitoring", c.lang))]
    c.crumb_name = t("Veeam-management pack", "Veeam management pack")
    c.ld.append({"@type": "SoftwareApplication", "@id": f"{url}#software", "name": "BP IT Veeam Backup & Replication Management Pack for SCOM",
                 "description": t("Management pack voor System Center Operations Manager dat Veeam Backup & Replication bewaakt: back-upserver, back-upjobs, repositories en licentie, met 21 monitors.",
                                  "Management pack for System Center Operations Manager that monitors Veeam Backup & Replication: backup server, backup jobs, repositories and licence, with 21 monitors."),
                 "applicationCategory": "BusinessApplication", "applicationSubCategory": "IT monitoring",
                 "operatingSystem": "Windows Server", "url": url, "softwareVersion": "0.2",
                 "publisher": {"@id": b.ORG_ID}, "author": {"@id": b.PERSON_ID}})
    return b.layout(c, t("Veeam-management pack voor SCOM", "Veeam management pack for SCOM"),
                    t("Veeam Backup & Replication bewaken in SCOM: back-upjobs, repositories, services en licentie, met 21 monitors. Draait op de back-upserver zelf, met leesrechten.",
                      "Monitor Veeam Backup & Replication in SCOM: backup jobs, repositories, services and licence, with 21 monitors. Runs on the backup server itself, read-only."),
                    body)
