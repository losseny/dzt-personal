# TPO-16 SQL-poort: invoegingen in SQL-tekst keuren

**Module:** [Toetsen en poorten](../toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de SQL-poort leest de code en zoekt elke `${…}` in SQL-tekst. Een invoeging die geen constante is en niet in de nulmeting staat, maakt de keten rood.
- **Stand in v1:** aan; `node sql-poort.mjs` is de eerste stap van `toets:keten` (`package.json:18`), de derde van de volle keten.
- **Wie:** wie de keten of `node sql-poort.mjs` draait.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; de functies `invoegingen` (`sql-poort.mjs:18-34`), `sluit` (`sql-poort.mjs:36-46`) en `telling` (`sql-poort.mjs:84-97`) en de vergelijking (`sql-poort.mjs:118-130`).
- **Regels:**
  - Gelezen worden de `.mjs`-bestanden die `git ls-files --cached --others --exclude-standard` geeft, zonder `sql-poort.mjs` zelf, zonder `node_modules`, zonder elk pad met `toets` erin (hoofdletters maken niet uit) en zonder wat met `docs/` begint (`sql-poort.mjs:86-87`). Nieuwe bestanden die nog niet zijn gecommit tellen mee (`sql-poort.mjs:85`).
  - SQL-tekst is een template literal direct na `.query(`, of een template literal na `=` die met `SELECT`, `INSERT`, `UPDATE`, `DELETE` of `WITH` begint (`sql-poort.mjs:21`).
  - Van elke `${…}` daarin wordt de uitdrukking genomen, met witruimte teruggebracht tot één spatie; ook het regelnummer wordt bewaard (`sql-poort.mjs:29`). Geneste haakjes, tekst tussen aanhalingstekens en geneste template literals worden overgeslagen bij het zoeken naar het einde (`sql-poort.mjs:36-46`).
  - Een uitdrukking die een constante is, mag altijd (zie [TPO-17](tpo-17-sql-poort-wat-een-constante-is.md)) (`sql-poort.mjs:91`).
  - De rest wordt geteld per bestand en per uitdrukking (`sql-poort.mjs:92`).
  - Is een aantal hoger dan in `sql-poort.json` (of staat de uitdrukking er niet in), dan volgt een kruisje (teken U+2717) en dan `sql-poort: nieuwe invoeging in de SQL-tekst die geen constante is:` met bestand, regels, uitdrukking, aantal en nulmeting, de aanwijzing een parameter of een constante te gebruiken. De exitcode is 1 (`sql-poort.mjs:120-128`). Anders een vinkje (teken U+2713) en dan `sql-poort groen` (`sql-poort.mjs:129`).
  - Een lager aantal dan de nulmeting is geen fout; de nulmeting wordt daarbij niet aangepast (`sql-poort.mjs:122`).
  - Het commentaar noemt wat buiten de poort valt: SQL die met `+=` in stukken wordt opgebouwd of uit een pijlfunctie komt (`sql-poort.mjs:9`).
  - De nulmeting op het meetpunt: 67 bestanden met samen 204 invoegingen (eigen telling van `sql-poort.json`).
- **Gegevens:** leest de broncode en `sql-poort.json`; voert `git ls-files` uit. Geen tabellen.
- **Toets:** de zelftoets in het bestand (`sql-poort.mjs:100-103`), zie [TPO-19](tpo-19-zelftoets-van-de-poorten.md).
- **Zekerheid:** `[gecontroleerd]`. Niet uitgevoerd: of de telling op het meetpunt gelijk is aan de nulmeting is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `invoegingen` | `sql-poort.mjs:18-34` |
| `sluit` | `sql-poort.mjs:36-46` |
| `telling` | `sql-poort.mjs:84-97` |
| De vergelijking met de nulmeting | `sql-poort.mjs:118-130` |
| De nulmeting | `sql-poort.json:1-295` |
