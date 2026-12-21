# PRJ-22 Een taak wijzigen

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in het taakvenster tekst, fase, omschrijving, status, wacht-tekst, tags, wie (of een naam buiten DZT), datum, prioriteit, inkoopstap, bespreken met de klant en de tekst voor de klant en de actiehouder bij de klant zetten. Ook: afvinken met het vinkje, slepen naar een andere fase en een taak naar een ander project verplaatsen.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:839`).
- **Wie:** wat iemand mag, hangt af van de rol (`werk/projecten.mjs:839-913`):
  - het team (`werk.gebruiken`): alle velden (`werk/projecten.mjs:856-903`);
  - een partner van het project: status, bespreken, tekst voor de klant, wacht-tekst en omschrijving (`werk/projecten.mjs:848-855`);
  - wie de taak op zijn naam heeft zonder `werk.gebruiken` (de stagiair met `werk.eigen`): alleen de status (`werk/projecten.mjs:836`, `werk/projecten.mjs:842`, `werk/projecten.mjs:913`, `server.mjs:335`).
- **Schermen:** Werk, projectpagina: een tik op een taak opent het taakvenster dat vanzelf opslaat (`stapBlad`, `werk/scherm.js:4178-4261`; `autoBlad`, `werk/scherm.js:4267-4284`); de partner krijgt een kleiner venster (`werk/scherm.js:4234-4240`). Het vinkje Klaar met Ongedaan (`vinkje`, `werk/scherm.js:4086-4098`). Slepen aan de greep naar een fase of Zonder fase met Ongedaan (`werk/scherm.js:4116-4127`). Ook vanuit Mijn werk en Wie doet wat (`werk/scherm.js:1177`, `werk/scherm.js:3288`; zie [koppelingen](../../koppelingen.md)).
- **Routes, functie of taak:** `PUT /api/projectstappen/:id` (`werk/projecten.mjs:838-931`).
- **Regels:**
  - `row_version` moet kloppen; het project is niet afgerond (`werk/projecten.mjs:843-844`).
  - Status `todo`, `bezig`, `wacht` of `klaar` (`werk/projecten.mjs:45`, `werk/projecten.mjs:846`). Naar klaar zet `af_op` en `af_door`, terug haalt ze weg (`werk/projecten.mjs:914`). Naar bezig zet `bezig_sinds` op nu of een meegegeven tijd van hooguit 366 dagen terug (`werk/projecten.mjs:916-919`).
  - Wie: iemand uit het team of een partner van dit project, of niemand; een toewijzing haalt `eigenaar_naam` weg (`werk/projecten.mjs:858-862`). `eigenaar_naam` 1 tot 80 tekens, alleen als niemand van DZT de taak heeft (`werk/projecten.mjs:864-868`).
  - Prioriteit 1 tot 4, inkoop 1 tot 5, omschrijving hooguit 20000, tags hooguit 8 van hooguit 30 tekens, wacht-tekst hooguit 200 (`werk/projecten.mjs:869-875`, `werk/projecten.mjs:853`).
  - Actiehouder bij de klant: een actief klantaccount van de klant van dit project, of null (`werk/projecten.mjs:877-882`).
  - Fase: een fase van dit project of null; de taak komt achteraan; hooguit 999 (`werk/projecten.mjs:884-889`).
  - Naar een ander project: alleen het team, alleen een lopend project, zonder `fase_id` en niet samen met wacht op taken; de taak komt in Zonder fase; wie hem had houdt hem alleen als hij ook in het nieuwe project mag; actiehouder en relaties gaan eraf (`werk/projecten.mjs:893-902`, `werk/projecten.mjs:925`).
  - Elke wijziging zet `nog_naar_notion` en `gewijzigd` (`werk/projecten.mjs:921`). Audit `projectstap.gewijzigd` met de velden (`werk/projecten.mjs:928-929`).
  - Wacht op taken en het vanzelf verder gaan: PRJ-24.
- **Gegevens:** schrijft `projectstap`, `projectstap_relatie`, `project_log`, `project.row_version`, `audit_event`; leest `gebruiker`, `rol_permissie`, `project_partner`, `klant_toegang`, `projectfase`.
- **Toets:** `werk/toets.mjs:563`; `werk/toets-partner.mjs:131`; `urenmcp/toets.mjs:541`.
- **Zekerheid:** `[gecontroleerd]`; welke inbox-meldingen een database-trigger bij toewijzen of een statuswijziging maakt, is niet gelezen `[onbekend]` (`migraties/1151-projectstap-enige-taak.sql:4` noemt die triggers).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/projectstappen/:id'`, `STAP_STATUS`, `tagsVan` | `werk/projecten.mjs:838`, `werk/projecten.mjs:45`, `werk/kern.mjs:284` |
| `stapBlad`, `autoBlad`, `vinkje`, `stapRij` | `werk/scherm.js:4178`, `werk/scherm.js:4267`, `werk/scherm.js:4086`, `werk/scherm.js:4099` |
