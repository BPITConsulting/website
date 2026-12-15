"""Mockup of a new homepage with two tracks (Odoo / System Center). Not part of the build.

Run: python3 tools/mockup_home.py  -> writes mockup-home.html in the repo root (not committed).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build as b  # noqa: E402
from icons import icon  # noqa: E402

b.LANG = "nl"
c = b.Ctx("home", "nl")
t = b.t

CSS = """
<style>
.tracks { display: grid; gap: var(--spacing-6); }
@media (min-width: 56rem) { .tracks { grid-template-columns: 1fr 1fr; } }
.track { display: flex; flex-direction: column; gap: var(--spacing-5); padding: clamp(var(--spacing-6), 3vw, var(--spacing-10)); }
.track-head { display: flex; gap: var(--spacing-4); align-items: center; }
.track-head .icon-tile { margin: 0; }
.track-for { font-size: var(--font-size-sm); color: var(--color-text-secondary); }
.track h3 { font-size: clamp(var(--font-size-xl), 3vw, var(--font-size-2xl)); letter-spacing: -0.02em; }
.track .checklist { gap: var(--spacing-2-5, 0.625rem); }
.track-foot { margin-top: auto; display: flex; flex-wrap: wrap; gap: var(--spacing-3); align-items: center; padding-top: var(--spacing-5); border-top: var(--border-width) solid var(--color-border); }
.track-foot .supporting { margin-left: auto; font-size: var(--font-size-sm); }
.track-price { display: flex; flex-wrap: wrap; align-items: baseline; gap: var(--spacing-2); padding: var(--spacing-3) var(--spacing-4); border-radius: var(--radius-element); background: var(--color-background-muted); font-size: var(--font-size-sm); }
.track-price b { font-size: var(--font-size-lg); white-space: nowrap; }
.boards { display: grid; gap: var(--spacing-4); }
.boards .board-inner { padding: var(--spacing-4); gap: var(--spacing-3); }
.board--offset { margin-inline-start: clamp(0px, 6vw, var(--spacing-12)); }
.others { display: grid; gap: var(--spacing-4); grid-template-columns: repeat(auto-fit, minmax(min(100%, 20rem), 1fr)); }
.other { display: grid; grid-template-columns: auto 1fr auto; gap: var(--spacing-4); align-items: center; }
.other .icon-tile { margin: 0; }
.other p { color: var(--color-text-secondary); font-size: var(--font-size-sm); }
.mock-note { position: sticky; top: 0; z-index: 50; background: #16181B; color: #fff; text-align: center; font-size: 13px; padding: 6px; }
</style>"""


def track(ic, label, title, lead, items, price, primary, secondary, foot):
    lis = "".join(f"<li>{icon('check-circle')}<span>{x}</span></li>" for x in items)
    return f"""
<article class="card track">
  <div class="track-head"><span class="icon-tile">{icon(ic)}</span><div><p class="track-for">{label}</p><h3>{title}</h3></div></div>
  <p>{lead}</p>
  <ul class="checklist">{lis}</ul>
  {price}
  <div class="track-foot">{primary}{secondary}<span class="supporting">{foot}</span></div>
</article>"""


odoo_track = track(
    "layers", "Voor kmo's", "Odoo-implementatie",
    "Eén platform voor verkoop, boekhouding, voorraad en projecten, ingericht zoals uw bedrijf werkt.",
    ["Analyse en inrichting op maat", "Peppol e-facturatie, verplicht sinds 2026", "Migratie vanuit Exact, Sage of SAP",
     "Opleiding en support met duidelijke SLA"],
    "",
    f'<a class="btn btn--primary btn--sm" href="{c.url("odoo")}">Odoo voor uw bedrijf {icon("arrow-right", "arrow")}</a>', "",
    "Officiële Odoo learning partner")

sc_track = track(
    "server", "Voor IT-teams", "System Center-expertise",
    "Meer dan 15 jaar ervaring met SCOM en SCCM, bij retailers, overheid en andere organisaties. Volledig op afstand.",
    ["SCOM-implementatie en migratie naar 2022 en 2025", "Maatwerk management packs en SquaredUp-dashboards",
     "Endpointbeheer met SCCM en Intune", "Eigen VMware vSphere-management pack voor SCOM"],
    f'<p class="track-price">SCOM health check <b>{b.page_monitoring.eur(1950)}</b> vaste prijs, excl. btw</p>',
    f'<a class="btn btn--primary btn--sm" href="{c.url("monitoring")}">Monitoring met SCOM {icon("arrow-right", "arrow")}</a>',
    f'<a class="btn btn--secondary btn--sm" href="{c.url("sccm")}">SCCM &amp; Intune</a>',
    "")

why = [
    ("users", "Eén aanspreekpunt", "U spreekt altijd met mij: van het eerste gesprek tot de support achteraf. Geen accountmanager, geen doorschuiven."),
    ("layers", "Software én infrastructuur", "Ik ken zowel de bedrijfssoftware als de servers, netwerken en monitoring eronder. Problemen los ik op waar ze ontstaan."),
    ("target", "Duidelijke afspraken", "Vaste prijzen waar het kan, zoals de SCOM health check. Werk in regie alleen na een heldere inschatting vooraf."),
]
why_html = "".join(f'<article class="card"><span class="icon-tile">{icon(i)}</span><h3>{a}</h3><p>{d}</p></article>' for i, a, d in why)

sc_exp = [
    ("Retailketen", "SCCM, SCOM en PKI", "Sinds 2024"),
    ("Internationale retailgroep", "SCOM en SquaredUp", "Sinds 2021"),
    ("Diverse klanten", "Migraties naar SCOM 2022 en 2025", "Sinds 2019"),
    ("RealDolmen", "SCCM- en SCOM-implementaties", "2010 – 2019"),
]
exp_rows = "".join(f'<div class="row"><h3>{a}</h3><p>{d}</p><span class="tag">{w}</span></div>' for a, d, w in sc_exp)

others = [
    ("life-buoy", "Support & SLA", "Supportabonnementen met vaste reactietijden.", c.url("faq", anchor="support")),
    ("printer", "3D-printen", "Upload uw STL- of 3MF-bestand, offerte binnen 24 uur.", c.url("print")),
]
others_html = "".join(
    f'<a class="card card--link other" href="{h}"><span class="icon-tile">{icon(i)}</span><div><h3>{a}</h3><p>{d}</p></div>{icon("arrow-right")}</a>'
    for i, a, d, h in others)

boards = f"""
<div class="boards" aria-hidden="true">
  <div class="board"><div class="board-inner">
    <div class="board-head"><strong>Odoo-omgeving</strong><span class="tag">Kmo</span></div>
    <div class="board-rows">
      <div class="board-row"><span class="app-icon">{icon('contact')}</span><span><b>Verkoop &amp; CRM</b><small>Van lead tot factuur</small></span><span class="status status--live">Live</span></div>
      <div class="board-row"><span class="app-icon">{icon('receipt')}</span><span><b>Boekhouding &amp; Peppol</b><small>E-facturen automatisch</small></span><span class="status status--live">Live</span></div>
    </div>
  </div></div>
  <div class="board board--offset"><div class="board-inner">
    <div class="board-head"><strong>SCOM-monitoring</strong><span class="tag">IT-team</span></div>
    <div class="board-rows">
      <div class="board-row"><span class="app-icon">{icon('server')}</span><span><b>Windows-servers</b><small>412 agents</small></span><span class="status status--live">Gezond</span></div>
      <div class="board-row"><span class="app-icon">{icon('cloud')}</span><span><b>VMware vSphere</b><small>3 vCenters</small></span><span class="status status--progress">1 waarschuwing</span></div>
    </div>
  </div></div>
</div>"""

body = f"""
<div class="mock-note">MOCKUP · nieuwe startpagina · niet online</div>
<section class="hero">
  <div class="container split">
    <div class="hero-copy">
      <span class="eyebrow">IT-consultant in Wevelgem</span>
      <h1 class="display">Software en systemen <em>die gewoon werken.</em></h1>
      <p class="lead">Ik ben Bert Pinoy. Ik help kmo's vooruit met Odoo, en IT-teams met System Center: monitoring met SCOM en endpointbeheer met SCCM en Intune.</p>
      <div class="cluster">
        <a class="btn btn--primary" href="#sporen">Bekijk wat ik doe {icon('arrow-right', 'arrow')}</a>
        <a class="btn btn--secondary" href="{c.url('contact')}">Neem contact op</a>
      </div>
      <div class="hero-meta">
        <span>{icon('check-circle')} Officiële Odoo learning partner</span>
        <span>{icon('check-circle')} 15+ jaar System Center</span>
        <span>{icon('check-circle')} Op afstand of ter plaatse</span>
      </div>
    </div>
    {boards}
  </div>
</section>

<section class="section section--muted" id="sporen" aria-labelledby="tracks-title">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">Diensten</span>
      <h2 id="tracks-title">Twee specialisaties, één aanspreekpunt</h2>
    </div>
    <div class="tracks">{odoo_track}{sc_track}</div>
    <div class="others" style="margin-top: var(--spacing-6)">{others_html}</div>
  </div>
</section>

<section class="section" aria-labelledby="why-title">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">Waarom BP IT Consulting</span>
      <h2 id="why-title">Technologie die voor u werkt, niet omgekeerd</h2>
    </div>
    <div class="grid">{why_html}</div>
  </div>
</section>

<section class="section section--muted" aria-labelledby="clients-title">
  <div class="container stack" style="--stack-gap: var(--spacing-12)">
    <div class="section-head">
      <span class="eyebrow">Klanten</span>
      <h2 id="clients-title">Zij gingen u reeds voor</h2>
    </div>
    <div class="stack" style="--stack-gap: var(--spacing-5)">
      <h3>Odoo-klanten</h3>
      {b.clients_grid(c)}
    </div>
    <div class="stack" style="--stack-gap: var(--spacing-5)">
      <h3>System Center-opdrachten</h3>
      <div class="rows rows--compact">{exp_rows}</div>
    </div>
  </div>
</section>

{b.page_blog.latest_block(c, ("scom-4", "squaredup-5", "odoo-6"))}
{b.cta_band(c).replace("Klaar om uw processen te vereenvoudigen?", "Een project of een vraag?").replace("Vertel ons waar het vandaag knelt. We bekijken samen waar de grootste winst zit, vrijblijvend.", "Vertel me waar het vandaag knelt, in uw bedrijf of in uw IT-omgeving. Ik bekijk graag vrijblijvend waar de grootste winst zit.")}"""

html = b.layout(c, "MOCKUP startpagina", "mockup", body).replace("</head>", CSS + "\n</head>")
out = b.ROOT / "mockup-home.html"
out.write_text(html, encoding="utf-8")
print("wrote", out)
