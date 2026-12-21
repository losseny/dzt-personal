# MKT-02 De rol marketing voor een externe redacteur

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een account met de rol `marketing` ziet op elk adres alleen Marketing, `GET /api/ik` en Feedback. De rest van het portaal geeft 404; `/` opent de schil van Marketing.
- **Stand in v1:** aan, zodra er een account met deze rol is; de module zelf staat achter de flag `marketing` (MKT-01). `[gecontroleerd]`.
- **Wie:** de rol `marketing` (in `ROLLEN`, `server.mjs:324`; toegestaan in de database door `migraties/1160-marketing.sql:8-9`). Volgens het commentaar heeft de rol geen permissies in `rol_permissie` (`migraties/1160-marketing.sql:6-7`). Het account maakt de beheerder in Command bij Accounts (`app.js:2857`, hint in `marketing/scherm.js:259`).
- **Schermen:** `/marketing`; geen inbox (`/inbox.js` laadt alleen voor wie niet extern is, `marketing/scherm.js:283-284`); geen Video's en geen Beheer (`marketing/scherm.js:270`).
- **Routes, functie of taak:** `MARKETING_ROUTES` en `marketingMag` (`server.mjs:348-350`), `MARKETING_STATISCH` (`server.mjs:351`), het slot in de router (`server.mjs:1559-1564`).
- **Regels:** toegestaan zijn `GET /api/ik`, `GET` en `POST /api/marketing`, `GET`, `PUT` en `DELETE /api/marketing/:id`, `POST /api/marketing/:id/status` en `/beeld`, `GET` en `DELETE /api/marketingbeeld/:id`, `GET` en `POST /api/feedback` (`server.mjs:348-349`). Statische bestanden mogen als ze in `MARKETING_STATISCH` staan of geen `.html` of `.js` zijn (`server.mjs:1562`). Pilaren, leden en video's staan niet in de lijst (`server.mjs:348-349`). De schil sluit de rol uit van team-onderdelen zoals zoeken en het dashboard (`dzt-schil.js:661-662`, `dzt-schil.js:982`, `dzt-schil.js:986`). In `GET /api/marketing` krijgt het scherm `extern: true` (`marketing/routes.mjs:74`).
- **Gegevens:** `gebruiker.rol`.
- **Toets:** `marketing/toets.mjs:52-56` (de lijst), `marketing/toets.mjs:95` (het tweede slot tegen het toetscluster).
- **Zekerheid:** `[gecontroleerd]`; of de rol in productie rechten in `rol_permissie` heeft, is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `MARKETING_ROUTES`, `marketingMag`, `MARKETING_STATISCH` | `server.mjs:348`, `server.mjs:350`, `server.mjs:351` |
| Het slot voor `ik.rol === 'marketing'` | `server.mjs:1560` |
