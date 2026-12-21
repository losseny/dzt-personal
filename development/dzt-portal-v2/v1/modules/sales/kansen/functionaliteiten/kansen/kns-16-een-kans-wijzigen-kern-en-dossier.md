# KNS-16 Een kans wijzigen: kerngegevens en dossier

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** naam, fase, eigenaar, waarde, kans, verwachte sluiting, klant, partner, project, prioriteit, archetype, scope, land, e-mailadres, documentnummer, projectnaam, samenvatting en de vijf dossiervelden (wat speelt er, huidige stack, DZT-positie, voortgang, volgende stap) wijzigen.
- **Stand in v1:** aan; zie KNS-13 voor de flag. `[gecontroleerd]`.
- **Wie:** de eigenaar (`cc.eigenaar` en het adres van de eigenaar) altijd; een ander alleen met de flag `sales.eigen_pipeline` aan en het recht `deal.lezen` (lezen) of `deal.schrijven` (schrijven); nooit het agent-account (`salesdb/kansen.mjs:255-260`).
- **Schermen:** DZT Sales › kans: het formulier met de kern (`salesapp/salesapp.js:545-573`) en het formulier Context en voortgang (`salesapp/salesapp.js:591-597`). Prioriteit, archetype, scope, land, e-mail, documentnummer, projectnaam en samenvatting hebben geen veld in dit scherm.
- **Routes, functie of taak:** `PUT /api/kansen/:id` met `versie` (`salesdb/kansen.mjs:312-317`); `wijzigKans` (`salesdb/kansen.mjs:167-193`). `wijzigKans` is ook de schrijver voor KNS-05 en KNS-27.
- **Regels:** `versie` (de `row_version` die het scherm zag) is verplicht; een andere versie geeft 409 en niets geschreven (`salesdb/kansen.mjs:314`, `salesdb/kansen.mjs:171`). Keuring per veld in `VELDEN` (`salesdb/kansen.mjs:44-75`): naam tot 200 tekens; fase een van de zes; waarde in euro's exclusief btw, als getal of tekst met punt of komma, 0 tot 100.000.000, hooguit twee decimalen, opgeslagen in centen, leeg = onbekend; kans een heel getal 0 tot 100; prioriteit, archetype, scope en land uit vaste lijsten (`salesdb/kansen.mjs:24-29`); documentnummer tot 60 tekens; samenvatting tot 400; dossiervelden tot 20000. Alleen wat echt anders is, wordt geschreven (`salesdb/kansen.mjs:174`, `salesdb/kansen.mjs:179`). Een gekozen klant of partner wist de twijfel uit de import (`salesdb/kansen.mjs:182-183`). `gewijzigd` en `dzt_bewerkt` worden nu, `row_version` + 1 (`salesdb/kansen.mjs:183`). Historie per veld met oud en nieuw; audit `deal.gewijzigd` met alleen de veldnamen (`salesdb/kansen.mjs:190-191`). Een wijziging van fase of waarde is geen contactmoment (`salesapp/salesapp.js:589`). Het scherm stuurt alleen de gewijzigde velden (`salesapp/salesapp.js:563-566`).
- **Gegevens:** schrijft `deal`, `deal_historie`, `audit_event`; leest `klant`, `gebruiker`, `project`.
- **Toets:** `salesdb/toets-kansen.mjs:54` (G: versie), `salesdb/toets-kansen.mjs:90` (A: fase overal gelijk), `salesdb/toets-kansen.mjs:145` (twijfel opgelost).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/kansen/:id'`, `wijzigKans`, `VELDEN`, `KEUZES` | `salesdb/kansen.mjs:312`, `salesdb/kansen.mjs:167`, `salesdb/kansen.mjs:44`, `salesdb/kansen.mjs:24` |
| `kernOpslaan`, het formulier dossier | `salesapp/salesapp.js:557`, `salesapp/salesapp.js:592` |
