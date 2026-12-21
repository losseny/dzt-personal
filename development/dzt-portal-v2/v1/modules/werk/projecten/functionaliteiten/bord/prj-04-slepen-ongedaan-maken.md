# PRJ-04 Slepen ongedaan maken

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Ongedaan na het slepen van een kaart zet de fases terug naar de stand van vlak voor die sleep.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:175`).
- **Wie:** `werk.gebruiken`.
- **Schermen:** de melding met Ongedaan na een sleep (`meldOngedaan`, `werk/scherm.js:1719-1722`, `werk/scherm.js:1949-1950`).
- **Routes, functie of taak:** `POST /api/werkprojecten/:id/fasestand` (`werk/projecten.mjs:774-786`).
- **Regels:**
  - De browser stuurt geen fases mee; de server leest de vorige stand uit de audit `project.kolom` met dezelfde `row_version` (`werk/projecten.mjs:778-779`).
  - Is er sindsdien iets aan het project veranderd, dan 409 (`werk/projecten.mjs:780`).
  - Alleen fases die nog bij het project horen worden teruggezet (`werk/projecten.mjs:781-782`). Audit `project.fasestand` (`werk/projecten.mjs:784`).
- **Gegevens:** leest `audit_event`; schrijft `projectfase`, `project.row_version`, `audit_event`.
- **Toets:** `werk/toets.mjs:1062`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werkprojecten/:id/fasestand'` | `werk/projecten.mjs:774` |
| `meldOngedaan` | `werk/scherm.js:1720` |
