# MLK-40 Werkblok vanuit de werklijst

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor een Doen-kaart vraagt de gebruiker een voorstel voor een werkblok in zijn agenda, zet het daarna met zijn klik en haalt het weer weg. De facade geeft de routes; de logica staat in `mail/planblok.mjs` (module mail-naar-werk).
- **Stand in v1:** aan voor de routes (`mail/routes.mjs:662-667`). `[gecontroleerd]` voor de facade.
- **Wie:** wie een grant heeft; verder de regels van `planblok.mjs` (niet gelezen).
- **Schermen:** de werklijst, Inplannen en Zet in agenda (`app.js:5461-5477`, `mailweergave.js:445-452`).
- **Routes, functie of taak:** `GET /api/v1/werkblok?thread=&todo=&stap=&duur=&gmail=` (`mail/routes.mjs:662-663`); `POST /api/v1/werkblok` (`mail/routes.mjs:664-666`); `POST /api/v1/werkblok/weg` (`mail/routes.mjs:667`).
- **Regels:** de GET geeft alleen in de toets een eigen agenda mee; in productie leest `planblok` zelf (`mail/routes.mjs:661-663`). De POST is idempotent per sleutel op een vaste vorm van het verzoek (`mail/routes.mjs:664-666`). Weghalen van een gezet blok gaat in het scherm via de mailactie `planblok` ongedaan (`app.js:5469`).
- **Gegevens:** via `planblok.mjs`: `mail_actie` (niet gelezen).
- **Toets:** `mail/toets.mjs:2529` (Inplannen op zijn klik), `mail/toets.mjs:2587-2624`.
- **Zekerheid:** `[gecontroleerd]` voor de routes; de regels van het werkblok zijn hier niet onderzocht.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De werkblokroutes, `werkblokVoorstel`, `zetWerkblok`, `haalWerkblokWeg` | `mail/routes.mjs:662`, `mail/planblok.mjs` |
| `werkblokZetten` | `app.js:5461` |
