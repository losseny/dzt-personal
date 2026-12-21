# OFF-04 De webpagina-kaart in het detail

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** heeft de lopende versie een webpagina (de webofferte), dan toont het detail waar hij staat, of de klant akkoord gaf of keuzes
  indiende, de vragen van de klant met een antwoordveld, de persoonlijke links per ontvanger en de collega's die meekijken. Bij een akkoord
  van de klant staat er de knop Akkoord bevestigen.
- **Stand in v1:** aan; de kaart verschijnt alleen als `o.web` gevuld is (`sales/schermen.js:104-105`). De routes en de gegevens horen bij
  de module `klantportaal`. `[gecontroleerd]`.
- **Wie:** lezen met `offerte.lezen`; antwoorden, links maken en intrekken en meekijkers zetten met `offerte.schrijven` in het scherm
  (`sales/schermen.js:130`, `sales/schermen.js:173-174`, `sales/schermen.js:189-190`); wat de server toestaat staat in `webofferte/`.
- **Schermen:** `webKaart`, `vragenBlok`, `linkBlok`, `meekijkBlok` in `sales/schermen.js:103-191`.
- **Routes, functie of taak:** `POST /api/offertes/:id/webantwoord` (`webofferte/webofferte.mjs:284`), `POST /api/offertes/:id/links`
  (`webofferte/link.mjs:90`), `POST /api/offertelinks/:id/intrek` (`webofferte/link.mjs:101`), `POST /api/offertes/:id/meekijker`
  (`webofferte/webofferte.mjs:304`). Akkoord bevestigen gaat via `POST /api/offertes/:id/status` met `webbesluit` (zie OFF-19).
- **Regels (in deze module):** een vraag is alleen te beantwoorden zolang de offerte verstuurd is en de klant nog geen akkoord gaf
  (`sales/schermen.js:130`); het scherm vraagt bevestiging omdat een antwoord niet meer weg kan (`sales/schermen.js:137`). Een nieuwe link
  staat één keer in beeld (`sales/schermen.js:158-165`). Bij akkoord bevestigen leest de server het bewijs zelf uit het besluit van de klant
  (`sales.mjs:246-248`).
- **Gegevens:** via `webVan` en de webofferte-routes: `offerte_web`, `offerte_web_besluit`, `offerte_web_opmerking`, `offerte_link`,
  `offerte_meekijker` (module `klantportaal`).
- **Toets:** niet in de toetsen van deze module; zie `webofferte/toets.mjs` `[onbekend]` wat die dekt.
- **Zekerheid:** `[gecontroleerd]` voor het scherm; de serverkant is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `webKaart`, `vragenBlok`, `linkBlok`, `meekijkBlok` | `sales/schermen.js:103`, `sales/schermen.js:126`, `sales/schermen.js:152`, `sales/schermen.js:178` |
| `webVan`, `webBesluitVoorAkkoord`, `bevestigWebBesluit` | `sales.mjs:32`, `sales.mjs:224`, `sales.mjs:247`, `sales.mjs:272` |
