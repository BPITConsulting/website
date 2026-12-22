"""Privacy statement. Keep it in line with what the site and the contact form actually do."""
from __future__ import annotations

from icons import icon

b = None  # set by build.py to the running build module (shared LANG state)

UPDATED = ("22 december 2026", "22 December 2026")


def page_privacy(c: b.Ctx) -> str:
    t, C = b.t, b.COMPANY
    summary = [
        t("Geen cookies, geen advertenties en niets dat u van site tot site volgt. Bezoekersstatistieken zijn anoniem.", "No cookies, no advertising and nothing that follows you from site to site. Visitor statistics are anonymous."),
        t("Wat u in een formulier invult, gebruik ik alleen om u te antwoorden en uw aanvraag op te volgen.", "What you fill in on a form is used only to reply to you and follow up your request."),
        t("Ik verkoop of deel uw gegevens niet voor marketing.", "I do not sell or share your data for marketing."),
        t("U kan uw gegevens altijd inkijken, laten verbeteren of laten wissen.", "You can always see, correct or delete your data."),
    ]
    summary_html = "".join(f"<li>{icon('check-circle')}<span>{x}</span></li>" for x in summary)

    nl = f"""
<h2 id="wie">Wie is verantwoordelijk?</h2>
<p>{C['name']}, {C['street']}, {C['postal']} {C['city']}, België, ondernemingsnummer {C['vat']}. Vragen over privacy: <a href="mailto:{C['email']}">{C['email']}</a> of <a href="tel:{C['phone_raw']}">{C['phone']}</a>.</p>

<h2 id="bezoek">Als u de website bezoekt</h2>
<ul>
  <li><strong>Geen cookies.</strong> Ik gebruik geen advertentienetwerken en geen sociale-mediaknoppen die u volgen. Lettertypes komen van de website zelf, niet van externe diensten.</li>
  <li><strong>Anonieme bezoekersstatistieken.</strong> Om te zien welke pagina's gelezen worden, gebruik ik <a href="https://plausible.io/data-policy" target="_blank" rel="noopener">Plausible Analytics</a> (Plausible Insights OÜ, Estland). Plausible plaatst geen cookies en bewaart geen IP-adressen of andere persoonsgegevens: het telt alleen geanonimiseerde bezoeken, zoals de bezochte pagina, de verwijzende website, het land en het type toestel. De gegevens staan op servers in de Europese Unie. Omdat u niet herkenbaar bent, vraag ik daarvoor geen toestemming.</li>
  <li><strong>Voorkeur voor licht of donker.</strong> Kiest u een kleurmodus, dan onthoudt uw browser die keuze lokaal (localStorage). Die keuze wordt niet naar mij verstuurd.</li>
  <li><strong>Hosting.</strong> De website staat op GitHub Pages (GitHub, Inc., Verenigde Staten). GitHub registreert het IP-adres van bezoekers voor de beveiliging van de dienst. Zie de <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" target="_blank" rel="noopener">privacyverklaring van GitHub</a>.</li>
</ul>

<h2 id="formulieren">Als u een formulier invult</h2>
<p>Via het <a href="{c.url('contact')}">contactformulier</a> en het <a href="{c.url('print')}">formulier voor 3D-printen</a> ontvang ik wat u invult: naam, e-mailadres, en naar keuze bedrijf, telefoonnummer, uw vraag, en bij 3D-printen ook leveradres, btw-nummer, materiaal en kleur, en de bestanden die u toevoegt. Daarnaast wordt meegestuurd vanaf welke pagina en in welke taal u het formulier verstuurde.</p>
<ul>
  <li><strong>Waarvoor:</strong> om uw vraag te beantwoorden, een offerte te maken en uw opdracht uit te voeren.</li>
  <li><strong>Rechtsgrond:</strong> stappen op uw verzoek voor een overeenkomst, of de overeenkomst zelf (art. 6.1.b AVG); voor algemene vragen mijn gerechtvaardigd belang om te antwoorden (art. 6.1.f AVG).</li>
  <li><strong>Hoe:</strong> uw bericht gaat via een Azure Function (Microsoft Azure, datacenter in West-Europa) als e-mail naar mijn mailbox in Microsoft 365. De function bewaart de inhoud van uw bericht niet; ze houdt enkel technische logs bij zonder de inhoud van uw bericht, 30 dagen lang. Om misbruik te beperken onthoudt ze uw IP-adres hoogstens 10 minuten in het werkgeheugen.</li>
  <li><strong>Hoe lang:</strong> zolang nodig om uw vraag of opdracht af te handelen. Leidt uw vraag niet tot een opdracht, dan wis ik uw bericht uiterlijk 2 jaar na ons laatste contact. Voor klanten bewaar ik offertes en facturen zolang de wettelijke boekhoudkundige bewaartermijnen dat vereisen.</li>
  <li><strong>Geen bevestigingsmail.</strong> Het formulier stuurt zelf geen mail naar het adres dat u invult; ik antwoord persoonlijk.</li>
</ul>
<p>Mailt of belt u me rechtstreeks, dan ga ik op dezelfde manier met uw gegevens om.</p>

<h2 id="afspraak">Als u een afspraak inplant</h2>
<p>Een afspraak inplannen gaat via Microsoft Bookings, op een pagina van Microsoft die opent in een nieuw tabblad. U geeft daar onder meer uw naam en e-mailadres op. De afspraak komt in mijn agenda in Microsoft 365 terecht, en u krijgt een bevestiging per e-mail. Ik gebruik die gegevens alleen voor de afspraak en de opvolging ervan. Op de Bookings-pagina zelf geldt ook het privacybeleid van Microsoft.</p>

<h2 id="derden">Met wie ik gegevens deel</h2>
<ul>
  <li><strong>Microsoft</strong> (Microsoft 365 en Azure) en <strong>GitHub</strong> verwerken gegevens in mijn opdracht, als verwerker.</li>
  <li>Voor een 3D-printopdracht geef ik uw naam en leveradres door aan de vervoerder die het pakket levert.</li>
  <li>Verder geef ik uw gegevens niet door, tenzij de wet dat verplicht.</li>
</ul>
<p>GitHub en Microsoft zijn Amerikaanse bedrijven. Waar gegevens buiten de Europese Unie verwerkt worden, gebeurt dat op basis van het EU-VS Data Privacy Framework of de standaardcontractbepalingen van de Europese Commissie.</p>

<h2 id="links">Links naar andere websites</h2>
<p>De website linkt naar onder meer LinkedIn, GitHub, OpenStreetMap en, voor een proeflicentie van de management packs voor VMware en Cisco, formulieren van Microsoft Forms. Klikt u door, dan geldt het privacybeleid van die diensten. Een proeflicentie voor het Veeam-management pack vraagt u aan per e-mail; daarvoor geldt wat hierboven staat over rechtstreeks mailen. De management packs zelf controleren hun licentie lokaal en sturen geen gegevens naar mij of naar het internet.</p>

<h2 id="rechten">Uw rechten</h2>
<p>U kan me altijd vragen om uw gegevens in te kijken, te verbeteren, te wissen of over te dragen, of om de verwerking te beperken. U kan ook bezwaar maken tegen een verwerking op basis van gerechtvaardigd belang. Mail daarvoor naar <a href="mailto:{C['email']}">{C['email']}</a>; ik antwoord binnen een maand.</p>
<p>Bent u niet tevreden, dan kan u klacht indienen bij de <a href="https://www.gegevensbeschermingsautoriteit.be" target="_blank" rel="noopener">Gegevensbeschermingsautoriteit</a>, Drukpersstraat 35, 1000 Brussel.</p>

<h2 id="beveiliging">Beveiliging</h2>
<p>De website werkt alleen via een versleutelde verbinding (HTTPS). Het formulier aanvaardt alleen berichten vanaf deze website en kan alleen mailen vanuit mijn eigen mailbox. Ik neem geen geautomatiseerde beslissingen over u en maak geen profielen.</p>

<h2 id="wijzigingen">Wijzigingen</h2>
<p>Verandert er iets aan hoe ik met gegevens omga, dan pas ik deze verklaring aan. Laatst bijgewerkt op {UPDATED[0]}.</p>
"""

    en = f"""
<h2 id="who">Who is responsible?</h2>
<p>BP IT Consulting, {C['street']}, {C['postal']} {C['city']}, Belgium, company number {C['vat']}. Privacy questions: <a href="mailto:{C['email']}">{C['email']}</a> or <a href="tel:{C['phone_raw']}">{C['phone']}</a>.</p>

<h2 id="visit">When you visit the website</h2>
<ul>
  <li><strong>No cookies.</strong> I use no advertising networks and no social media buttons that follow you. Fonts come from the website itself, not from external services.</li>
  <li><strong>Anonymous visitor statistics.</strong> To see which pages are read, I use <a href="https://plausible.io/data-policy" target="_blank" rel="noopener">Plausible Analytics</a> (Plausible Insights OÜ, Estonia). Plausible sets no cookies and stores no IP addresses or other personal data: it only counts anonymised visits, such as the page visited, the referring website, the country and the type of device. The data is stored on servers in the European Union. Because you cannot be identified, I do not ask for consent for this.</li>
  <li><strong>Light or dark preference.</strong> If you choose a colour mode, your browser remembers it locally (localStorage). That choice is not sent to me.</li>
  <li><strong>Hosting.</strong> The website runs on GitHub Pages (GitHub, Inc., United States). GitHub logs visitors' IP addresses to keep the service secure. See <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" target="_blank" rel="noopener">GitHub's privacy statement</a>.</li>
</ul>

<h2 id="forms">When you fill in a form</h2>
<p>Through the <a href="{c.url('contact')}">contact form</a> and the <a href="{c.url('print')}">3D printing form</a> I receive what you fill in: name, e-mail address and, if you choose, company, phone number, your question and, for 3D printing, delivery address, VAT number, material and colour, and the files you attach. I also receive the page and language the form was sent from.</p>
<ul>
  <li><strong>Purpose:</strong> answering your question, preparing a quote and carrying out your assignment.</li>
  <li><strong>Legal basis:</strong> steps at your request before a contract, or the contract itself (Art. 6(1)(b) GDPR); for general questions my legitimate interest in replying (Art. 6(1)(f) GDPR).</li>
  <li><strong>How:</strong> your message goes through an Azure Function (Microsoft Azure, West Europe data centre) as an e-mail to my Microsoft 365 mailbox. The function does not store the content of your message; it keeps technical logs, without that content, for 30 days. To limit abuse it keeps your IP address in memory for at most 10 minutes.</li>
  <li><strong>How long:</strong> as long as needed to handle your question or assignment. If your question does not lead to an assignment, I delete your message at the latest 2 years after our last contact. For clients I keep quotes and invoices as long as the legal accounting retention periods require.</li>
  <li><strong>No confirmation e-mail.</strong> The form itself sends no e-mail to the address you enter; I reply personally.</li>
</ul>
<p>If you e-mail or call me directly, I handle your data the same way.</p>

<h2 id="booking">When you book a meeting</h2>
<p>Booking a meeting goes through Microsoft Bookings, on a Microsoft page that opens in a new tab. There you enter, among other things, your name and e-mail address. The meeting ends up in my Microsoft 365 calendar, and you get a confirmation by e-mail. I use that data only for the meeting and its follow-up. On the Bookings page itself, Microsoft's privacy policy also applies.</p>

<h2 id="third-parties">Who I share data with</h2>
<ul>
  <li><strong>Microsoft</strong> (Microsoft 365 and Azure) and <strong>GitHub</strong> process data on my behalf, as processors.</li>
  <li>For a 3D printing order I pass your name and delivery address to the carrier delivering the parcel.</li>
  <li>I share your data with no one else, unless the law requires it.</li>
</ul>
<p>GitHub and Microsoft are US companies. Where data is processed outside the European Union, this is based on the EU-US Data Privacy Framework or the European Commission's standard contractual clauses.</p>

<h2 id="links">Links to other websites</h2>
<p>The website links to LinkedIn, GitHub, OpenStreetMap and, for a trial licence of the VMware and Cisco management packs, Microsoft Forms forms, among others. If you follow those links, their privacy policies apply. You request a trial licence for the Veeam management pack by e-mail; what is said above about mailing me directly applies to that. The management packs themselves check their licence locally and send no data to me or to the internet.</p>

<h2 id="rights">Your rights</h2>
<p>You can always ask me to see, correct, delete or transfer your data, or to restrict its processing. You can also object to processing based on legitimate interest. E-mail <a href="mailto:{C['email']}">{C['email']}</a>; I reply within one month.</p>
<p>If you are not satisfied, you can lodge a complaint with the Belgian <a href="https://www.dataprotectionauthority.be" target="_blank" rel="noopener">Data Protection Authority</a>, Rue de la Presse 35, 1000 Brussels.</p>

<h2 id="security">Security</h2>
<p>The website only works over an encrypted connection (HTTPS). The form only accepts messages from this website and can only send from my own mailbox. I make no automated decisions about you and create no profiles.</p>

<h2 id="changes">Changes</h2>
<p>If anything changes in how I handle data, I update this statement. Last updated on {UPDATED[1]}.</p>
"""

    body = f"""
{b.page_header(c, "Privacy", t("Privacyverklaring", "Privacy statement"),
               t("Hoe BP IT Consulting omgaat met de gegevens van bezoekers en klanten van deze website.",
                 "How BP IT Consulting handles the data of visitors and clients of this website."))}
<section class="section" style="padding-top: 0">
  <div class="container stack" style="--stack-gap: var(--spacing-10)">
    <div class="callout" style="max-width: var(--size-measure)">
      <span class="icon-tile">{icon('shield')}</span>
      <div><h2 style="font-size: var(--font-size-lg)">{t("In het kort", "In short")}</h2><ul class="checklist" style="margin-top: var(--spacing-3)">{summary_html}</ul></div>
    </div>
    <article class="prose">{t(nl, en)}</article>
  </div>
</section>"""
    return b.layout(c, t("Privacyverklaring", "Privacy statement"),
                    t("Hoe BP IT Consulting omgaat met persoonsgegevens: geen cookies, anonieme statistieken, en formuliergegevens alleen om u te antwoorden.",
                      "How BP IT Consulting handles personal data: no cookies, anonymous statistics, form data only used to reply to you, and your rights under the GDPR."),
                    body)
