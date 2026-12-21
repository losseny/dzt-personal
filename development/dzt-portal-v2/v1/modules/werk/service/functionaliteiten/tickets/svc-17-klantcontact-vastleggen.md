# SVC-17 Klantcontact vastleggen

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** gebeld, gemaild buiten de supportmailbox, op bezoek, chat of anders: een eigen regel in het werklog, zodat Laatste klantcontact op Stand van zaken klopt. Er gaat niets naar de klant.
- **Stand in v1:** achter `werk` en `werk.schrijver`. `[gecontroleerd]`.
- **Wie:** wie het item mag wijzigen.
- **Schermen:** Klantcontact vastleggen onder het werklog (`werk/scherm.js:1060`, `werk/scherm.js:1240-1245`).
- **Routes, functie of taak:** `POST /api/werk/:id/contact` (`werk/routes.mjs:579-588`).
- **Regels:** kanaal telefoon, mail, bezoek, chat of anders (`werk/routes.mjs:38`, `werk/routes.mjs:581`); tekst 1 tot 10000 tekens (`werk/routes.mjs:582`). Soort `contact`, altijd intern, met het kanaal (`werk/routes.mjs:583-584`, `migraties/1168-service-los.sql:8-10`). Audit `werkitem.contact` (`werk/routes.mjs:586`).
- **Gegevens:** schrijft `werkbericht`, `werkitem` (`gewijzigd`).
- **Toets:** `werk/toets-service.mjs` (klantcontact).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werk/:id/contact'`, `KANALEN` | `werk/routes.mjs:579`, `werk/routes.mjs:38` |
| `contactBlad` | `werk/scherm.js:1240` |
