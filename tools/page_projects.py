"""Projects page: my own side projects (Matchpuls and the Garmin training overview)."""
from __future__ import annotations

from icons import icon

b = None  # set by build.py to the running build module (shared LANG state)

MATCHPULS = "https://matchpuls.be/"
GARMIN = "https://garmin.bpitconsulting.be/"
CN_GH = "https://github.com/bertpinoy/"
CN_HAMMERHEAD = "https://chromewebstore.google.com/detail/climbnamer-for-hammerhead/kjaaciimnhgoclngjofflbpaheanemjo"
CN_GARMIN = "https://chromewebstore.google.com/detail/climbnamer-for-garmin-con/ejokejjhepoeeebomjahihncemjbmfda"


def checklist(items: list[str]) -> str:
    return '<ul class="checklist">' + "".join(f"<li>{icon('check-circle')}<span>{x}</span></li>" for x in items) + "</ul>"


def page_projects(c) -> str:
    t, e = b.t, b.e
    mp_url = MATCHPULS if c.lang == "nl" else MATCHPULS + "en/"
    img = lambda p: c.asset("img/projects/" + p)  # noqa: E731

    matchpuls = f"""
<section class="section" id="matchpuls" aria-labelledby="matchpuls-title">
  <div class="container project">
    <div class="project-copy stack" data-reveal>
      <span class="eyebrow">{t("Voetbal · web-app voor clubs", "Football · web app for clubs")}</span>
      <h2 id="matchpuls-title">Matchpuls</h2>
      <p class="project-sub">{t("De hartslag van de match", "The heartbeat of the match")}</p>
      <p>{t("Een web-app om een jeugdvoetbalwedstrijd bij te houden vanaf de zijlijn. De trainer volgt klok, score, acties, opstelling en wissels op de telefoon. Ouders kijken live mee via een link, met een animatie bij elk doelpunt, en achteraf is er een verslag als PDF.",
            "A web app to keep track of a youth football match from the sideline. The coach follows the clock, score, actions, line-up and substitutions on the phone. Parents watch live through a link, with an animation for every goal, and afterwards there is a PDF report.")}</p>
      {checklist([
          t("Werkt ook zonder internet op het veld", "Works without internet on the pitch too"),
          t("Elke club met eigen naam, logo en kleuren", "Every club with its own name, logo and colours"),
          t("Clubdashboard met alle live wedstrijden, ook voor het scherm in de kantine", "Club dashboard with all live matches, also for the screen in the clubhouse"),
          t("In het Nederlands en het Engels", "In Dutch and English"),
      ])}
      <p class="supporting">{t("Eén maand gratis proberen, daarna € 99 per club per seizoen (excl. btw).",
                               "One month free trial, then € 99 per club per season (excl. VAT).")}</p>
      <div class="cluster">
        <a class="btn btn--primary" href="{mp_url}" target="_blank" rel="noopener">{t("Naar matchpuls.be", "Go to matchpuls.be")} {icon('arrow-up-right', 'arrow')}</a>
        <a class="btn btn--secondary" href="{MATCHPULS}?volg=demo" target="_blank" rel="noopener">{t("Bekijk een live voorbeeld", "See a live example")}</a>
      </div>
    </div>
    <div class="phones" data-reveal style="--reveal-delay: 80ms">
      <figure class="phone"><img src="{img('matchpuls-trainer.webp')}" width="390" height="844" loading="lazy"
        alt="{e(t('Matchpuls voor de trainer: score, klok en actieknoppen tijdens de wedstrijd', 'Matchpuls for the coach: score, clock and action buttons during the match'))}"></figure>
      <figure class="phone phone--offset"><img src="{img('matchpuls-ouders.webp')}" width="390" height="844" loading="lazy"
        alt="{e(t('Matchpuls voor de ouders: verloop, doelpuntenmakers en tijdlijn', 'Matchpuls for parents: score progression, goal scorers and timeline'))}"></figure>
    </div>
  </div>
</section>"""

    garmin = f"""
<section class="section section--muted" id="garmin" aria-labelledby="garmin-title">
  <div class="container project project--flip">
    <div class="project-copy stack" data-reveal>
      <span class="eyebrow">{t("Sport · gratis web-app", "Sport · free web app")}</span>
      <h2 id="garmin-title">{t("Trainingsoverzicht voor Garmin Connect", "Training overview for Garmin Connect")}</h2>
      <p>{t("Als triatleet met een zwak voor cijfers bouwde ik mijn eigen trainingsapp op de persoonlijke API van Garmin Connect, met een AI-agent als programmeerpartner. Iedereen met een Garmin-account kan ze gratis gebruiken.",
            "As a triathlete with a soft spot for numbers, I built my own training app on the Garmin Connect personal API, with an AI agent as my coding partner. Anyone with a Garmin account can use it for free.")}</p>
      {checklist([
          t("Elke ochtend een hint of je klaar bent voor een zware training, uit HRV, slaap, Body Battery en belasting",
            "Every morning a hint whether you're ready for a hard session, from HRV, sleep, Body Battery and load"),
          t("Een heatmap van al je loop- en fietsritten", "A heatmap of all your runs and rides"),
          t("Vermogens- en tempocurves, FTP en trainingsbelasting", "Power and pace curves, FTP and training load"),
          t("Slaap en herstel, en de details van elke triatlon of wedstrijd", "Sleep and recovery, and the details of every triathlon or race"),
          t("Niets bewaard op een server: je gegevens blijven in je eigen browser", "Nothing stored on a server: your data stays in your own browser"),
      ])}
      <div class="cluster">
        <a class="btn btn--primary" href="{GARMIN}demo" target="_blank" rel="noopener">{t("Probeer de demo", "Try the demo")} {icon('arrow-up-right', 'arrow')}</a>
        <a class="btn btn--secondary" href="{GARMIN}" target="_blank" rel="noopener">{t("Naar de app", "Open the app")}</a>
      </div>
      <p class="supporting">{t("Garmin en Garmin Connect zijn merken van Garmin Ltd. Dit project is niet verbonden aan Garmin.",
                               "Garmin and Garmin Connect are trademarks of Garmin Ltd. This project is not affiliated with Garmin.")}</p>
    </div>
    <figure class="browser" data-reveal style="--reveal-delay: 80ms">
      <div class="browser-bar" aria-hidden="true"><span></span><span></span><span></span><b>garmin.bpitconsulting.be</b></div>
      <img src="{img('garmin-demo.webp')}" width="1440" height="900" loading="lazy"
        alt="{e(t('Het trainingsoverzicht met demodata: readiness-score, gezondheidsstatus en slaap van de voorbije nacht', 'The training overview with demo data: readiness score, health status and last night\'s sleep'))}">
    </figure>
  </div>
</section>"""

    climbnamer = f"""
<section class="section" id="climbnamer" aria-labelledby="climbnamer-title">
  <div class="container">
    <div class="project">
      <div class="project-copy stack" data-reveal>
        <span class="eyebrow">{t("Fietsen · open source", "Cycling · open source")}</span>
        <h2 id="climbnamer-title">ClimbNamer</h2>
        <p class="project-sub">{t("Elke helling op je route met naam", "Every climb on your route, by name")}</p>
        <p>{t("Routeplanners tonen hellingen als \u201cklim 1\u201d of \u201cklim 2\u201d. ClimbNamer zoekt er de echte naam bij, zoals Kemmelberg of Rodeberg, uit OpenStreetMap: de top of pas bij de top van de klim, anders de straat, anders \u201cklim bij\u201d het dichtste dorp.",
              "Route planners show climbs as \u201cclimb 1\u201d or \u201cclimb 2\u201d. ClimbNamer finds the real name, such as Kemmelberg or Rodeberg, from OpenStreetMap: the summit or pass at the top of the climb, otherwise the road, otherwise \u201cclimb near\u201d the closest village.")}</p>
        {checklist([
            t("Ongeveer 1.150 Benelux-toppen zitten al ingebouwd", "About 1,150 Benelux summits are built in"),
            t("Een naam aanpassen kan met één klik", "Renaming a climb takes one click"),
            t("Geen account, geen analytics, geen server", "No account, no analytics, no server"),
            t("Open source onder de Apache 2.0-licentie", "Open source under the Apache 2.0 licence"),
        ])}
        <p class="cn-official cn-official--row"><img src="{img('hammerhead-logo.svg')}" width="2068" height="176" alt="Hammerhead">
          <span>{t("Officieel beschikbaar in de Extension Library op de Karoo", "Officially available in the Extension Library on the Karoo")}</span></p>
      </div>
      <figure class="browser" data-reveal style="--reveal-delay: 80ms">
        <div class="browser-bar" aria-hidden="true"><span></span><span></span><span></span><b>connect.garmin.com</b></div>
        <img src="{img('climbnamer-garmin.webp')}" width="1280" height="800" loading="lazy"
          alt="{e(t('ClimbNamer in Garmin Connect: vijf benoemde hellingen in een lijst, op de kaart en op het hoogteprofiel', 'ClimbNamer in Garmin Connect: five named climbs in a list, on the map and on the elevation chart'))}">
      </figure>
    </div>
    <div class="cn-variants" style="margin-top: var(--spacing-12)">
      <article class="card cn-variant" data-reveal>
        <img src="{img('climbnamer-hammerhead.webp')}" width="1280" height="800" loading="lazy"
          alt="{e(t('ClimbNamer op het Hammerhead Dashboard: drie benoemde hellingen naast de route', 'ClimbNamer on the Hammerhead Dashboard: three named climbs next to the route'))}">
        <div class="stack" style="--stack-gap: var(--spacing-2)">
          <h3>Hammerhead Dashboard</h3>
          <p>{t("Browserextensie voor Chrome en Edge die de hellingen op je routes en ritten in het Hammerhead Dashboard benoemt.",
                "Browser extension for Chrome and Edge that names the climbs on your routes and rides in the Hammerhead Dashboard.")}</p>
        </div>
        <div class="cluster">
          <a class="btn btn--secondary" href="{CN_HAMMERHEAD}" target="_blank" rel="noopener">Chrome Web Store {icon('arrow-up-right', 'arrow')}</a>
          <a class="cn-gh" href="{CN_GH}ClimbNamer" target="_blank" rel="noopener">GitHub</a>
        </div>
      </article>
      <article class="card cn-variant" data-reveal style="--reveal-delay: 80ms">
        <img src="{img('climbnamer-karoo.webp')}" width="1280" height="791" loading="lazy"
          alt="{e(t('ClimbNamer op de Hammerhead Karoo: de volgende klim in een dataveld, een melding voor de klim en de klim zelf', 'ClimbNamer on the Hammerhead Karoo: the next climb in a data field, an alert before the climb and the climb itself'))}">
        <div class="stack" style="--stack-gap: var(--spacing-2)">
          <h3>Hammerhead Karoo</h3>
          <p>{t("Extensie op de fietscomputer zelf: de naam in een dataveld, een melding voor de klim en labels op de kaart. Werkt ook offline.",
                "Extension on the bike computer itself: the name in a data field, an alert before the climb and labels on the map. Works offline too.")}</p>
          <p class="cn-official"><img src="{img('hammerhead-logo.svg')}" width="2068" height="176" alt="Hammerhead">
            <span>{t("Officieel te downloaden via de Extension Library op de Karoo, met automatische updates.",
                     "Officially available from the Extension Library on the Karoo, with automatic updates.")}</span></p>
        </div>
        <div class="cluster">
          <a class="btn btn--secondary" href="{CN_GH}ClimbNamer-Karoo" target="_blank" rel="noopener">{t("Bekijk op GitHub", "View on GitHub")} {icon('arrow-up-right', 'arrow')}</a>
        </div>
      </article>
      <article class="card cn-variant" data-reveal style="--reveal-delay: 160ms">
        <img src="{img('climbnamer-garmin-course.webp')}" width="1280" height="800" loading="lazy"
          alt="{e(t('ClimbNamer in Garmin Connect met benoemde hellingen op kaart en hoogteprofiel', 'ClimbNamer in Garmin Connect with named climbs on the map and the elevation chart'))}">
        <div class="stack" style="--stack-gap: var(--spacing-2)">
          <h3>Garmin Connect &amp; Strava</h3>
          <p>{t("Browserextensie voor Chrome en Edge die de hellingen op je parcours in Garmin Connect en je routes in Strava zoekt en benoemt.",
                "Browser extension for Chrome and Edge that finds and names the climbs on your courses in Garmin Connect and your routes in Strava.")}</p>
        </div>
        <div class="cluster">
          <a class="btn btn--secondary" href="{CN_GARMIN}" target="_blank" rel="noopener">Chrome Web Store {icon('arrow-up-right', 'arrow')}</a>
          <a class="cn-gh" href="{CN_GH}ClimbNamer-Garmin" target="_blank" rel="noopener">GitHub</a>
        </div>
      </article>
    </div>
    <p class="supporting" style="margin-top: var(--spacing-6)">{t("Hammerhead, Garmin en Strava zijn merken van hun respectieve eigenaars. ClimbNamer is niet verbonden aan Hammerhead, SRAM, Garmin of Strava. Kaartgegevens © OpenStreetMap-bijdragers.",
                             "Hammerhead, Garmin and Strava are trademarks of their respective owners. ClimbNamer is not affiliated with Hammerhead, SRAM, Garmin or Strava. Map data © OpenStreetMap contributors.")}</p>
  </div>
</section>"""

    why = f"""
<section class="section section--muted" aria-labelledby="why-title">
  <div class="container">
    <div class="callout callout--accent" data-reveal>
      <span class="icon-tile">{icon('wrench')}</span>
      <div class="stack" style="--stack-gap: var(--spacing-2)">
        <h2 id="why-title" style="font-size: var(--font-size-lg)">{t("Zelf een idee voor een app of tool?", "Got an idea for an app or tool yourself?")}</h2>
        <p>{t("Dezelfde aanpak gebruik ik voor klanten: van een management pack of dashboard tot een kleine web-app die een vervelend werkje overneemt.",
              "I use the same approach for clients: from a management pack or dashboard to a small web app that takes over a tedious task.")}</p>
      </div>
      <a class="btn btn--secondary" href="{c.url('contact')}">{t("Neem contact op", "Get in touch")}</a>
    </div>
  </div>
</section>"""

    body = b.page_header(c, t("Projecten", "Projects"), t("Eigen projecten", "Side projects"),
                         t("Naast mijn werk voor klanten bouw ik eigen apps rond mijn hobby's: voetbal, triatlon en fietsen. Ze zijn allemaal online en te proberen.",
                           "Besides my work for clients, I build my own apps around my hobbies: football, triathlon and cycling. They are all online and ready to try.")) \
        + matchpuls + garmin + climbnamer + why

    url = c.abs_url(c.key, c.lang)
    c.crumb_name = t("Eigen projecten", "Side projects")
    c.ld.append({"@type": "WebApplication", "@id": f"{url}#matchpuls", "name": "Matchpuls", "url": MATCHPULS,
                 "applicationCategory": "SportsApplication", "operatingSystem": "Web",
                 "description": t("Web-app om jeugdvoetbalwedstrijden bij te houden vanaf de zijlijn, met live meevolgen voor ouders.",
                                  "Web app to keep track of youth football matches from the sideline, with live following for parents."),
                 "author": {"@id": b.PERSON_ID}, "publisher": {"@id": b.ORG_ID},
                 "offers": {"@type": "Offer", "price": "99", "priceCurrency": "EUR"}})
    c.ld.append({"@type": "WebApplication", "@id": f"{url}#garmin", "name": "Training overview for Garmin Connect", "url": GARMIN,
                 "applicationCategory": "HealthApplication", "operatingSystem": "Web",
                 "description": t("Gratis web-app met trainingsbelasting, heatmap, vermogenscurves en slaap uit je eigen Garmin-gegevens.",
                                  "Free web app with training load, a heatmap, power curves and sleep from your own Garmin data."),
                 "author": {"@id": b.PERSON_ID}, "publisher": {"@id": b.ORG_ID},
                 "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}})
    c.ld.append({"@type": "SoftwareApplication", "@id": f"{url}#climbnamer", "name": "ClimbNamer", "url": CN_GH + "ClimbNamer",
                 "applicationCategory": "SportsApplication", "operatingSystem": "Chrome, Edge, Hammerhead Karoo",
                 "description": t("Benoemt de hellingen op fietsroutes in Garmin Connect, Strava, het Hammerhead Dashboard en op de Hammerhead Karoo, met namen uit OpenStreetMap.",
                                  "Names the climbs on cycling routes in Garmin Connect, Strava, the Hammerhead Dashboard and on the Hammerhead Karoo, with names from OpenStreetMap."),
                 "author": {"@id": b.PERSON_ID}, "license": "https://www.apache.org/licenses/LICENSE-2.0"})
    return b.layout(c, t("Eigen projecten: Matchpuls, Garmin-trainingsoverzicht en ClimbNamer", "Side projects: Matchpuls, a Garmin training overview and ClimbNamer"),
                    t("Eigen apps van Bert Pinoy: Matchpuls om jeugdvoetbalwedstrijden live te volgen, een gratis trainingsoverzicht voor Garmin Connect en ClimbNamer om hellingen te benoemen.",
                      "Bert Pinoy's own apps: Matchpuls to follow youth football matches live, a free training overview for Garmin Connect and ClimbNamer to name climbs."),
                    body)


def teaser_cards(c) -> str:
    """The two project cards linking to their section on the projects page (home and about page)."""
    t, e = b.t, b.e
    img = lambda p: c.asset("img/projects/" + p)  # noqa: E731
    cards = [
        ("matchpuls", "matchpuls-thumb.webp", "240", "240", t("Voetbal", "Football"), "Matchpuls",
         t("Een jeugdvoetbalwedstrijd bijhouden vanaf de zijlijn, terwijl de ouders live meekijken.",
           "Keep track of a youth football match from the sideline, while parents watch live."),
         t("Matchpuls op de telefoon van de trainer", "Matchpuls on the coach's phone")),
        ("garmin", "garmin-thumb.webp", "240", "240", t("Triatlon", "Triathlon"), t("Trainingsoverzicht voor Garmin Connect", "Training overview for Garmin Connect"),
         t("Gratis web-app met trainingsbelasting, heatmap, vermogenscurves en slaap uit je eigen Garmin-gegevens.",
           "Free web app with training load, a heatmap, power curves and sleep from your own Garmin data."),
         t("Het trainingsoverzicht met demodata", "The training overview with demo data")),
        ("climbnamer", "climbnamer-thumb.webp", "240", "240", t("Fietsen", "Cycling"), "ClimbNamer",
         t("Echte namen voor de hellingen op je route, in Garmin Connect, Strava, het Hammerhead Dashboard en op de Karoo.",
           "Real names for the climbs on your route, in Garmin Connect, Strava, the Hammerhead Dashboard and on the Karoo."),
         t("ClimbNamer op de Karoo tijdens de Kemmelberg", "ClimbNamer on the Karoo while climbing the Kemmelberg")),
    ]
    html_cards = "".join(
        f'<a class="card project-teaser" href="{c.url("projects", anchor=key)}" data-reveal style="--reveal-delay:{i * 80}ms">'
        f'<span class="project-teaser__img"><img src="{img(src)}" width="{w}" height="{h}" alt="{e(alt)}" loading="lazy"></span>'
        f'<span class="project-teaser__body"><span class="tag">{tag}</span><b>{title}</b><span>{text}</span></span>'
        f'<span class="project-teaser__arrow">{icon("arrow-right")}</span></a>'
        for i, (key, src, w, h, tag, title, text, alt) in enumerate(cards))
    return f'<div class="project-teasers">{html_cards}</div>'


def home_block(c) -> str:
    """'Side projects' teaser for the home page, below the blog block."""
    t = b.t
    return f"""
<section class="section section--muted" aria-labelledby="projects-title">
  <div class="container stack" style="--stack-gap: var(--spacing-6)">
    <div class="section-head" style="margin-bottom: 0">
      <span class="eyebrow">{t("Eigen projecten", "Side projects")}</span>
      <h2 id="projects-title">{t("Technologie stopt niet na de werkuren", "Technology doesn't stop after working hours")}</h2>
      <p>{t("Eigen apps en extensies rond mijn hobby's, allemaal online en te proberen.", "Apps and extensions of my own around my hobbies, all online and ready to try.")}</p>
    </div>
    {teaser_cards(c)}
    <div><a class="btn btn--secondary" href="{c.url('projects')}">{t("Meer over mijn projecten", "More about my projects")} {icon('arrow-right', 'arrow')}</a></div>
  </div>
</section>"""
