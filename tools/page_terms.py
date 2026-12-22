"""General terms and conditions. DRAFT: the highlighted parts must be filled in, and the text checked by a lawyer."""
from __future__ import annotations

from icons import icon

b = None  # set by build.py to the running build module (shared LANG state)

VERSION = ("Ontwerp, december 2026", "Draft, December 2026")


def todo(text: str) -> str:
    """A part that still has to be filled in or confirmed."""
    return f'<mark class="todo">[{text}]</mark>'


def page_terms(c: b.Ctx) -> str:
    t, C = b.t, b.COMPANY
    c.canonical_lang = "nl"  # Dutch only for now; the English URL shows the Dutch text
    T = todo

    nl = f"""
<h2 id="toepassing">1. Toepassing</h2>
<p>Deze algemene voorwaarden gelden voor alle offertes, overeenkomsten, prestaties en licenties van {C['name']}, {C['street']}, {C['postal']} {C['city']}, België, ondernemingsnummer {C['vat']} (hierna "BP IT Consulting"), tenzij schriftelijk anders overeengekomen.</p>
<p>De diensten en licenties zijn bedoeld voor ondernemingen en organisaties, niet voor consumenten.</p>
<p>Algemene voorwaarden van de klant gelden alleen als BP IT Consulting ze schriftelijk aanvaardt. Wijkt een offerte of overeenkomst af van deze voorwaarden, dan heeft de offerte of overeenkomst voorrang.</p>

<h2 id="offertes">2. Offertes en overeenkomst</h2>
<p>Een offerte is geldig gedurende 14 dagen. De overeenkomst ontstaat wanneer de klant de offerte aanvaardt, door ondertekening of door een schriftelijke of elektronische bevestiging.</p>

<h2 id="prijzen">3. Prijzen en betaling</h2>
<ul>
  <li>Alle prijzen zijn in euro, exclusief btw.</li>
  <li>Werk in regie wordt aangerekend per uur, tegen het tarief in de offerte.</li>
  <li>Facturatie: maandelijks voor regiewerk, vooraf voor licenties en onderhoud.</li>
  <li>Betaaltermijn: 30 dagen na factuurdatum.</li>
  <li>Bij laattijdige betaling zijn de intrest en de forfaitaire vergoeding voor invorderingskosten verschuldigd volgens de wet van 2 augustus 2002 betreffende de bestrijding van de betalingsachterstand bij handelstransacties. {T("jurist nakijken: van rechtswege of pas na een eerste herinnering")}</li>
</ul>

<h2 id="uitvoering">4. Uitvoering van de opdracht</h2>
<p>BP IT Consulting voert opdrachten uit naar best vermogen en volgens de regels van het vak. Het gaat om een middelenverbintenis, tenzij uitdrukkelijk een resultaat werd afgesproken.</p>
<p>De klant zorgt tijdig voor de toegang, accounts, informatie en medewerking die nodig zijn. Het werk gebeurt op afstand, tenzij anders afgesproken.</p>

<h2 id="maatwerk">5. Maatwerk management packs</h2>
<h3>5.1 Rechten</h3>
<p>De intellectuele rechten op een management pack dat BP IT Consulting bouwt, blijven bij BP IT Consulting. De klant krijgt een gebruiksrecht voor de eigen organisatie.</p>
<h3>5.2 Hergebruik</h3>
<p>BP IT Consulting mag het management pack, en wat ervoor ontwikkeld werd, hergebruiken en aanbieden aan andere organisaties. Gegevens, namen en configuratie uit de omgeving van de klant worden daarbij nooit hergebruikt.</p>
<h3>5.3 Onderhoud</h3>
<p>Onderhoud is optioneel en loopt per jaar. Het omvat:</p>
<ul>
  <li>aanpassingen wanneer de bewaakte applicatie of SCOM een nieuwe versie krijgt;</li>
  <li>het bijsturen van monitors en drempels;</li>
  <li>nieuwe versies van het management pack;</li>
  <li>support via e-mail.</li>
</ul>
<p>Het onderhoud loopt een jaar en wordt stilzwijgend verlengd. Opzeggen kan per e-mail aan BP IT Consulting, uiterlijk op de vervaldag van het lopende onderhoudsjaar.</p>
<h3>5.4 Einde van het onderhoud</h3>
<p>Stopt het onderhoud, dan blijft het management pack werken met de laatste versie die de klant kreeg. Support via e-mail en nieuwe versies stoppen dan.</p>

<h2 id="licenties">6. Licenties voor de eigen management packs</h2>
<p>Dit hoofdstuk geldt voor de management packs die BP IT Consulting zelf uitgeeft, zoals voor VMware vSphere, Veeam Backup &amp; Replication en Cisco Catalyst Center.</p>
<ul>
  <li><strong>Per installatie:</strong> een licentie geldt per bewaakt systeem, zoals beschreven op de pagina van elk management pack (bijvoorbeeld per vCenter of per Catalyst Center).</li>
  <li><strong>Proeflicentie:</strong> 30 dagen, met alle functies.</li>
  <li><strong>Jaarabonnement:</strong> inclusief alle nieuwe versies die tijdens het abonnement verschijnen en support via e-mail. Het abonnement wordt stilzwijgend verlengd en is opzegbaar per e-mail, uiterlijk op de laatste dag van het lopende abonnementsjaar.</li>
  <li><strong>Eeuwigdurende licentie:</strong> eenmalig betaald. Het eerste jaar omvat nieuwe versies en support via e-mail. Daarna is onderhoud optioneel; zonder onderhoud blijft de licentie werken met de laatste versie die de klant kreeg.</li>
  <li><strong>Lokale controle:</strong> de licentie wordt gecontroleerd op de server van de klant. Het management pack contacteert BP IT Consulting of het internet niet.</li>
  <li><strong>Prijzen en kortingen:</strong> zoals vermeld op de pagina van elk management pack op het moment van de bestelling.</li>
</ul>
<p>De licentie is niet overdraagbaar. De klant mag het management pack niet wijzigen, decompileren of aan derden bezorgen. {T("voorstel, bevestigen")}</p>

<h2 id="support">7. Support</h2>
<p>Support gebeurt via e-mail, tijdens werkdagen. Voor de eigen management packs is het streefdoel een antwoord binnen 2 werkdagen. Voor maatwerk: {T("in te vullen")}.</p>

<h2 id="aansprakelijkheid">8. Aansprakelijkheid</h2>
<ul>
  <li>BP IT Consulting is alleen aansprakelijk voor schade die het rechtstreekse gevolg is van een fout bij de uitvoering van de opdracht.</li>
  <li>De aansprakelijkheid is per schadegeval beperkt tot het bedrag dat voor de betrokken opdracht gefactureerd werd. Bij licenties en onderhoud is dat het bedrag van het lopende jaar.</li>
  <li>BP IT Consulting is niet aansprakelijk voor indirecte schade, zoals winstderving, omzetverlies, onderbreking van activiteiten, verlies of beschadiging van gegevens, en aanspraken van derden.</li>
  <li>BP IT Consulting is niet aansprakelijk voor schade door software, hardware of diensten van derden, of door updates daarvan, ook niet als BP IT Consulting ze installeerde of configureerde in opdracht van de klant.</li>
  <li>Een management pack en andere monitoring melden problemen die ze kunnen vaststellen. Ze garanderen niet dat elke storing tijdig opgemerkt wordt.</li>
  <li>De klant blijft verantwoordelijk voor back-ups van de eigen systemen, voor het beheer van toegangen, en voor het testen van wijzigingen voor ze in productie gaan.</li>
  <li>Deze beperkingen gelden niet bij opzet of fraude. {T("jurist nakijken: ook bij grove fout?")}</li>
</ul>

<h2 id="vertrouwelijkheid">9. Vertrouwelijkheid</h2>
<p>Beide partijen houden vertrouwelijke informatie die ze van elkaar krijgen geheim, ook na het einde van de overeenkomst. Toegangsgegevens van de klant gebruikt BP IT Consulting alleen voor de opdracht.</p>

<h2 id="gegevens">10. Persoonsgegevens</h2>
<p>Hoe BP IT Consulting met persoonsgegevens omgaat, staat in de <a href="{c.url('privacy')}">privacyverklaring</a>. Verwerkt BP IT Consulting persoonsgegevens in opdracht van de klant, dan {T("verwerkersovereenkomst: in te vullen")}.</p>

<h2 id="einde">11. Duur en beëindiging</h2>
<p>Een overeenkomst van onbepaalde duur kan beëindigd worden in onderling overleg, of door een partij bij een ernstige tekortkoming van de andere partij.</p>

<h2 id="recht">12. Toepasselijk recht en bevoegde rechtbank</h2>
<p>Op deze voorwaarden en alle overeenkomsten is het Belgisch recht van toepassing. Geschillen worden voorgelegd aan de bevoegde rechtbank van het arrondissement West-Vlaanderen, afdeling Kortrijk.</p>

<h2 id="versie">Versie</h2>
<p>{VERSION[0]}.</p>
"""

    draft_note = t(
        "Dit is een ontwerp en nog niet geldig. Geel gemarkeerde delen moeten nog ingevuld of bevestigd worden, en de volledige tekst moet juridisch nagekeken worden.",
        "This is a draft and not yet valid. The parts highlighted in yellow still have to be filled in or confirmed, and the full text has to be reviewed by a lawyer.")
    en_note = "" if c.lang == "nl" else (
        '<div class="callout" style="max-width: var(--size-measure)"><span class="icon-tile">' + icon('globe') + '</span>'
        '<div><p>These terms and conditions are currently available in Dutch only. If you have a question about them, '
        f'mail <a href="mailto:{C["email"]}">{C["email"]}</a>.</p></div></div>')

    body = f"""
{b.page_header(c, t("Voorwaarden", "Terms"), t("Algemene voorwaarden", "Terms and conditions"),
               t("De voorwaarden voor offertes, opdrachten, maatwerk en licenties van BP IT Consulting.",
                 "The terms for quotes, assignments, custom work and licences of BP IT Consulting."))}
<section class="section" style="padding-top: 0">
  <div class="container stack" style="--stack-gap: var(--spacing-10)">
    <div class="callout callout--accent" style="max-width: var(--size-measure)">
      <span class="icon-tile">{icon('info')}</span>
      <div><h2 style="font-size: var(--font-size-lg)">{t("Ontwerp", "Draft")}</h2><p>{draft_note}</p></div>
    </div>
    {en_note}
    <article class="prose" lang="nl">{nl}</article>
  </div>
</section>"""
    return b.layout(c, t("Algemene voorwaarden", "Terms and conditions"),
                    t("Algemene voorwaarden van BP IT Consulting voor offertes, opdrachten, maatwerk management packs en licenties.",
                      "Terms and conditions of BP IT Consulting for quotes, assignments, custom management packs and licences."),
                    body)
