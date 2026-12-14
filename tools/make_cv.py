#!/usr/bin/env python3
"""Renders Bert's CV to assets/docs/cv-bert-pinoy.pdf (A4).

The content lives in this file. Client names are anonymised, as on the website.
Needs Playwright with Chromium (the Python package, or the Node.js one); run it by hand after
changing the CV, then commit the PDF:
    python3 tools/make_cv.py
"""
from __future__ import annotations

import html
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "docs" / "cv-bert-pinoy.pdf"
e = html.escape

NAME = "Bert Pinoy"
ROLE = "Infrastructure & System Engineer · Microsoft System Center specialist"
CONTACT = [
    ("Wevelgem, Belgium", None),
    ("+32 491 62 12 66", "tel:+32491621266"),
    ("hello@bpitconsulting.be", "mailto:hello@bpitconsulting.be"),
    ("www.bpitconsulting.be", "https://www.bpitconsulting.be"),
    ("linkedin.com/in/pinoyb", "https://www.linkedin.com/in/pinoyb/"),
]
PROFILE = ("Experienced Infrastructure & System Engineer with over 15 years of expertise in Microsoft System Center, "
           "Windows Server environments and cloud technologies. Strong track record in designing, implementing and "
           "optimising enterprise infrastructure for diverse industries. Skilled in monitoring, automation and "
           "migration projects, with a passion for delivering high-quality solutions and helping clients adopt new "
           "technologies efficiently.")

EXPERIENCE = [
    ("Freelance System Engineer", "Retail chain", "Oct 2024 – present", [
        "Set up an SCCM environment tailored to the business: operating system deployment for back-office PCs and POS systems, update flows for clients and servers, software deployment and reporting.",
        "Set up SCOM to monitor and visualise the critical parts of the environment, and used it to tackle recurring issues.",
        "Built an internal PKI; deployed new virtual servers; overall system engineering.",
    ]),
    ("Freelance Infrastructure Engineer", "International retail group", "Sep 2021 – present", [
        "Follow-up and optimisation of the existing SCOM environment: best practices and better alerting.",
        "SquaredUp dashboards tailored to the different stakeholders.",
        "Support for internal team members on SCCM, SCOM and SquaredUp; preparing the migration from SCOM 2019 to SCOM 2022.",
    ]),
    ("Freelance Infrastructure Engineer", "Trade union", "Oct 2019 – present", [
        "Managing and expanding the SCOM environment, including custom management packs authored in Visual Studio for components without a management pack of their own.",
        "Interactive SquaredUp dashboards that improved visibility for several IT teams.",
        "Migration from SCOM 2019 to SCOM 2022; integration of SCOM with TOPdesk; maintaining the SCDPM environment.",
    ]),
    ("Freelance System Center Consultant", "BP IT Consulting", "Oct 2019 – present", [
        "SCOM and SCCM consultancy for several customers: health checks, improving existing environments and setting up new ones.",
        "Author of the VMware vSphere management pack for SCOM (github.com/BPITConsulting/vmware-scom).",
    ]),
    ("Technical Consultant", "RealDolmen", "2018 – 2019", [
        "SCCM and SCOM implementations with aftercare and 3rd-line support, for environments up to 2,000+ endpoints and 500+ servers.",
        "Custom SCOM management packs; Windows 10 migration approach, presales documentation and customer workshops.",
        "Evaluated Microsoft technologies (Intune, Windows 10, System Center) for business development.",
    ]),
    ("System Engineer", "RealDolmen", "2013 – 2017", [
        "SCCM and SCOM implementations for small to enterprise-level clients.",
        "Presales and solution design for Windows 10 migrations, together with the sales teams.",
    ]),
    ("Junior System Engineer", "RealDolmen", "2010 – 2013", [
        "SCCM deployments and presales for Windows 7 / Office 2010 roll-outs.",
        "1st and 2nd line support for long-term sourcing projects in Windows Server environments.",
    ]),
    ("Internships & student jobs", "Barco, Kortrijk", "2006 – 2010", [
        "Electronics and logistics in a fast-paced environment.",
    ]),
]
EDUCATION = [
    ("Industrial Engineer ICT", "Hogeschool West-Vlaanderen (PIH), Kortrijk", "2006 – 2010",
     "Thesis: reuse of online video for alternate distribution channels"),
    ("Mathematics & Sciences", "Sint-Aloysius College, Menen", "2004 – 2006", ""),
]
SKILLS = [
    ("Microsoft System Center", "SCOM (2012–2022), SCCM (2007–CB), DPM, Orchestrator, Updates Publisher"),
    ("Monitoring", "Management pack authoring (Visual Studio), SquaredUp dashboards, TOPdesk integration"),
    ("Windows Server & AD", "2003–2019, Group Policy, WSUS, WDS, PKI"),
    ("Clients & cloud", "Windows XP–10, Office 2007–365, Intune, Azure"),
    ("Scripting & tools", "PowerShell, MDT, Windows Performance Toolkit"),
]
CERTS = [
    "Microsoft MCSE: Cloud Platform & Infrastructure",
    "Microsoft MCSA: Windows 7, 8, Windows Server 2008–2012",
    "MCTS: System Center 2012 Configuration Manager",
    "MCITP: Windows Server 2008 Enterprise Administrator",
    "ITIL Foundation v3",
    "Cisco CCNA Discovery",
]
LANGUAGES = [("Dutch", "Native", 5), ("English", "Excellent", 4), ("French", "Good", 3), ("German", "Basic", 1)]


def page() -> str:
    font = (ROOT / "assets/fonts/figtree-latin-wght-normal.woff2").as_uri()
    photo = (ROOT / "assets/img/bert.webp").as_uri()
    logo = (ROOT / "assets/img/logo@2x.png").as_uri()

    def contact():
        return "".join(f'<li>{f"<a href={e(h)!r}>{e(t)}</a>" if h else e(t)}</li>' for t, h in CONTACT)

    def jobs():
        out = []
        for title, org, when, bullets in EXPERIENCE:
            out.append(f'''<article class="job">
  <header><h3>{e(title)} <span class="org">· {e(org)}</span></h3><span class="when">{e(when)}</span></header>
  <ul>{"".join(f"<li>{e(b)}</li>" for b in bullets)}</ul>
</article>''')
        return "".join(out)

    def education():
        return "".join(f'''<article class="job">
  <header><h3>{e(d)} <span class="org">· {e(s)}</span></h3><span class="when">{e(w)}</span></header>
  {f'<p class="note">{e(n)}</p>' if n else ''}
</article>''' for d, s, w, n in EDUCATION)

    skills = "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in SKILLS)
    certs = "".join(f"<li>{e(c)}</li>" for c in CERTS)
    langs = "".join(
        f'<li><span>{e(n)}</span><span class="lvl" aria-label="{e(l)}">{"".join("<i class=on></i>" if i < s else "<i></i>" for i in range(5))}</span></li>'
        for n, l, s in LANGUAGES)

    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>CV {e(NAME)}</title>
<style>
@font-face {{ font-family: Figtree; src: url("{font}") format("woff2"); font-weight: 300 900; }}
@page {{ size: A4; margin: 14mm 14mm 14mm 14mm; }}
:root {{ --accent: #C2501A; --brand: #F4783A; --text: #16181B; --muted: #5C5F66; --line: #E6E4E0; --soft: #F6F5F3; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font: 9pt/1.45 Figtree, system-ui, sans-serif; color: var(--text); }}
a {{ color: inherit; text-decoration: none; }}
h1, h2, h3, p, ul, dl {{ margin: 0; }}
.top {{ display: grid; grid-template-columns: 28mm 1fr auto; gap: 6mm; align-items: center; padding-bottom: 5mm; border-bottom: 2px solid var(--brand); }}
.top img.photo {{ width: 28mm; height: 28mm; border-radius: 50%; object-fit: cover; }}
.top h1 {{ font-size: 22pt; line-height: 1.1; font-weight: 700; letter-spacing: -0.01em; }}
.top .role {{ margin-top: 1.5mm; font-size: 10.5pt; color: var(--accent); font-weight: 600; }}
.top ul {{ list-style: none; padding: 0; margin-top: 2.5mm; display: flex; flex-wrap: wrap; gap: 0 4mm; color: var(--muted); font-size: 8.5pt; }}
.top img.logo {{ width: 18mm; height: 18mm; align-self: start; }}
.grid {{ display: grid; grid-template-columns: 1fr 56mm; gap: 8mm; margin-top: 6mm; }}
h2 {{ font-size: 8pt; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: var(--accent); margin: 0 0 2.5mm; }}
section + section {{ margin-top: 5mm; }}
.profile {{ font-size: 9.5pt; }}
.job {{ break-inside: avoid; padding: 2.5mm 0; border-top: 1px solid var(--line); }}
.job:first-of-type {{ border-top: 0; padding-top: 0; }}
.job header {{ display: flex; justify-content: space-between; gap: 4mm; align-items: baseline; }}
.job h3 {{ font-size: 9.5pt; font-weight: 700; }}
.job .org {{ font-weight: 500; color: var(--muted); }}
.job .when {{ flex: none; font-size: 8pt; color: var(--muted); font-variant-numeric: tabular-nums; }}
.job ul {{ margin-top: 1mm; padding-left: 3.5mm; }}
.job li {{ margin-top: .6mm; }}
.job li::marker {{ color: var(--brand); }}
.note {{ margin-top: .8mm; color: var(--muted); }}
aside {{ background: var(--soft); border-radius: 3mm; padding: 5mm; align-self: start; }}
aside section + section {{ margin-top: 5mm; }}
dt {{ font-weight: 700; margin-top: 2mm; }}
dt:first-child {{ margin-top: 0; }}
dd {{ margin: .4mm 0 0; color: var(--muted); }}
aside ul {{ list-style: none; padding: 0; }}
aside ul li {{ margin-top: 1.2mm; }}
.certs li {{ padding-left: 3mm; position: relative; }}
.certs li::before {{ content: ""; position: absolute; left: 0; top: 1.7mm; width: 1.2mm; height: 1.2mm; border-radius: 50%; background: var(--brand); }}
.langs li {{ display: flex; justify-content: space-between; align-items: center; }}
.lvl {{ display: inline-flex; gap: 1mm; }}
.lvl i {{ width: 2.2mm; height: 2.2mm; border-radius: 50%; background: var(--line); }}
.lvl i.on {{ background: var(--accent); }}
</style></head>
<body>
<header class="top">
  <img class="photo" src="{photo}" alt="">
  <div><h1>{e(NAME)}</h1><p class="role">{e(ROLE)}</p><ul>{contact()}</ul></div>
  <img class="logo" src="{logo}" alt="BP IT Consulting">
</header>
<div class="grid">
  <main>
    <section><h2>Profile</h2><p class="profile">{e(PROFILE)}</p></section>
    <section><h2>Professional experience</h2>{jobs()}</section>
    <section><h2>Education</h2>{education()}</section>
  </main>
  <aside>
    <section><h2>Technical skills</h2><dl>{skills}</dl></section>
    <section class="certs"><h2>Certifications</h2><ul>{certs}</ul></section>
    <section class="langs"><h2>Languages</h2><ul>{langs}</ul></section>
  </aside>
</div>
</body></html>"""


def render(src: pathlib.Path, out: pathlib.Path) -> None:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:  # fall back to Playwright for Node.js
        import subprocess
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
              "await p.goto(process.argv[1],{waitUntil:'networkidle'});"
              "await p.pdf({path:process.argv[2],format:'A4',printBackground:true,preferCSSPageSize:true});await b.close();})()"
              ".catch(e=>{console.error(e);process.exit(1)})")
        subprocess.run(["node", "-e", js, src.as_uri(), str(out)], check=True)
        return
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.goto(src.as_uri(), wait_until="networkidle")
        pg.pdf(path=str(out), format="A4", print_background=True, prefer_css_page_size=True)
        b.close()


def main() -> None:
    src = OUT.with_suffix(".html")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    src.write_text(page(), encoding="utf-8")
    try:
        render(src, OUT)
    finally:
        src.unlink(missing_ok=True)
    print(f"wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
