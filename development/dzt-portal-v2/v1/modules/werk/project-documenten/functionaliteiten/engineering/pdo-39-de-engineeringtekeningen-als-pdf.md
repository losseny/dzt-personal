# PDO-39 De engineeringtekeningen als PDF

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een PDF met het rackschema en de single line per rack en een laatste blad met de controle van de bron, op A3 liggend, gemaakt uit de stand van nu en nooit bewaard.
- **Stand in v1:** aan (`werk/projectdoc.mjs:756-768`). `[gecontroleerd]`.
- **Wie:** het team en de partner van het project (`werk/projectdoc.mjs:758`, `server.mjs:343`).
- **Schermen:** Werk `#doc/<project>/engineering`, knop "Tekeningen (PDF)" als er kabels zijn (`werk/scherm.js:2748`).
- **Routes, functie of taak:** `GET /api/projectdocschema/:id` (`werk/projectdoc.mjs:757`); `engineeringHtml` (`werk/engineering.mjs:427`) en `maakPdf` (`werk/projectdoc.mjs:12`).
- **Regels:** 404 als er geen kabel aan een rack is (`werk/projectdoc.mjs:762`). De voet noemt de bron en de datum van de laatste wijziging aan een kabel (`werk/projectdoc.mjs:764-767`). `engineeringHtml` in `werk/engineering.mjs`, sinds 21 december 2026 deel van deze module (eerder PRJ-56 in Projecten):
  - Een rack is elk kabeleinde met RACK in het werfnummer of de naam (`werk/engineering.mjs:423-424`, `werk/engineering.mjs:128`). Per rack eerst een rackschema, dan de single line in delen (`werk/engineering.mjs:430-435`).
  - Het rackschema tekent 42 U met de producten uit de productenlijst op hun slot en de patchpanelen uit de kabels; wat geen plek heeft, staat onder "Zonder rackpositie in de lijst". Ernaast een tabel van de kabels op dit rack: paneel en poort (als er patchpoorten zijn), kabel, type, dek, ruimte, het andere eind, het apparaat, model, IP en werfnummer (`werk/engineering.mjs:398-421`).
  - De single line toont per kabel aan het rack het apparaat en wat daarachter hangt, ook achter een kind; een kabel van een UPS telt als voeding en staat als UPS bij het apparaat (`boom`, `werk/engineering.mjs:329-355`, `werk/engineering.mjs:361`). Het apparaat uit de documentatie wint voor naam, model en IP (`werk/engineering.mjs:366-369`). Hooguit 22 regels per blad (`PER_BLAD`, `werk/engineering.mjs:357`, `werk/engineering.mjs:370-375`). Een kabel van het type cat is een doorgetrokken lijn, een ander type gestreept (`werk/engineering.mjs:358`, `werk/engineering.mjs:362`).
  - Het laatste blad "Controle van de bron" telt de punten van `controle` (zie [PDO-33](pdo-33-de-kabellijst-en-de-samenvatting-lezen.md)) en zet bovenaan hoeveel kabels op geen enkele single line staan (`werk/engineering.mjs:436-438`).
  - Elk blad heeft een kop met het logo, de titel en DZ Technologies. Onderaan staat een voet met klant en project, de bron, de datum en "Blad i van n" (`werk/engineering.mjs:452-453`). Pagina A3 liggend (`werk/engineering.mjs:441`).
- **Gegevens:** leest `projectdoc_kabel`, `projectdoc_engineering`, `projectdoc`, `project`, `klant`.
- **Toets:** `werk/toets-projectdoc.mjs:134`, `werk/toets-projectdoc.mjs:137` (`boom`, `controle`, `engineeringHtml`).
- **Zekerheid:** `[gecontroleerd]`; `werk/engineering.mjs` is op 21 december 2026 helemaal gelezen in de kopie op het meetpunt. Hoe de PDF er in een viewer uitziet, is niet bekeken `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/projectdocschema/:id'`, `engineeringHtml` | `werk/projectdoc.mjs:757`, `werk/engineering.mjs:427` |
| `rackBlad`, `singleLine`, `boom`, `racksVan` | `werk/engineering.mjs:398`, `werk/engineering.mjs:365`, `werk/engineering.mjs:330`, `werk/engineering.mjs:424` |
