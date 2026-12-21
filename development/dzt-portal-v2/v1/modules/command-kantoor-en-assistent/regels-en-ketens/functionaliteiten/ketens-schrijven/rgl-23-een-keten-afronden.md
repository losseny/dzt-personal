# RGL-23 Een keten afronden

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar zet een keten zonder open stappen op Klaar.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** de eigenaar (`ketens/routes.mjs:130`). Nooit automatisch (commentaar `ketens/schrijf.mjs:198`).
- **Schermen:** Ketens, knop Keten afronden met bevestiging (`app.js:8519-8520`).
- **Routes, functie of taak:** `POST /api/ketens` met `{ rondAf: { keten } }` (`ketens/routes.mjs:138-142`); `rondAf` (`ketens/schrijf.mjs:199-206`), `planRondAf` (`ketens/schrijf.mjs:165-172`).
- **Regels:**
  - Keten zakelijk en nog niet Klaar; er mag geen stap meer open staan (`ketens/schrijf.mjs:165-172`). Een gepauzeerde keten wordt hier niet geweigerd (`ketens/schrijf.mjs:169`).
  - Status `Klaar`, `Afgevinkt` en Laatste beweging, daarna teruglezen (`ketens/schrijf.mjs:17-20`, `ketens/schrijf.mjs:204`).
  - Audit `keten.afgerond` (`ketens/routes.mjs:140`).
- **Gegevens:** schrijft de keten; `audit_event`.
- **Toets:** `ketens/toets.mjs:148`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `rondAf`, `planRondAf` | `ketens/schrijf.mjs:199`, `ketens/schrijf.mjs:165` |
