# PDO-27 Een plek toevoegen of wijzigen

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een plek met nummer, naam, dek, plek, status, volgende stap, notitie en vrije kenmerken toevoegen of aanpassen.
- **Stand in v1:** achter de vlag `projectdoc.punten` (begint uit); zonder de vlag 404 (`werk/projectdoc.mjs:173`). `[gecontroleerd]`.
- **Wie:** het team en de partner van het project (`werk/projectdoc.mjs:173`, `server.mjs:343`).
- **Schermen:** Werk `#doc/<project>/plekken`: + Plek en een tik op een plek openen het formulier `puntBlad` (`werk/scherm.js:2398`, `werk/scherm.js:2519`, `werk/scherm.js:2561-2578`). Kenmerken als één regel per kenmerk "naam: waarde" (`werk/scherm.js:2567`, `werk/scherm.js:2574`).
- **Routes, functie of taak:** `POST /api/projectdocpunt/:id` (id = project) (`werk/projectdoc.mjs:190`), `PUT /api/projectdocpunt/:id` (id = plek) (`werk/projectdoc.mjs:200`); keuring `keurPunt` (`werk/projectdoc.mjs:111-134`).
- **Regels:** lengtes uit `PUNT_VELDEN` (`werk/projectdoc.mjs:108`); naam verplicht bij nieuw (`werk/projectdoc.mjs:120`); status uit de vijf (`werk/projectdoc.mjs:121`). Geen tekst die op een wachtwoord lijkt (een woord als wachtwoord, password, pincode, secret of api key gevolgd door : of =) in een veld of kenmerk (`werk/projectdoc.mjs:109`, `werk/projectdoc.mjs:117`, `werk/projectdoc.mjs:129`). Kenmerken: een object, hooguit 20, naam hooguit 40 en waarde hooguit 200 tekens; lege paren vallen weg (`werk/projectdoc.mjs:122-132`). Wijzigen met `row_version` (400 zonder, 409 bij verschil) (`werk/projectdoc.mjs:203-204`); zonder wijziging blijft alles staan (`werk/projectdoc.mjs:206`); de vorige waarden gaan in `projectdoc_versie` (`werk/projectdoc.mjs:207`). Audit `projectdoc.punt.nieuw` en `projectdoc.punt.wijzig` (`werk/projectdoc.mjs:196`, `werk/projectdoc.mjs:210`).
- **Gegevens:** schrijft `projectdoc_punt`, `projectdoc_versie`.
- **Toets:** `werk/toets-projectdoc.mjs:567`, `werk/toets-projectdoc.mjs:579`, `werk/toets-projectdoc.mjs:588`; via Claude `urenmcp/toets.mjs:567-572`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurPunt`, `GEHEIM`, `puntToegang`, `puntBlad` | `werk/projectdoc.mjs:111`, `werk/projectdoc.mjs:109`, `werk/projectdoc.mjs:173`, `werk/scherm.js:2561` |
