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
<p>Het is verboden om de licentie over te dragen of het management pack te wijzigen.</p>

<h2 id="support">7. Support</h2>
<p>Support gebeurt via e-mail, tijdens werkdagen. Voor de eigen management packs is het streefdoel een antwoord binnen 2 werkdagen. Voor maatwerk is dat binnen 5 werkdagen.</p>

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
<p>Hoe BP IT Consulting met persoonsgegevens omgaat, staat in de <a href="{c.url('privacy')}">privacyverklaring</a>.</p>

<h2 id="einde">11. Duur en beëindiging</h2>
<p>Een overeenkomst van onbepaalde duur kan beëindigd worden in onderling overleg, of door een partij bij een ernstige tekortkoming van de andere partij.</p>

<h2 id="recht">12. Toepasselijk recht en bevoegde rechtbank</h2>
<p>Op deze voorwaarden en alle overeenkomsten is het Belgisch recht van toepassing. Geschillen worden voorgelegd aan de bevoegde rechtbank van het arrondissement West-Vlaanderen, afdeling Kortrijk.</p>

<h2 id="versie">Versie</h2>
<p>{VERSION[0]}.</p>
"""

    en = f"""
<p><em>This is a translation of the Dutch terms and conditions. In case of any difference, the Dutch version prevails.</em></p>

<h2 id="scope">1. Scope</h2>
<p>These terms and conditions apply to all quotes, agreements, services and licences of {C['name']}, {C['street']}, {C['postal']} {C['city']}, Belgium, company number {C['vat']} (hereinafter "BP IT Consulting"), unless otherwise agreed in writing.</p>
<p>The services and licences are intended for companies and organisations, not for consumers.</p>
<p>The client's general terms and conditions apply only if BP IT Consulting accepts them in writing. If a quote or agreement differs from these terms, the quote or agreement prevails.</p>

<h2 id="quotes">2. Quotes and agreement</h2>
<p>A quote is valid for 14 days. The agreement is concluded when the client accepts the quote, by signing it or by a written or electronic confirmation.</p>

<h2 id="prices">3. Prices and payment</h2>
<ul>
  <li>All prices are in euro, excluding VAT.</li>
  <li>Time-and-materials work is charged per hour, at the rate in the quote.</li>
  <li>Invoicing: monthly for time-and-materials work, in advance for licences and maintenance.</li>
  <li>Payment term: 30 days from the invoice date.</li>
  <li>In case of late payment, interest and the fixed compensation for recovery costs are due in accordance with the Belgian Act of 2 August 2002 on combating late payment in commercial transactions. {T("legal review: automatically or only after a first reminder")}</li>
</ul>

<h2 id="performance">4. Performance of the assignment</h2>
<p>BP IT Consulting carries out assignments to the best of its ability and in accordance with good professional practice. This is an obligation of means, unless a specific result was expressly agreed.</p>
<p>The client provides the access, accounts, information and cooperation needed, in good time. The work is done remotely, unless otherwise agreed.</p>

<h2 id="custom">5. Custom management packs</h2>
<h3>5.1 Rights</h3>
<p>The intellectual property rights to a management pack built by BP IT Consulting remain with BP IT Consulting. The client receives a right to use it within its own organisation.</p>
<h3>5.2 Reuse</h3>
<p>BP IT Consulting may reuse the management pack, and what was developed for it, and offer it to other organisations. Data, names and configuration from the client's environment are never reused.</p>
<h3>5.3 Maintenance</h3>
<p>Maintenance is optional and runs per year. It covers:</p>
<ul>
  <li>changes when the monitored application or SCOM gets a new version;</li>
  <li>tuning monitors and thresholds;</li>
  <li>new versions of the management pack;</li>
  <li>support by e-mail.</li>
</ul>
<p>Maintenance runs for one year and is renewed automatically. It can be cancelled by e-mail to BP IT Consulting, no later than the expiry date of the current maintenance year.</p>
<h3>5.4 End of maintenance</h3>
<p>If maintenance ends, the management pack keeps working with the last version the client received. Support by e-mail and new versions stop then.</p>

<h2 id="licences">6. Licences for BP IT Consulting's own management packs</h2>
<p>This section applies to the management packs published by BP IT Consulting itself, such as those for VMware vSphere, Veeam Backup &amp; Replication and Cisco Catalyst Center.</p>
<ul>
  <li><strong>Per installation:</strong> a licence applies per monitored system, as described on the page of each management pack (for example per vCenter or per Catalyst Center).</li>
  <li><strong>Trial licence:</strong> 30 days, with full functionality.</li>
  <li><strong>Yearly subscription:</strong> includes all new versions released during the subscription and support by e-mail. The subscription is renewed automatically and can be cancelled by e-mail, no later than the last day of the current subscription year.</li>
  <li><strong>Perpetual licence:</strong> paid once. The first year includes new versions and support by e-mail. After that, maintenance is optional; without maintenance the licence keeps working with the last version the client received.</li>
  <li><strong>Local check:</strong> the licence is checked on the client's server. The management pack does not contact BP IT Consulting or the internet.</li>
  <li><strong>Prices and discounts:</strong> as stated on the page of each management pack at the time of the order.</li>
</ul>
<p>Transferring the licence or modifying the management pack is not permitted.</p>

<h2 id="support">7. Support</h2>
<p>Support is provided by e-mail, on business days. For BP IT Consulting's own management packs, the target is an answer within 2 business days. For custom work, it is within 5 business days.</p>

<h2 id="liability">8. Liability</h2>
<ul>
  <li>BP IT Consulting is only liable for damage that is the direct result of a fault in carrying out the assignment.</li>
  <li>Liability is limited, per claim, to the amount invoiced for the assignment concerned. For licences and maintenance, this is the amount for the current year.</li>
  <li>BP IT Consulting is not liable for indirect damage, such as loss of profit, loss of revenue, business interruption, loss or corruption of data, and third-party claims.</li>
  <li>BP IT Consulting is not liable for damage caused by third-party software, hardware or services, or by updates to them, even if BP IT Consulting installed or configured them at the client's request.</li>
  <li>A management pack and other monitoring report the problems they can detect. They do not guarantee that every failure is noticed in time.</li>
  <li>The client remains responsible for backups of its own systems, for managing access, and for testing changes before they go into production.</li>
  <li>These limitations do not apply in case of intent or fraud. {T("legal review: also in case of gross negligence?")}</li>
</ul>

<h2 id="confidentiality">9. Confidentiality</h2>
<p>Both parties keep confidential information they receive from each other secret, also after the agreement ends. BP IT Consulting uses the client's access credentials only for the assignment.</p>

<h2 id="personal-data">10. Personal data</h2>
<p>How BP IT Consulting handles personal data is described in the <a href="{c.url('privacy')}">privacy statement</a>.</p>

<h2 id="termination">11. Duration and termination</h2>
<p>An agreement of indefinite duration can be ended by mutual agreement, or by one party in case of a serious breach by the other party.</p>

<h2 id="law">12. Applicable law and competent court</h2>
<p>These terms and all agreements are governed by Belgian law. Disputes are submitted to the competent court of the judicial district of West Flanders, Kortrijk division.</p>

<h2 id="version">Version</h2>
<p>{VERSION[1]}.</p>
"""

    draft_note = t(
        "Dit is een ontwerp en nog niet geldig. Geel gemarkeerde delen moeten nog ingevuld of bevestigd worden, en de volledige tekst moet juridisch nagekeken worden.",
        "This is a draft and not yet valid. The parts highlighted in yellow still have to be filled in or confirmed, and the full text has to be reviewed by a lawyer.")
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
    <article class="prose">{t(nl, en)}</article>
  </div>
</section>"""
    return b.layout(c, t("Algemene voorwaarden", "Terms and conditions"),
                    t("Algemene voorwaarden van BP IT Consulting voor offertes, opdrachten, maatwerk management packs en licenties.",
                      "Terms and conditions of BP IT Consulting for quotes, assignments, custom management packs and licences."),
                    body)
