# IDT-29 De ontgrendelpagina

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een pagina waarop de eigenaar ontgrendelt, zich de eerste keer inschrijft en met het slot open zijn passkeys en herstelcodes beheert.
- **Stand in v1:** aan: de pagina bestaat in elke stand (`server.mjs:1516-1519`). Een knop Vergrendel en de stand in het menu van het portaal bestaan niet in de gelezen code; `docs/overdracht/2026-12-18-eigenaarslot.md:12` noemt ze als niet gebouwd.
- **Wie:** alleen het account van de eigenaar via Access of de Google-login; lokaal, het agent-account, elk ander account en het adres `mijn.` krijgen 404 (`server.mjs:1517`).
- **Schermen:** `/slot` (`eigenaarslot/slot.html`) met het script `/eigenaarslot.js` (`eigenaarslot/slot.js`).
- **Routes, functie of taak:** `GET /slot` (`server.mjs:1518`), `GET /eigenaarslot.js` (`server.mjs:1519`); dezelfde pagina als antwoord 401 op een navigatie die dicht is (`server.mjs:1536`).
- **Regels:** De paden staan in `SLOT_PAD` (`server.mjs:318`) en komen op `sales.` en `portal.` voorbij het slot per adres (`server.mjs:1342`, `server.mjs:1404`). De pagina heeft vijf delen waarvan er steeds een zichtbaar is: ontgrendelen, inschrijven, code-app bevestigen, herstelcodes en open (`eigenaarslot/slot.js:18`, `eigenaarslot/slot.html:44-87`). Welk deel zichtbaar is, volgt uit `GET /api/eigenaarslot/status`: open bij `open`, inschrijven bij `mag_inschrijven`, anders ontgrendelen (`eigenaarslot/slot.js:22-41`). De knop voor de passkey is verborgen als er geen passkey is of de browser geen `PublicKeyCredential` kent (`eigenaarslot/slot.js:39`). Na ontgrendelen herlaadt de pagina, zodat de pagina waar de gebruiker heen wilde opent (`eigenaarslot/slot.js:56`, `eigenaarslot/slot.js:70`). Het script neemt geen beslissingen; alle keuringen doet de server (`eigenaarslot/slot.js:2`). De pagina heeft `referrer` op `no-referrer` (`eigenaarslot/slot.html:7`).
- **Gegevens:** geen eigen; zie de routes van IDT-30 tot en met IDT-39.
- **Toets:** geen toets van de pagina in een browser gevonden; `eigenaarslot/toets.mjs` toetst de routes.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `laad`, `toon` | `eigenaarslot/slot.js:22`, `eigenaarslot/slot.js:18` |
| De delen van de pagina | `eigenaarslot/slot.html:44-87` |
| De doorgang in de server | `server.mjs:1516-1519` |
