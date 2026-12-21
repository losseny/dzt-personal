# GEH-13 Een map in Drive zoeken of maken

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** code op de server vraagt het id van een map met een naam, eventueel binnen een andere map. Bestaat de map niet, dan wordt hij gemaakt.
- **Stand in v1:** aan.
- **Wie:** geen recht in de functie; aanroepers in andere modules (zie [koppelingen](../koppelingen.md)).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `zorgVoorMap(token, { haal, naam, ouder })` (`drive.mjs:91-98`), via de hulpfunctie `api` (`drive.mjs:77-88`).
- **Regels:** Standaard de naam uit `MAPNAAM` (`drive.mjs:23`, `drive.mjs:91`). Gezocht wordt op naam, het maptype, niet in de prullenbak en met `ouder` binnen die map (`drive.mjs:93-94`). In de naam krijgen `\` en `'` een `\` ervoor (`drive.mjs:93`). De eerste gevonden map telt (`drive.mjs:95`). Anders maakt de functie de map met `POST` (`drive.mjs:96-97`). `api` herhaalt lezen bij 429 of een status vanaf 500 nog twee keer, na 1 en 3 seconden; een `POST` niet (`drive.mjs:78-83`). Een fout bevat alleen de status en de korte foutreden van Google (`drive.mjs:84-86`).
- **Gegevens:** geen tabel.
- **Toets:** geen toets gevonden voor `zorgVoorMap` zelf; `toets.mjs:1540` vervangt haar door een nepfunctie.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zorgVoorMap`, `api` | `drive.mjs:91`, `drive.mjs:77` |
