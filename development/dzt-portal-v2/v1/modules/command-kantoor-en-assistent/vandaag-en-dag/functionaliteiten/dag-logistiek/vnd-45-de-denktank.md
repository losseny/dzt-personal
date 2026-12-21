# VND-45 De denktank

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** af en toe één denkvraag met een officiële bron (bijvoorbeeld een regeling waar het bedrijf aan kan denken). Vanzelf alleen in het weekbericht, 's avonds op verzoek; nooit als push. Ja, Nee of Later komt via het gesprek.
- **Stand in v1:** achter de flag `dag.denktank` (beginwaarde `true`, `migraties/901-denktank.sql:16-17`).
- **Wie:** alleen de eigenaar voor de route (`dag/routes.mjs:717`); de CLI als eigenaar van de database (`dag/denktank-cli.mjs:1-8`).
- **Schermen:** het startscherm (`app.js:6978`); de opening van Chief.
- **Routes, functie of taak:** `GET /api/denktank` (`dag/routes.mjs:716`); `maakDenktank` met `denkvraag`, `lees` en `antwoord` (`dag/denktank.mjs:164-212`); de CLI `npm run denktank -- stand | aan | uit` (`dag/denktank-cli.mjs:1-20`).
- **Regels:**
  - Een vaste, neutrale onderzoeksvraag per soort; geen model ziet een zaak, klant of reis (`dag/denktank.mjs:7-11`, `dag/denktank.mjs:24-30`).
  - De zoekvraag wordt gekeurd tegen een woordenlijst met alle klantnamen (`dag/denktank.mjs:182-184`).
  - Een uitkomst telt alleen met een link op een officieel domein die in de zoekresultaten stond; een getal dat niet in de resultaten staat valt weg; bij een bedrag staat "raming" (`dag/denktank.mjs:10-11`, `dag/denktank.mjs:56-67`).
  - Eén onderzoek tegelijk (`dag/denktank.mjs:156`, `dag/denktank.mjs:194-197`); een open vraag blijft `OPEN_DAGEN` = 7 dagen; verdere termijnen in `dag/denktank.mjs:22`.
  - Antwoord alleen op een voorgestelde vraag zonder antwoord (`dag/denktank.mjs:206-209`).
  - De route leest alleen; bewaard een minuut (`dag/routes.mjs:712-722`, `dag/routes.mjs:52`).
  - De databaserol mag alleen toevoegen en een antwoord zetten (`migraties/901-denktank.sql:19-22`).
- **Gegevens:** `denktank` (`migraties/901-denktank.sql:4-13`); `feature_flag`; leest `klant`.
- **Toets:** `dag/toets-denktank.mjs:13`, `dag/toets-denktank.mjs:87`.
- **Zekerheid:** `[gecontroleerd]`; de inhoud van `SOORTEN` niet regel voor regel gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `SOORTEN`, `officieel`, `uitkomst`, `kiesSoort`, `magZoeken` | `dag/denktank.mjs:30-118` |
| `maakDenktank` | `dag/denktank.mjs:164` |
