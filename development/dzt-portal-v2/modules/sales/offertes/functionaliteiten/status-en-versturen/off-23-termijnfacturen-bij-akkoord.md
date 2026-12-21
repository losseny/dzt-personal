# OFF-23 Termijnfacturen bij akkoord

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij akkoord staan alle termijnfacturen meteen als concept klaar, één per termijn van het geldende schema. Bij één termijn van
  100 procent één factuur met de regels van de offerte. Versturen blijft een eigen klik in Facturen. Na akkoord toont het detail per factuur
  een knop; zonder factuur een knop Factuur maken.
- **Stand in v1:** aan (`sales.mjs:331-336`, `termijnen.mjs:72-96`). `[gecontroleerd]`.
- **Wie:** wie akkoord zet en `factuur.schrijven` heeft (`sales.mjs:335`); dat recht blijft alleen bij het account van de eigenaar
  (`server.mjs:322`, `server.mjs:524`).
- **Schermen:** knoppen per factuur en Factuur maken in het detail (`sales/schermen.js:915-919`); Factuur maken roept `POST /api/facturen` aan
  (module `facturen`).
- **Routes, functie of taak:** geen eigen route: `maakTermijnFacturen` vanuit `statusWissel` (`sales.mjs:336`).
- **Regels:** niet bij een Care-offerte tenzij in het akkoordvenster aangevinkt, omdat het contract zelf factureert (`sales.mjs:333-335`);
  niet zonder regels (een import zonder bedrag) en niet als er al een niet-geannuleerde factuur is (`sales.mjs:335-336`, `termijnen.mjs:76-77`).
  De bedragen in centen; de laatste termijn krijgt de rest (`termijnen.mjs:54-59`). De btw volgt de btw-behandeling van de klant
  (`termijnen.mjs:78-79`, `termijnen.mjs:86-88`). De omschrijving is "Conform offerte <nummer>: <titel>" met de termijn erachter
  (`termijnen.mjs:81`, `termijnen.mjs:87`, `termijnen.mjs:90`). Audit `factuur.concept` per factuur (`termijnen.mjs:92`). De database staat één
  factuur per offerte per termijn toe (`migraties/1013-termijnen-en-verwijderen.sql:19-21`).
- **Gegevens:** schrijft `factuur` (met `termijn`, `termijn_van`), `factuur_regel`; leest `offerte`, `klant`.
- **Toets:** `toets.mjs:1457-1463`, `toets.mjs:3047`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakTermijnFacturen`, `termijnBedragen` | `termijnen.mjs:72`, `termijnen.mjs:54` |
| De aanroep bij akkoord | `sales.mjs:335-336` |
