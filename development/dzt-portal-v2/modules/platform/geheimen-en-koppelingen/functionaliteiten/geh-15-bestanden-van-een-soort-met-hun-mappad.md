# GEH-15 Bestanden van een soort met hun mappad opvragen

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** code op de server vraagt alle bestanden van één soort die het token kan zien, elk met de namen van de mappen erboven.
- **Stand in v1:** aan.
- **Wie:** geen recht in de functie; `marketing/routes.mjs:16` importeert haar (module marketing-en-content).
- **Schermen:** geen scherm in deze module.
- **Routes, functie of taak:** `lijstMetPad(token, mimeType, { haal })` (`drive.mjs:134-147`).
- **Regels:** De functie haalt alle mappen en alle bestanden van de soort op die niet in de prullenbak staan, met 1000 per pagina tot er geen volgende pagina is (`drive.mjs:136-143`). Het pad volgt de eerste bovenliggende map, hooguit tien niveaus (`drive.mjs:145`). Per bestand komen id, naam, pad, grootte, link en wijzigingstijd terug (`drive.mjs:146`). Het commentaar noemt alleen lezen (`drive.mjs:133`).
- **Gegevens:** geen tabel.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `lijstMetPad` | `drive.mjs:134` |
