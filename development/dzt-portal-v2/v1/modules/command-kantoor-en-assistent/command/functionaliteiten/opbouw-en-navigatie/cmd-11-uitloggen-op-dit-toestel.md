# CMD-11 Uitloggen op dit toestel

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie met een eigen Google-sessie is ingelogd, kan uitloggen; de lokale kopie van die gebruiker gaat mee van het toestel.
- **Stand in v1:** aan, alleen met een eigen sessie (`st.ik.sessie`). Via Cloudflare Access is er geen knop: daar logt Access uit
  (`app.js:303`, `app.js:321`).
- **Wie:** wie met Google is ingelogd.
- **Schermen:** de knop Uitloggen in `#wie` en `#wie2` (`app.js:320-323`).
- **Routes, functie of taak:** `uitloggen` in `menu()` (`app.js:306-318`); `POST /auth/uit` (`server.mjs:1408-1411`).
- **Regels:**
  - Wachten er nog wijzigingen of staan er onverwerkte, dan vraagt de app eerst of ze weg mogen (`app.js:307-309`).
  - Weg gaan: de IndexedDB van de gebruiker, `dzt-laatste-ik`, `dzt-klaargezet-<id>`, de herstelkopieën van mail en notities en
    `dzt-home-*` (`app.js:310-315`).
  - Daarna naar `/` (`app.js:317`).
- **Gegevens:** IndexedDB `dzt-uren-<id>` en `localStorage` (zie [gegevens](../../gegevens.md)).
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `uitloggen` | `app.js:306-318` |
| `lokaal.wis` | `app.js:5121-5126` |
