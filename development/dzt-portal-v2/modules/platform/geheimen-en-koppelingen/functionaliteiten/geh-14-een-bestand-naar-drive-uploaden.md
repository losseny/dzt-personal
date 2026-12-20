# GEH-14 Een bestand naar Drive uploaden

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** code op de server zet inhoud als bestand in een map in Drive: klein uit het geheugen of groot als stream van schijf.
- **Stand in v1:** aan.
- **Wie:** geen recht in de functie; aanroepers in andere modules (zie [koppelingen](../koppelingen.md)).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `upload(token, mapId, naam, inhoud, opties)` (`drive.mjs:101-110`) en `uploadBestand` (`drive.mjs:114-131`).
- **Regels:** Is `inhoud` een object met `pad`, dan gaat het via `uploadBestand` (`drive.mjs:102`). Anders één aanvraag `multipart/related` met de metadata (naam, map en `meta`) en de inhoud; het antwoord is het id (`drive.mjs:103-109`). Het type is standaard `application/octet-stream` (`drive.mjs:101`). `uploadBestand` leest de grootte (`drive.mjs:115`), opent een hervatbare sessie met een timeout van 120.000 ms (`drive.mjs:116-119`) en gooit `Drive <status>` als er geen sessie-adres terugkomt (`drive.mjs:120-121`). Het bestand gaat als stream met een bekende lengte in één `PUT` (`drive.mjs:123`, `drive.mjs:129`). Een status vanaf 300 is een fout (`drive.mjs:125`). 120.000 ms zonder voortgang breekt af (`drive.mjs:127`). Een leesfout van het bestand breekt de aanvraag af (`drive.mjs:129`).
- **Gegevens:** geen tabel.
- **Toets:** geen toets gevonden voor `upload` zelf; `toets.mjs:1540` vervangt haar door een nepfunctie.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `upload`, `uploadBestand` | `drive.mjs:101`, `drive.mjs:114` |
