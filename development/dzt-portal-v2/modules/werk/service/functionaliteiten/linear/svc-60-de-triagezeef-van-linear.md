# SVC-60 De triagezeef van Linear

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk kwartier tussen 07:00 en 20:00 de triage van Linear-team Service lezen en arm/disarm-meldingen van één klantsysteem en nieuwsbrieven op de geannuleerde status zetten. Met een hartslag: blijft de arm/disarm-melding twee werkdagen weg, dan is dat rood. Een scherm in Command toont wat de zeef deed.
- **Stand in v1:** achter `cc.triage` en `cc.triage.live`, beide beginwaarde false (`migraties/505-triage.sql:14-16`); live uit is schaduw (`triage/ronde.mjs:79-84`). Na de overstap weigert het slot de mutation (`werk/OVERSTAP.md:41`) en verdwijnt het scherm uit Instellingen (`app.js:3133-3135`). `[gecontroleerd]`.
- **Wie:** het scherm en de route alleen de eigenaar (`triage/routes.mjs:8`, `app.js:3135`).
- **Schermen:** Command, Instellingen, tab Linear-triage (`app.js:8541-8554`).
- **Routes, functie of taak:** `GET /api/triage` (`triage/routes.mjs:7-14`); taak `triage`, elke `15 * 60_000` ms, alleen 07:00 tot 20:00 (`server.mjs:2084-2089`); `triageRonde` (`triage/ronde.mjs:56-104`), `hartslag` (`triage/ronde.mjs:112-119`); de zeven `zeefTriage` en `zeefBulk` (`triage/triagezeef.mjs:115`, `triage/bulkmail.mjs:214`).
- **Regels:** de geannuleerde status van het team wordt als id gelezen, nooit op naam; zonder die status niets (`triage/ronde.mjs:61-64`). Hooguit 60 issues lezen en 24 dichtzetten per ronde (`triage/ronde.mjs:19`, `triage/ronde.mjs:78`). De arm/disarm-zeef: exacte titel, team, status triage, vaste opening, vaste aanleiding en "System Armed" of "Disarmed" (`triage/triagezeef.mjs:84-108`; titel met klantnaam niet overgenomen). De nieuwsbriefzeef: een spoor van een campagneplatform en niets wat naar geld, inlog of bijlage wijst (`triage/bulkmail.mjs:187-206`). Een los bestand in de omschrijving blijft staan (`triage/ronde.mjs:30-39`). Vlak voor het schrijven opnieuw lezen en zeven en de schakelaars opnieuw; daarna teruglezen; alleen `stateId` (`triage/ronde.mjs:85-101`). In `triage_actie` alleen sleutel, soort, spoor, stand en code (`triage/ronde.mjs:69-71`). Het scherm toont de stand, de hartslag en de laatste 30 acties (`triage/routes.mjs:9-13`, `app.js:8541-8554`).
- **Gegevens:** schrijft en leest `triage_actie`.
- **Toets:** `triage/toets.mjs` (tegen een nagebootste Linear).
- **Zekerheid:** `[gecontroleerd]`; van de zeven zijn de kernfuncties gelezen, de lijsten met sporen niet regel voor regel.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `triageRonde`, `oordeel`, `alsOmschrijving`, `hartslag` | `triage/ronde.mjs:56`, `triage/ronde.mjs:44`, `triage/ronde.mjs:33`, `triage/ronde.mjs:112` |
| `herkenRuis`, `beoordeelHartslag`, `herkenBulk`, `beschermdDoor` | `triage/triagezeef.mjs:84`, `triage/triagezeef.mjs:160`, `triage/bulkmail.mjs:187`, `triage/bulkmail.mjs:174` |
| `toonTriage` | `app.js:8541` |
