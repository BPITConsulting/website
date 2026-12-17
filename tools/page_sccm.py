"""Endpoint management page: Configuration Manager (SCCM/MECM), Intune and the infrastructure around it."""
from __future__ import annotations

from icons import icon

b = None  # set by build.py to the running build module (shared LANG state)


def page_sccm(c: b.Ctx) -> str:
    t = b.t
    services = [
        ("monitor", t("Uitrol van besturingssystemen", "Operating system deployment"),
         t("Eén gestandaardiseerde Windows-installatie per toesteltype, automatisch uitgerold via het netwerk: voor kantoor-pc's, laptops en ook kassasystemen.",
           "One standardised Windows build per device type, deployed automatically over the network: for office PCs, laptops and point-of-sale systems too.")),
        ("refresh", t("Updatebeheer", "Update management"),
         t("Doordachte updateflows voor clients en servers, met test- en productiegroepen en onderhoudsvensters, zodat updates tijdig én zonder verrassingen landen.",
           "Well-designed update flows for clients and servers, with test and production groups and maintenance windows, so updates land on time and without surprises.")),
        ("box", t("Softwaredistributie", "Software deployment"),
         t("Applicaties verpakken en verdelen, verplicht of via Software Center, met opvolging van wat waar geïnstalleerd is.",
           "Packaging and distributing applications, required or through Software Center, with a clear view of what is installed where.")),
        ("layers", t("Windows-migraties", "Windows migrations"),
         t("Gestructureerde overstap naar een nieuwe Windows-versie: aanpak, pilot, uitrol in golven en opvolging tot het laatste toestel.",
           "A structured move to a new Windows version: approach, pilot, roll-out in waves and follow-up until the last device.")),
        ("cloud", t("Intune & co-management", "Intune & co-management"),
         t("Toestellen beheren vanuit de cloud met Microsoft Intune, alleen of samen met Configuration Manager, voor wie hybride of volledig cloud wil werken.",
           "Managing devices from the cloud with Microsoft Intune, on its own or together with Configuration Manager, for hybrid or cloud-only organisations.")),
        ("chart", t("Rapportering & compliance", "Reporting & compliance"),
         t("Rapporten en dashboards over updatestatus, software en hardware, zodat u op elk moment weet hoe uw toestellen ervoor staan.",
           "Reports and dashboards on update status, software and hardware, so you always know where your devices stand.")),
    ]
    service_cards = "".join(
        f'<article class="card" data-reveal style="--reveal-delay:{(i % 3) * 80}ms"><span class="icon-tile">{icon(ic)}</span>'
        f'<h3>{a}</h3><p>{d}</p></article>'
        for i, (ic, a, d) in enumerate(services)
    )

    infra = [
        (t("Interne PKI", "Internal PKI"),
         t("Een eigen certificaatautoriteit (Active Directory Certificate Services) voor HTTPS-communicatie in Configuration Manager, servers en interne toepassingen.",
           "Your own certificate authority (Active Directory Certificate Services) for HTTPS communication in Configuration Manager, servers and internal applications.")),
        (t("Windows Server & Active Directory", "Windows Server & Active Directory"),
         t("Group Policy, WSUS en WDS, en het uitrollen van nieuwe virtuele servers.",
           "Group Policy, WSUS and WDS, and deploying new virtual servers.")),
        (t("Back-up met DPM", "Backup with DPM"),
         t("Opzet en onderhoud van System Center Data Protection Manager, zodat herstel betrouwbaar werkt.",
           "Setting up and maintaining System Center Data Protection Manager, so restores work reliably.")),
        (t("Automatisatie", "Automation"),
         t("PowerShell en MDT om terugkerend werk te automatiseren.",
           "PowerShell and MDT to automate recurring work.")),
        (t("Monitoring", "Monitoring"),
         t("Wie SCCM heeft, heeft vaak ook SCOM. Alles over monitoring vindt u op de <a href=\"{url}\">monitoringpagina</a>.",
           "If you run SCCM, you often run SCOM too. Everything about monitoring is on the <a href=\"{url}\">monitoring page</a>.").replace("{url}", c.url("monitoring"))),
    ]
    infra_rows = "".join(f'<div class="row"><h3>{a}</h3><p>{d}</p></div>' for a, d in infra)

    steps = [
        (t("Analyse", "Analysis"), t("Uw toestellen, netwerk, locaties en noden in kaart: wat moet beheerd worden, en hoe streng?",
                                     "Mapping your devices, network, sites and needs: what must be managed, and how strictly?")),
        (t("Ontwerp", "Design"), t("Architectuur, collecties, updateflows en de keuze tussen Configuration Manager, Intune of beide.",
                                   "Architecture, collections, update flows and the choice between Configuration Manager, Intune or both.")),
        (t("Opbouw & pilot", "Build & pilot"), t("Inrichting en een test op een kleine groep toestellen, voor de echte uitrol start.",
                                                 "Set-up and a test on a small group of devices, before the real roll-out starts.")),
        (t("Uitrol", "Roll-out"), t("Gefaseerd, in golven, met opvolging van elk toestel dat niet meteen meewil.",
                                    "In phases and waves, following up every device that doesn't cooperate straight away.")),
        (t("Overdracht & nazorg", "Handover & aftercare"), t("Documentatie, kennisoverdracht aan uw team en ondersteuning wanneer u ze nodig hebt.",
                                                             "Documentation, knowledge transfer to your team and support when you need it.")),
    ]
    step_html = "".join(
        f'<div class="step" data-reveal style="--reveal-delay:{i * 80}ms"><h3>{a}</h3><p>{d}</p></div>'
        for i, (a, d) in enumerate(steps)
    )

    experience = [
        (t("Retailketen", "Retail chain"), t("Sinds 2024", "Since 2024"),
         t("Volledige Configuration Manager-omgeving opgezet: uitrol van Windows op back-office-pc's en kassasystemen, updateflows voor clients en servers, softwaredistributie en rapportering, plus een interne PKI.",
           "Set up a complete Configuration Manager environment: Windows deployment for back-office PCs and point-of-sale systems, update flows for clients and servers, software deployment and reporting, plus an internal PKI.")),
        (t("Internationale retailgroep", "International retail group"), t("Sinds 2021", "Since 2021"),
         t("Ondersteuning van het interne team rond SCCM, naast SCOM en SquaredUp.",
           "Supporting the internal team on SCCM, alongside SCOM and SquaredUp.")),
        (t("Diverse klanten", "Various clients"), t("Sinds 2019", "Since 2019"),
         t("Consultancy rond SCCM: health checks, verbetering van bestaande omgevingen en opzet van nieuwe.",
           "SCCM consultancy: health checks, improving existing environments and setting up new ones.")),
        ("RealDolmen", "2010 – 2019",
         t("SCCM-implementaties met nazorg en 3e-lijnsupport voor omgevingen tot 2.000+ endpoints, uitrol van Windows 7 en Office 2010, en de aanpak, presales en workshops voor Windows 10-migraties.",
           "SCCM implementations with aftercare and third-line support for environments up to 2,000+ endpoints, Windows 7 and Office 2010 roll-outs, and the approach, presales and workshops for Windows 10 migrations.")),
    ]
    exp_rows = "".join(f'<div class="row"><h3>{a}</h3><p>{d}</p><span class="tag">{when}</span></div>' for a, when, d in experience)

    stack = ["Configuration Manager (SCCM / MECM)", "Intune", "Windows 10 / 11", "Windows Server", "Active Directory", "Group Policy",
             "WSUS", "WDS", "MDT", "AD CS (PKI)", "DPM", "PowerShell", "Azure"]
    stack_html = "".join(f'<span class="tag">{s}</span>' for s in stack)

    body = f"""
<section class="hero">
  <div class="container split">
    <div class="hero-copy">
      <span class="eyebrow">{t("Endpointbeheer · Configuration Manager & Intune", "Endpoint management · Configuration Manager & Intune")}</span>
      <h1 class="display">{t("Elke pc, laptop en kassa <em>up-to-date en onder controle.</em>", "Every PC, laptop and till <em>up to date and under control.</em>")}</h1>
      <p class="lead">{t("Al meer dan 15 jaar richt ik Microsoft Configuration Manager (SCCM) in: Windows uitrollen, updates en software verdelen, en rapporteren, van enkele tientallen tot duizenden toestellen. Vandaag ook met Intune, vanuit de cloud.",
                         "For more than 15 years I have been setting up Microsoft Configuration Manager (SCCM): deploying Windows, distributing updates and software, and reporting, from a few dozen to thousands of devices. Today with Intune too, from the cloud.")}</p>
      <div class="cluster">
        <a class="btn btn--primary" href="{c.url('contact')}">{t("Neem contact op", "Get in touch")} {icon('arrow-right', 'arrow')}</a>
        <a class="btn btn--secondary" href="#diensten">{t("Bekijk de diensten", "See the services")}</a>
      </div>
    </div>
    <div class="board" aria-hidden="true">
      <div class="board-inner">
        <div class="board-head"><strong>{t("Uitrol · deze week", "Deployments · this week")}</strong><span class="tag">Configuration Manager</span></div>
        <div class="board-rows">
          <div class="board-row"><span class="app-icon">{icon('monitor')}</span><span><b>Windows 11 24H2</b><small>{t("Kassa's, golf 2", "Tills, wave 2")}</small></span><span class="status status--progress">92 %</span></div>
          <div class="board-row"><span class="app-icon">{icon('refresh')}</span><span><b>{t("Updates december", "December updates")}</b><small>{t("Servers, onderhoudsvenster zondag", "Servers, Sunday maintenance window")}</small></span><span class="status status--live">{t("Conform", "Compliant")}</span></div>
          <div class="board-row"><span class="app-icon">{icon('box')}</span><span><b>Microsoft 365 Apps</b><small>{t("Back-office-pc's", "Back-office PCs")}</small></span><span class="status status--live">{t("Geïnstalleerd", "Installed")}</span></div>
          <div class="board-row"><span class="app-icon">{icon('key')}</span><span><b>{t("Clientcertificaten", "Client certificates")}</b><small>{t("3 toestellen zonder geldig certificaat", "3 devices without a valid certificate")}</small></span><span class="status status--warning">{t("Actie", "Action")}</span></div>
        </div>
        <div class="board-stats">
          <div class="stat"><b>2.000+</b><span>{t("endpoints per omgeving", "endpoints per environment")}</span></div>
          <div class="stat"><b>15+</b><span>{t("jaar ervaring", "years of experience")}</span></div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section--muted" aria-labelledby="diensten">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">{t("Diensten", "Services")}</span>
      <h2 id="diensten">{t("Alles rond het beheer van uw toestellen", "Everything around managing your devices")}</h2>
    </div>
    <div class="grid">{service_cards}</div>
    <div class="callout callout--accent" data-reveal style="margin-top: var(--spacing-8)">
      <span class="icon-tile">{icon('shield')}</span>
      <div><h3>{t("Nog Windows 10-toestellen in gebruik?", "Still running Windows 10 devices?")}</h3>
      <p>{t("Sinds 14 oktober 2025 krijgt Windows 10 geen gratis beveiligingsupdates meer. Met Configuration Manager of Intune brengt u alle toestellen gecontroleerd naar Windows 11, en ziet u meteen welke hardware dat niet aankan.",
            "Since 14 October 2025, Windows 10 no longer gets free security updates. With Configuration Manager or Intune you move every device to Windows 11 in a controlled way, and see straight away which hardware can't make the jump.")}</p></div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="infra-title">
  <div class="container split">
    <div class="stack">
      <span class="eyebrow">{t("Infrastructuur", "Infrastructure")}</span>
      <h2 id="infra-title">{t("En alles wat erbij hoort", "And everything that comes with it")}</h2>
      <p class="text-secondary">{t("Endpointbeheer staat niet los van de rest van uw Microsoft-omgeving. Ook die onderdelen zet ik op en onderhoud ik.",
                                    "Endpoint management doesn't stand on its own. I also set up and maintain the rest of your Microsoft environment.")}</p>
    </div>
    <div class="rows rows--compact">{infra_rows}</div>
  </div>
</section>

<section class="section section--muted" aria-labelledby="approach-title">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">{t("Aanpak", "Approach")}</span>
      <h2 id="approach-title">{t("Van analyse tot nazorg", "From analysis to aftercare")}</h2>
      <p class="lead">{t("Voor een nieuwe omgeving, een migratie of een health check van wat er al staat.",
                         "For a new environment, a migration or a health check of what you already have.")}</p>
    </div>
    <div class="steps">{step_html}</div>
  </div>
</section>

<section class="section" aria-labelledby="experience-title">
  <div class="container split">
    <div class="stack">
      <span class="eyebrow">{t("Ervaring", "Experience")}</span>
      <h2 id="experience-title">{t("Endpointbeheer in de praktijk", "Endpoint management in practice")}</h2>
      <p class="text-secondary">{t("Een selectie van opdrachten rond Configuration Manager.", "A selection of assignments around Configuration Manager.")}</p>
      <div class="cluster" style="--cluster-gap: var(--spacing-2)">{stack_html}</div>
      <div class="cluster" style="--cluster-gap: var(--spacing-2)">
        <a class="btn btn--secondary btn--sm" href="{c.asset(t('docs/cv-bert-pinoy-nl.pdf', 'docs/cv-bert-pinoy.pdf'))}" download="CV Bert Pinoy.pdf" type="application/pdf">{icon('download')} {t("Download mijn cv", "Download my CV")}</a>
        <a class="btn btn--secondary btn--sm" href="{b.COMPANY['linkedin']}" target="_blank" rel="noopener">{icon('linkedin')} LinkedIn</a>
      </div>
    </div>
    <div class="rows rows--compact">{exp_rows}</div>
  </div>
</section>
{b.page_blog.latest_block(c, ("squaredup-5",))}
{b.cta_band(c, "sccm")}"""
    c.ld.append(b.service_node(
        c, t("Endpointbeheer met SCCM en Intune", "Endpoint management with SCCM and Intune"), "Microsoft Configuration Manager and Intune consultancy",
        t("Uitrol van Windows, updatebeheer, softwaredistributie, Windows 11-migraties, co-management met Intune en rapportering.",
          "Windows deployment, update management, software deployment, Windows 11 migrations, co-management with Intune and reporting.")))
    return b.layout(c, t("SCCM- & Intune-consultant: endpointbeheer", "SCCM & Intune consultant: endpoint management"),
                    t("SCCM- en Intune-consultant: Windows-uitrol, updatebeheer, softwaredistributie, Windows 11-migraties en rapportering voor pc's, laptops en kassa's.",
                      "SCCM and Intune consultant: Windows deployment, update management, software deployment, Windows 11 migrations and reporting for PCs, laptops and tills."),
                    body)
