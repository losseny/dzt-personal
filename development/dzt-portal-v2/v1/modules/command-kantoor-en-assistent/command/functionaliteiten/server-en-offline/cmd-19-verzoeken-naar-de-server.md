# CMD-19 Verzoeken naar de server

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk scherm van Command praat met de server via één functie `api()`. Die zet de sleutel tegen dubbel versturen, kent een
  time-out, herkent geen verbinding of een verlopen aanmelding en valt dan terug op de lokale kopie of de wachtrij.
- **Stand in v1:** aan.
- **Wie:** iedereen.
- **Schermen:** alle.
- **Routes, functie of taak:** `api` (`app.js:167-204`), `nieuweSleutel` (`app.js:205`).
- **Regels:**
  - Een pad met een negatief id (`/-12`) is iets dat nog in de wachtrij staat en gaat naar `wachtrijItem` (`app.js:168`).
  - Elke `POST` krijgt een `idempotency-key`, behalve `/api/fit` (`app.js:172-174`).
  - Time-out 10 s voor `GET`, 20 s voor de rest, tenzij het scherm iets anders vraagt (`app.js:179`).
  - Weet de browser dat er geen netwerk is, of faalt het verzoek, dan `zonderServer` met reden `offline` (`app.js:177`, `app.js:184`).
  - Een omleiding (Access) of 401 is reden `aanmelden` (`app.js:186`); `redirect: 'manual'` maakt dat onderscheid (`app.js:179`).
  - Een `GET` met 502, 503, 504 of 520 en hoger zonder JSON (een foutpagina van Cloudflare) telt als offline; een eigen JSON-fout van de
    server blijft een fout (`app.js:193-194`).
  - `/api/ik`: in een gedeelde browser (geen beginscherm-app) nooit uit de kopie bij een netwerkfout of 5xx; op het eigen toestel bij
    elke 5xx wel (`app.js:183`, `app.js:194`).
  - Een 403 op `/api/ik` met JSON wist de kopieën van de portaalschil (`window.dztOffline?.opSlot`, `app.js:197`).
  - Een fout geeft `status` en `code` mee, zodat een scherm op een foutcode van DZT Mail kan reageren (`app.js:198-199`).
  - Een geslaagde `GET` gaat naar de lokale kopie en krijgt de wachtrij erover (`app.js:200-203`).
- **Gegevens:** schrijft via `bewaarLokaal` ([CMD-21](cmd-21-lokale-kopie-per-gebruiker.md)).
- **Toets:** `toets.mjs:2618-2653` laadt `api` en `zonderServer` uit `app.js` in een nagebootste pagina en toetst de gevallen hierboven.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `api` | `app.js:167-204` |
| `zonderServer` | `app.js:5156-5172` |
