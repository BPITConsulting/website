# Werkafspraken voor www.bpitconsulting.be

Antwoord in het Nederlands. De site spreekt bezoekers aan met "u", in de ik-vorm (Bert).

## Toon (baseline)
De site klinkt als een ervaren consultant die rechtstreeks met een klant spreekt: deskundig, duidelijk
en zonder onnodige verkooppraatjes. Concreet boven beloftes (geen "zonder kinderziektes", "snel resultaat").
- Eigen expertise en aanpak: ik · samenwerking met de klant: we · het merk: BP IT Consulting ·
  de bezoeker: u/uw (projectpagina's voor sporters: je).
- "15 jaar ervaring" alleen in de hero en bij Over mij (en de dienstpagina's Monitoring en SCCM & Intune).

## Werkwijze
- Eerst een mockup (screenshots), pas online na goedkeuring ("zet het online").
- Live zetten: push de werkbranch en daarna `git push origin <branch>:main`; controleer de deploy en de live site.
- `tools/build.py` houdt in `tools/sitemap_lastmod.json` per URL bij wanneer de inhoud van `<main>` laatst wijzigde
  (voor `<lastmod>` in de sitemap). Commit dat bestand altijd mee met de build.
- Verzin geen feiten, cijfers of resultaten; geef aan welke formulering afgeleid is.
- Klantnamen weglaten uit tekst en screenshots (RealDolmen en Barco mogen wel).

## Nieuwe blogposts
- Posts staan in `tools/blog_posts.json` (dump met `indent=1, ensure_ascii=False`);
  afbeeldingen in `assets/img/blog/<slug>/` via `@@IMG:blog/<slug>/<bestand>:b:h:alt@@`.
- Eerst Nederlands, na goedkeuring de Engelse vertaling (`translations.en`).
- **Controleer elke nieuwe post op mobiel (390 px breed):** `document.documentElement.scrollWidth`
  moet gelijk zijn aan de schermbreedte, in NL en EN. Let vooral op tabellen, codeblokken,
  lange URL's en brede afbeeldingen; niets mag de artikelkolom breder dan het scherm maken.
  (Opgelost in de CSS met `grid-template-columns: minmax(0, 1fr)` op `.post-layout` en
  `.post-main`; tabellen scrollen horizontaal binnen het artikel. Laat dat zo.)
- Daarna `python3 tools/build.py` en `python3 tools/check_links.py` (0 broken links).

## Afbeeldingen
- Elke inhoudelijke afbeelding opent in de beeldviewer (lightbox in `assets/js/site.js`), nooit als download of nieuw tabblad:
  `<a href="groot.webp" data-lightbox><img …></a>` of `<img … data-lightbox>`. Blogafbeeldingen (`@@IMG@@`) krijgen dit automatisch.
- Uitgezonderd: logo's, iconen, afbeeldingen die naar een andere pagina of site linken (klantlogo's, Odoo-badge, teaserkaarten).
- Sluiten: knop (op smartphone onderaan in het midden), Esc, of tik op afbeelding of achtergrond.
