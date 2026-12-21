# VRL-14 Verlof op Mijn week

**Module:** [Verlof](../verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Mijn week in de Uren-app toont per dag het eigen verlof (ook aangevraagd). Een goedgekeurde hele vakantiedag telt niet als gat, het weekdoel zakt met het goedgekeurde verlof en de strip van de vorm telt zo'n dag als vrij. Alleen de weergave verandert.
- **Stand in v1:** flag `verlof` (true) voor de eigenaar; voor het team achter `verlof.team` (false). Staat het uit of is er geen verbinding, dan toont Mijn week niets van verlof (`urenapp/urenapp.js:295-296`).
- **Wie:** ieder voor zichzelf.
- **Schermen:** Uren-app › Mijn week: de dagvensters (`urenapp/urenapp.js:505`), de kop van de weekagenda (`urenapp/urenapp.js:542-544`), een lege dag (`urenapp/urenapp.js:554`), de strip (`urenapp/urenapp.js:610`), het weekdoel "van <doel> (<verlof> verlof)" (`urenapp/urenapp.js:557-559`, `urenapp/urenapp.js:622`), de vorm (`urenapp/urenapp.js:297-299`, `urenapp/urenapp.js:583`, `urenapp/urenapp.js:596`). Het scherm Mijn week zelf hoort bij de module Uren.
- **Routes, functie of taak:** `GET /api/verlof?week=<maandag>` (`verlof/routes.mjs:175-176`); `verlofDagen` (`verlof/routes.mjs:43-45`).
- **Regels:** `week` moet een geldige datum zijn, anders 400 (`verlof/routes.mjs:176`, `verlof/routes.mjs:29`). Alleen de eigen rijen van de vrager, alleen `aangevraagd` en `goedgekeurd`, alleen de dagen van die week (`verlof/routes.mjs:43-44`, `verlof/routes.mjs:176`). Per dag `datum`, `soort`, `deel`, `min`, `status` en `heel` (een hele vakantiedag); geen notitie (`verlof/routes.mjs:45`). Overwerk heeft geen dagen (`verlof/routes.mjs:33`, `verlof/routes.mjs:36`). Geen gat: een goedgekeurde hele vakantiedag (`urenapp/urenapp.js:325`, `urenapp/urenapp.js:327`). Weekdoel = `norm_min` min alle goedgekeurde minuten verlof van die week, niet onder nul (`urenapp/urenapp.js:558-559`). De vorm vraagt drie weken op en neemt de goedgekeurde hele vakantiedagen (`urenapp/urenapp.js:297-299`).
- **Gegevens:** leest `verlof`.
- **Toets:** `verlof/toets.mjs:151-156` (alleen eigen dagen, zonder notitie, 400 bij een ongeldige week, een ander ziet niets). Het scherm zelf: geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Tak `week` in `'GET /api/verlof'`, `verlofDagen` | `verlof/routes.mjs:176`, `verlof/routes.mjs:43` |
| `verlofOp`, `vrijeDag`, `verlofTekst`, `verlofMin` | `urenapp/urenapp.js:324`, `urenapp/urenapp.js:325`, `urenapp/urenapp.js:326`, `urenapp/urenapp.js:558` |
