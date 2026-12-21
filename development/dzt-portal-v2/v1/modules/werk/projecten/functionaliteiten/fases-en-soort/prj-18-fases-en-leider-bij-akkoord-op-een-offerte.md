# PRJ-18 Fases en leider bij akkoord op een offerte

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij akkoord op een offerte krijgt het project in dezelfde transactie de fases en standaardstappen van de gekozen soort, de streefdatum als die bij het akkoord is ingevuld en wie op Akkoord klikte als leider (als hij leider mag zijn).
- **Stand in v1:** aan; geen eigen vlag in `bijAkkoord` (`werk/projecten.mjs:147-153`).
- **Wie:** wie het akkoord in Sales geeft; de leider wordt alleen gezet als die persoon in `leidersVan` staat (`werk/projecten.mjs:148`).
- **Schermen:** geen scherm in deze module; het akkoord-scherm hoort bij Sales (zie [koppelingen](../../koppelingen.md)).
- **Routes, functie of taak:** functie `bijAkkoord` (`werk/projecten.mjs:147-153`), aan `maakSalesRoutes` meegegeven in `server.mjs:923`.
- **Regels:**
  - Een project dat al een leider heeft houdt die; een streefdatum overschrijft alleen als hij is meegegeven (`werk/projecten.mjs:149`).
  - De soort is de gekozen projectsoort, anders `soortVanOfferte`: een Care-offerte wordt `care`, een offerte met alleen licentie- of Care Plus-regels zonder werk wordt `levering`, de rest `installatie` (`werk/projecten.mjs:150`, `werk/kern.mjs:193-197`).
  - Een onbekende soort geeft 400 en dan gaat het hele akkoord niet door (`werk/projecten.mjs:145`, `werk/projecten.mjs:113`).
  - De fases worden gezet zoals bij PRJ-17 (`zetSoort`, `werk/projecten.mjs:111-138`); streefdata van fases komen nooit vanzelf (`werk/projecten.mjs:143`). Audit `project.bij_akkoord` (`werk/projecten.mjs:151`).
- **Gegevens:** schrijft `project` (`leider_id`, `streefdatum`, `soort`), `projectfase`, `projectstap`, `projectstap_weg`, `audit_event`.
- **Toets:** `werk/toets.mjs:5-6` en het blok `werk/toets.mjs:528` (projecten P3: akkoord maakt fases en leider).
- **Zekerheid:** `[gecontroleerd]` voor `bijAkkoord`; de aanroep in Sales is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bijAkkoord`, `soortVanOfferte` | `werk/projecten.mjs:147`, `werk/kern.mjs:195` |
| doorgeven aan Sales | `server.mjs:923` |
