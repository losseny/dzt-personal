# IDT-27 Slot voor de rollen partner, marketing, klant en kantoorscherm

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een account met een van deze vier rollen ziet op elk adres alleen zijn eigen onderdeel. `/` geeft de schil van dat onderdeel; elk ander pad buiten de lijst van de rol geeft 404.
- **Stand in v1:** aan (`server.mjs:1554-1576`).
- **Wie:** de rollen partner, marketing, klant en kantoorscherm.
- **Schermen:** `/` geeft voor partner de schil van Werk, voor marketing die van Marketing, voor klant Mijn DZT en voor kantoorscherm het dashboard (`server.mjs:1555`, `server.mjs:1561`, `server.mjs:1567`, `server.mjs:1573`).
- **Routes, functie of taak:** geen route; `partnerMag` (`server.mjs:344`), `marketingMag` (`server.mjs:350`), `klantMag` (`server.mjs:358`), `kantoorschermMag` (`server.mjs:365`), toegepast in `server.mjs:1554-1576`.
- **Regels:** Per rol is er een lijst routes en een lijst statische bestanden: `PARTNER_ROUTES` en `PARTNER_STATISCH` (`server.mjs:341-345`), `MARKETING_ROUTES` en `MARKETING_STATISCH` (`server.mjs:348-351`), `KLANT_ROUTES` en `KLANT_STATISCH` (`server.mjs:357`, `server.mjs:361`), `KANTOORSCHERM_ROUTES` en `KANTOORSCHERM_STATISCH` (`server.mjs:364-366`). Een statisch bestand dat geen `.html` of `.js` is (iconen, lettertypen) mag altijd (`server.mjs:1556`, `server.mjs:1562`, `server.mjs:1568`, `server.mjs:1574`). Deze rollen hebben geen rijen in `rol_permissie` (IDT-15); de routes in de lijst kijken zelf naar de koppeling van het account (`server.mjs:339`, `server.mjs:353`). De rol klant is niet te kiezen bij een account in het scherm Accounts (de keuzelijsten in `app.js:2857` en `app.js:2932`) en de server weigert hem: `ROLLEN` heeft geen `klant` (`server.mjs:324`), getoetst bij `POST` en `PUT /api/gebruikers` (`server.mjs:754`, `server.mjs:762`); klantaccounts en hun login horen bij de module klantportaal. Wat er in elke lijst staat, hoort bij de module van dat onderdeel.
- **Gegevens:** geen.
- **Toets:** `werk/toets-partner.mjs`, `kantoorscherm/toets.mjs`, `klantportaal/toets.mjs` (niet regel voor regel gelezen).
- **Zekerheid:** `[gecontroleerd]` voor het slot.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De lijsten per rol | `server.mjs:341-366` |
| De toepassing per rol | `server.mjs:1554-1576` |
