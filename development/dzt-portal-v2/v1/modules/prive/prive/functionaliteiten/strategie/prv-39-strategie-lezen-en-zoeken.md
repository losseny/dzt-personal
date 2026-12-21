# PRV-39 Strategie: vragen, besluiten en documenten lezen en zoeken

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een scherm met de strategische vragen (nieuwste eerst) met status, context, het advies per adviseur, de synthese, de eerste
  stap en het besluit; daaronder de strategiedocumenten en het panel van adviseurs. Een zoekveld zoekt in vragen en besluiten.
- **Stand in v1:** aan; geen flag (`strategie/routes.mjs:19-20`).
- **Wie:** de eigenaar; ieder ander (ook een andere admin) en de agent 404 (`strategie/routes.mjs:20`).
- **Schermen:** portaal `/portaal#strategie`, `strategieScherm` (`portaal/portaal.js:2483-2522`, `portaal/portaal.js:2790`); menu Strategie
  onder Bedrijf (`dzt-schil.js:687`).
- **Routes, functie of taak:** `GET /api/strategie?q=&status=` (`strategie/routes.mjs:30-42`).
- **Regels:**
  - Zoekterm hooguit 100 tekens, over vraag, context, synthese, eerste stap, besluit, advies en de naam van de gekoppelde kans, klant of
    project (`strategie/routes.mjs:32`, `strategie/routes.mjs:35`).
  - Status `open`, `besloten` of `herzien`, anders 400 (`strategie/routes.mjs:33`).
  - Hooguit 200 vragen (`strategie/routes.mjs:38`).
  - Het antwoord bevat ook de documenten, de adviseurs en de vaste prompt (`strategie/routes.mjs:39-41`, `strategie/kern.mjs:10-12`,
    inhoud niet overgenomen).
  - Het scherm zoekt 400 ms na het laatste teken of meteen op Enter en negeert een verouderd antwoord (`portaal/portaal.js:2499`,
    `portaal/portaal.js:2504-2505`).
  - Het scherm heeft geen knop om iets toe te voegen of te wijzigen; nieuwe vragen gaan via Claude (`portaal/portaal.js:2511`).
- **Gegevens:** leest `strategie_vraag`, `strategie_document`, `strategie_adviseur`, `deal`, `klant`, `project`.
- **Toets:** `strategie/toets.mjs:81`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakStrategieRoutes`, `'GET /api/strategie'` | `strategie/routes.mjs:19`, `30` |
| `strategieScherm` | `portaal/portaal.js:2483` |
