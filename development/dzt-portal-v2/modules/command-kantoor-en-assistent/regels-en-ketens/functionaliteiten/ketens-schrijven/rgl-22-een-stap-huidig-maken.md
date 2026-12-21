# RGL-22 Een stap huidig maken

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in een keten zonder huidige stap zet de eigenaar een stap op Open of Wacht op Huidige stap.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** de eigenaar (`ketens/routes.mjs:130`); ook de ronde van RGL-30.
- **Schermen:** Ketens, knop Maak huidig met bevestiging (`app.js:8518`, `app.js:8502-8506`); Vandaag, actie `maak-huidig` (`app.js:7992`).
- **Routes, functie of taak:** `POST /api/ketens` met `{ maakHuidig: { keten, stap } }` (`ketens/routes.mjs:133-137`); `maakHuidig` (`ketens/schrijf.mjs:186-196`), `planMaakHuidig` (`ketens/schrijf.mjs:151-162`), `zetStatus` (`ketens/schrijf.mjs:174-183`).
- **Regels:**
  - Keten zakelijk, niet Klaar of Gepauzeerd; nog geen huidige stap; de stap hoort bij de keten en staat op Open of Wacht (`ketens/schrijf.mjs:151-162`).
  - Daarna de stap zelf nog eens lezen (een query kan achterlopen) en opnieuw keuren (`ketens/schrijf.mjs:191-193`).
  - Schrijven, teruglezen en de stand een minuut onthouden voor het scherm (`ketens/schrijf.mjs:177-182`).
  - Audit `keten.maak_huidig` met de stap (`ketens/routes.mjs:135`).
- **Gegevens:** schrijft Status en Laatste beweging; `audit_event`.
- **Toets:** `ketens/toets.mjs:148`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakHuidig`, `planMaakHuidig`, `zetStatus` | `ketens/schrijf.mjs:186`, `ketens/schrijf.mjs:151`, `ketens/schrijf.mjs:174` |
