# PRJ-38 De standregel per project (kleur, zin en vorm)

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per lopend project een kleur (rood, oranje of groen) en één zin, berekend uit de uitvoerdatum, de voorbereiding, de uitvoerder, taken over de datum, open vragen uit de agenda en Care Plus. Op de projectpagina ook de vorm: de kleur aan het eind van elk van de laatste vijf weken. Een regel, geen AI.
- **Stand in v1:** aan; alleen lezen en los van de schakelaar `project_auto` (`werk/projectauto.mjs:11`).
- **Wie:** het team; niet voor een partner (`werk/projecten.mjs:325`, `werk/projecten.mjs:437`).
- **Schermen:** Werk, bordkaart en kop van de projectpagina (`standTag`, `werk/scherm.js:1713`, `werk/scherm.js:1959`, `werk/scherm.js:2182`); de vorm als vijf stippen (`vijfStippen`, `werk/scherm.js:1708-1712`); het portaal (zie PRJ-41).
- **Routes, functie of taak:** geen eigen route; `standenVan` (`werk/projectauto.mjs:236-258`), `standregel` (`werk/projectauto.mjs:178-204`), `weekVorm` (`werk/projectauto.mjs:211-218`), aangeroepen in `GET /api/werkprojecten`, `GET /api/werkprojecten/:id` en `GET /api/projectaandacht`.
- **Regels:**
  - De voorbereiding is de fase vóór de eerste fase met Uitvoering of Upgrade in de naam, anders fase 1; het percentage is het deel klare stappen daarin, of 100 als die fase af is (`werk/projectauto.mjs:167-171`, `werk/projectauto.mjs:183-184`).
  - Rood: Care Plus verloopt vóór de uitvoering, of Care Plus onbekend bij soort `upgrade`; of de uitvoering binnen 7 dagen met minder dan 80% voorbereid of zonder uitvoerder; of de uitvoering voorbij terwijl de kolom nog plan, voorbereiding of uitvoering is (`werk/projectauto.mjs:181`, `werk/projectauto.mjs:190-191`).
  - Oranje: binnen 14 dagen en minder dan 50%; geen datum en geen streefdatum met open taken; geen uitvoerder binnen 30 dagen; taken over de datum; open vragen uit de agenda (`werk/projectauto.mjs:192-193`).
  - Bij soort `levering` tellen geen datum en geen uitvoerder niet mee (`werk/projectauto.mjs:186-189`).
  - Care Plus komt uit de actuele licenties van het project, of van de klant zonder project; bekend = er is een einddatum (`werk/projectauto.mjs:231-235`, `werk/projectauto.mjs:244-245`).
  - De vorm rekent terug uit `af_op`; een taak zonder aanmaakdatum telt terug alsof hij er al was (`werk/projectauto.mjs:206-218`).
  - Op het bord bepaalt de kleur de volgorde (`werk/projecten.mjs:327`).
- **Gegevens:** leest `projectfase`, `projectstap`, `project_auto`, `licentie`.
- **Toets:** zelftoets `node werk/projectauto.mjs toets` (`werk/projectauto.mjs:558-595`); `werk/toets-projectauto.mjs:70-82`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `standregel`, `weekVorm`, `standenVan`, `voorbereidingVan`, `careVan` | `werk/projectauto.mjs:178`, `werk/projectauto.mjs:211`, `werk/projectauto.mjs:236`, `werk/projectauto.mjs:167`, `werk/projectauto.mjs:231` |
| `standTag`, `vijfStippen` | `werk/scherm.js:1713`, `werk/scherm.js:1710` |
