# KLA-30 Logo via de klantkaart van het team

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** hetzelfde opgehaalde logo als in KLA-04, maar na de rechtencheck van de klantkaart van het team.
- **Stand in v1:** achter de flag `werk` (`klanten/team.mjs:66-69`, `klanten/team.mjs:298`). `[gecontroleerd]`.
- **Wie:** zoals KLA-27 (`klanten/team.mjs:298`).
- **Schermen:** portaal `/werk#klanten` en `/werk#klant/<id>` (`klantLogo`, `werk/scherm.js:705-713`); de zoekresultaten in de schil (`dzt-schil.js:1098`).
- **Routes, functie of taak:** `GET /api/werkklant/:id/logo` (`klanten/team.mjs:297-300`), daarna `logoRoute` (`klanten/routes.mjs:218`).
- **Regels:** eerst `klantVoor`, dan dezelfde regels als KLA-04 (`klanten/team.mjs:298-299`). Zonder logo toont het scherm de initialen zonder rechtsvormen en lidwoorden (`werk/scherm.js:706`).
- **Gegevens:** zoals KLA-04.
- **Toets:** geen toets gevonden die deze route aanroept.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/werkklant/:id/logo'` | `klanten/team.mjs:297` |
