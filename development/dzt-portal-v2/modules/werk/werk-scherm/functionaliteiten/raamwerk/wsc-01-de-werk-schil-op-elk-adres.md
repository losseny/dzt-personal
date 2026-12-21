# WSC-01 De Werk-schil op elk adres

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één pagina voor Service en Projecten. Op `service.dztechnologies.dev` en `projecten.dztechnologies.dev` is `/` de Werk-schil; op elk ander adres (ook `app.` en het portaal) staat ze onder `/werk`. Op `service.` en `projecten.` bestaat verder niets dan de routes en bestanden van Werk.
- **Stand in v1:** aan; de schil zelf heeft geen flag (`server.mjs:1220-1223`, `server.mjs:1584`). De routes erachter staan achter de flag `werk` (zie de module Service, SVC-01). `[gecontroleerd]`.
- **Wie:** iedere ingelogde gebruiker krijgt de pagina; de rol partner krijgt op elk adres op `/` de Werk-schil (`server.mjs:1553-1555`).
- **Schermen:** `/werk` op elk adres; `/` op `service.` en `projecten.`; `/` voor een partner.
- **Routes, functie of taak:** statisch: `GET /werk` (`werk/werk.html`), `GET /werk.js` (`werk/scherm.js`), `GET /werk-offline.js` (`werk/offline.js`), `GET /werk-sw.js` (`werk/sw.js`), `GET /werk.webmanifest` (`server.mjs:1219-1223`); de voorpagina `schil('/werk')` (`server.mjs:1555`, `server.mjs:1584`).
- **Regels:**
  - `WERK_HOSTS` is `service.` plus `projecten.` (`server.mjs:247-249`). Daar geeft alles buiten `WERK_PAD`, `WERK_SCHIL` en `/` 404 `onbekend` (`server.mjs:1337-1339`). `WERK_SCHIL` laat naast de Werk-bestanden ook de schillen van oplevering, pakbon, inkooporder en onderweg door, plus `inbox.js` en drie iconen (`server.mjs:251`).
  - Wat iemand ziet, bepalen de rechten, niet het adres; alleen het startscherm verschilt per adres (commentaar `server.mjs:243-246`; `werk/scherm.js:273`).
  - Op het portaal horen `WERK_PAD` en `WERK_SCHIL` bij de paden die bestaan (`server.mjs:276-277`).
  - De partner krijgt alleen de statische bestanden in `PARTNER_STATISCH` (`/werk`, `/werk.js`, `/werk-offline.js`, `/werk-sw.js`, `/inbox.js`, `/dzt-app.css`, `/dzt-schil.js`, `/werk.webmanifest`) en bestanden die geen HTML of JS zijn (`server.mjs:345`, `server.mjs:1556`).
  - De pagina laadt `/dzt-schil.js` in de kop en daarna onderaan `/inbox.js`, `/werk-offline.js` en `/werk.js`, in die volgorde (`werk/werk.html:6`, `werk/werk.html:424`).
  - De CSS van de pagina staat in `werk/werk.html:8-411`, met regels voor de schermen van alle modules in de schil (bord, documentatie, chat, klantkaart, storingen, reiskosten). De rest komt uit `/dzt-app.css` (`werk/werk.html:7`, `werk/werk.html:9-11`).
- **Gegevens:** geen tabellen.
- **Toets:** `werk/toets.mjs:952-985` (de schil op `service.`, `projecten.` en `/werk`, de bestanden per adres, 404 voor wat niet van Werk is); `werk/toets-offline.mjs:194` (de volgorde van de scripts); `portaal/toets.mjs:4`.
- **Zekerheid:** `[gecontroleerd]`; de functie `schil` in `server.mjs` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `SUPPORT`, `PROJECTEN`, `WERK_HOSTS`, `WERK_PAD`, `WERK_SCHIL` | `server.mjs:247-251` |
| `PARTNER_STATISCH`, het partnerslot | `server.mjs:345`, `server.mjs:1554-1558` |
| `STATISCH` voor Werk | `server.mjs:1219-1223` |
| Het host-slot, de voorpagina | `server.mjs:1338-1339`, `server.mjs:1584` |
