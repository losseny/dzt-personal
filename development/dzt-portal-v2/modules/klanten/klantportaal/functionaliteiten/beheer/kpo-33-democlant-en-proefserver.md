# KPO-33 De democlant en de proefserver

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een fictieve democlant met project, apparaten, tekening, kabels, tickets, offertes, zendingen, een Care-contract, servicebeurten en documenten, om het portaal te tonen en te toetsen. Daarnaast een lokale proefserver met een wegwerp-database waarin iedereen een vaste klant is.
- **Stand in v1:** aan als script; in productie volgens het commentaar alleen op het ja van de eigenaar (`klantportaal/demo.mjs:8`).
- **Wie:** wie het script draait.
- **Schermen:** de proefserver geeft `/mijn` op een lokale poort (`klantportaal/proef.mjs:95-97`).
- **Routes, functie of taak:** `maakDemo` (`klantportaal/demo.mjs:19-107`); los gedraaid `node klantportaal/demo.mjs` (`klantportaal/demo.mjs:110-123`); `klantportaal/proef.mjs` met `--project`, `--web`, `--integrator` en `--prospect` (`klantportaal/proef.mjs:8-13`).
- **Regels:** één keer: bestaat de democlant al, dan verandert er niets (`klantportaal/demo.mjs:20-21`). De klant heeft `demo = true`, zodat de Care-reis, de terugkerende tickets en het orderoverzicht hem overslaan (`klantportaal/demo.mjs:3-5`, `klantportaal/demo.mjs:22`). Tickets op niemands naam; het apparaat in storing heeft al een ticket (`klantportaal/demo.mjs:55-70`). Het Care-contract heeft bedrag 0 (`klantportaal/demo.mjs:94-96`). De PDF's en de tekening komen uit `klantportaal/demo/` (`klantportaal/demo.mjs:15`). De proefserver kopieert met `--project` één project alleen-lezend uit productie (`BEGIN READ ONLY`) en zet wie iets deed op de proefeigenaar (`klantportaal/proef.mjs:16-55`). Adressen en namen staan hard in de scripts, namen niet overgenomen (`klantportaal/demo.mjs:113`, `klantportaal/proef.mjs:66`, `klantportaal/proef.mjs:91`).
- **Gegevens:** schrijft `klant`, `project`, `projectdoc`, `projectdoc_tekening`, `projectdoc_pin`, `projectdoc_kabel`, `werkitem`, `werkbericht`, `apparaat`, `offerte`, `offerte_versie`, `zending`, `care_contract`, `werk_terugkerend`, `klant_document`; de proefserver ook `gebruiker`, `klant_toegang`, `feature_flag`.
- **Toets:** `klantportaal/toets.mjs:105`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakDemo`, `DEMO_NAAM` | `klantportaal/demo.mjs:19`, `klantportaal/demo.mjs:14` |
| `leesProject`, `zetProject` | `klantportaal/proef.mjs:16`, `klantportaal/proef.mjs:44` |
