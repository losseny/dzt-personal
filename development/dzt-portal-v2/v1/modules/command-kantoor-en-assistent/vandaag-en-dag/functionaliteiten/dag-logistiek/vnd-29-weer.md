# VND-29 Het weer thuis en op de bestemming

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de hoogste temperatuur en neerslag in een venster, voor de plaats van het vertrekadres en voor de eerstvolgende afspraak in een andere plaats. Bij een vlucht van vandaag tot overmorgen ook het weer op de bestemming.
- **Stand in v1:** aan (`dag/routes.mjs:1096-1104`, `dag/routes.mjs:744-754`).
- **Wie:** alleen de eigenaar (`dag/routes.mjs:1084`).
- **Schermen:** het startscherm en Je dag, via `GET /api/dag` (`app.js:6978`); de reiskaart via `GET /api/reis`.
- **Routes, functie of taak:** `GET /api/dag`, veld `weer` (`dag/routes.mjs:1140`); `weer` en `weerOp` (`dag/routes.mjs:218-229`), `zoekPlaats` (`dag/routes.mjs:188-206`); `plaatsUit`, `thuisPlaats`, `venster`, `weerUit` (`dag/kern.mjs:37`, `dag/kern.mjs:61`, `dag/kern.mjs:90`, `dag/kern.mjs:102`).
- **Regels:**
  - Alleen een plaatsnaam gaat naar Nominatim, nooit een adres of klantnaam; zonder klantenlijst geen plaats uit een agendaplek (`dag/kern.mjs:31-36`, `dag/routes.mjs:1094-1099`).
  - Nominatim hooguit één vraag per `geoPauze` = 1100 ms; gevonden plaatsen blijven bewaard zolang de server draait, niet gevonden een uur; hooguit 500 (`dag/routes.mjs:175`, `dag/routes.mjs:178-206`).
  - MET Norway krijgt coördinaten afgerond op twee decimalen (`dag/routes.mjs:199`, `dag/routes.mjs:209`); de reeks wordt 30 minuten bewaard (`dag/routes.mjs:52`).
  - Venster: vandaag vanaf nu tot 20:00, na 20:00 morgen; een andere dag 07:00-20:00 (`dag/kern.mjs:15`, `dag/kern.mjs:88-94`).
  - Bij een vlucht alleen via de vaste lijst `LUCHTHAVENS`, geen plaatsnaam naar een geocoder (`dag/routes.mjs:744-753`, `dag/kern.mjs:75`).
  - Een fout: de vorige lezing met `oud`, anders `{ fout, melding }` (`dag/routes.mjs:76-97`).
- **Gegevens:** geen; alleen het geheugen van het proces.
- **Toets:** `dag/toets.mjs:13`, `dag/toets.mjs:34`, `vandaag/toets-moment.mjs:167`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `geheugen`, `waar`, `zoekPlaats`, `voorspelling`, `weer` | `dag/routes.mjs:80-229` |
| `plaatsUit`, `thuisPlaats`, `venster`, `weerUit`, `LUCHTHAVENS` | `dag/kern.mjs:37-125` |
