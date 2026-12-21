# KLA-32 Maak klant of Hoort bij

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een signaal de klant maken (direct of via een integrator, desgewenst met een project voor de uren), of het signaal aan een bestaande klant hangen. Het domein gaat op het profiel en een ticket krijgt de klant.
- **Stand in v1:** achter `klant.signaal` of `klant.signaal.schaduw`; uit geeft 404 (`klanten/nieuw.mjs:123`). In de schaduw komen er geen signalen in beeld, dus geen knop (`klanten/nieuw.mjs:131`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`klanten/nieuw.mjs:123`).
- **Schermen:** portaal `/portaal#feedback`, knoppen Maak klant en Hoort bij <klant> met de velden naam, Direct of Via en Ook een project (`portaal/portaal.js:1700-1716`).
- **Routes, functie of taak:** `POST /api/nieuweklant` (`klanten/nieuw.mjs:140-182`), `takenVoor` (`klanten/nieuw.mjs:115-120`).
- **Regels:** geen onbekende velden; een geldige sleutel (`domein:`, `adres:` of `ticket:`); een naam bij nieuw, of een bestaande klant zonder naam en zonder integrator (`klanten/nieuw.mjs:124`, `klanten/nieuw.mjs:142-143`); project een naam of niets (`klanten/nieuw.mjs:144`); een signaal dat al afgehandeld is geeft 409 (`klanten/nieuw.mjs:145`); de integrator is actief en loopt zelf niet via een ander (`klanten/nieuw.mjs:146-151`); de nieuwe klant met een eigen `INSERT`, audit `klant.aangemaakt` met bron `signaal` (`klanten/nieuw.mjs:157-161`); bij een domein en `crm.postgres` aan gaat het domein op het profiel via KLA-13 (`klanten/nieuw.mjs:162-163`); een project krijgt de urentaken van het nieuwste lopende project van de integrator of de klant, anders van het nieuwste lopende project; zonder taken 409 (`klanten/nieuw.mjs:114-120`, `klanten/nieuw.mjs:166-167`); geen tweede project met dezelfde naam (`geenDubbel`, `klanten/nieuw.mjs:168`); het project is factureerbaar met nacalculatie (`klanten/nieuw.mjs:169`), audit `project.aangemaakt` (`klanten/nieuw.mjs:171`); een ticket krijgt de klant en het project alleen als het nog geen klant had, audit `werk.klant` (`klanten/nieuw.mjs:174-178`); het signaal gaat met keuze `gemaakt` in `klant_signaal` (`klanten/nieuw.mjs:179`). In het log alleen ids (`klanten/nieuw.mjs:180`).
- **Gegevens:** schrijft `klant`, `project`, `project_taak`, `werkitem`, `klant_signaal`, `klant.profiel` of `crm_pagina`, `externe_ref`, `audit_event`; leest `taak`.
- **Toets:** `klanten/toets-nieuw.mjs:70` (via de integrator met project), `klanten/toets-nieuw.mjs:84` (hoort bij).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/nieuweklant'`, `takenVoor`, `sleutelOk` | `klanten/nieuw.mjs:140`, `klanten/nieuw.mjs:115`, `klanten/nieuw.mjs:124` |
