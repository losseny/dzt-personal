# OFF-03 De offerte bekijken als HTML of PDF per versie

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in het detail staat de offerte zelf in een kader: de HTML van de gekozen versie, anders de PDF. Alle versies zijn te kiezen met
  datum, bedrag en status; Download PDF blijft. Elke uitgegeven versie geeft precies het bestand dat de klant kreeg.
- **Stand in v1:** aan (`sales.mjs:1105-1114`, `sales.mjs:1145-1160`). `[gecontroleerd]`.
- **Wie:** `offerte.lezen` (`sales.mjs:1106`, `sales.mjs:1146`). Op het portaal met alleen lezen: geen PDF van een concept (`sales.mjs:1157`).
- **Schermen:** het kader in `toonOfferte` (`sales/schermen.js:855-873`); de knop PDF of Concept-PDF (`sales/schermen.js:896`).
- **Routes, functie of taak:** `GET /api/offertes/:id/html` (`sales.mjs:1105`); `GET /api/offertes/:id/pdf` (`sales.mjs:1145`); beide
  met `?versie=N`.
- **Regels:** `versie` moet een heel getal zijn, anders 400 (`sales.mjs:671`). De HTML gaat met een CSP zonder scripts en zonder netwerk
  (`sales.mjs:1112-1113`); logo en lettertypen uit `offertekit/assets` worden er als data in gezet (`sales.mjs:196-211`). Het scherm laadt
  de HTML in een `iframe` met `sandbox` (`sales/schermen.js:868-869`). De bestandsnaam van een vaste versie is `<nummer>-<label>.pdf` of
  `<nummer>[-vN].pdf` (`sales.mjs:1154`); de lopende PDF van een kit-offerte heet `…-concept.pdf` (`sales.mjs:1159`). Een vaste versie die
  door een nieuwe is vervangen, heet in de keuzelijst "verstuurd, vervangen" (`sales/schermen.js:855`, `sales/schermen.js:866`).
- **Gegevens:** leest `offerte.html`, `offerte.pdf`, `offerte_versie.html`, `offerte_versie.pdf`.
- **Toets:** `toets.mjs:1422-1427` (de PDF van v1 blijft exact), `toets-offerteimport.mjs:376` (HTML bij een import).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/offertes/:id/html'`, `metAssets` | `sales.mjs:1105`, `sales.mjs:211` |
| `'GET /api/offertes/:id/pdf'`, `bestandsnaamVan` | `sales.mjs:1145`, `sales.mjs:348` |
| `kijkLijst`, `toonVersie` | `sales/schermen.js:857`, `sales/schermen.js:861` |
