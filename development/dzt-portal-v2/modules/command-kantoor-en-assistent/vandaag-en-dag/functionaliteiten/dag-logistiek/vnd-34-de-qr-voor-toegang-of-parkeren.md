# VND-34 De QR voor toegang of parkeren

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de echte QR-code uit de mail voor toegang of parkeren, groot op een wit vlak. Bij parkeren zonder plaatje de PDF van het ticket.
- **Stand in v1:** aan (`dag/routes.mjs:792-815`). Het scherm `#qr` heeft geen plek op het portaal en blijft in Command (`app.js:117`).
- **Wie:** alleen de eigenaar.
- **Schermen:** `#qr?soort=&id=&dag=` (`app.js:3855`); de knop Toon QR in de vertrekmelding (`meldingen/bundel.mjs:163`).
- **Routes, functie of taak:** `GET /api/qr?soort=toegang|parkeren|lijst&id=&dag=` (`dag/routes.mjs:792`); `qrStuk`, `besteQr`, `QR_SQL` (`dag/voorbereiding.mjs:294`, `dag/voorbereiding.mjs:322`, `dag/voorbereiding.mjs:334`).
- **Regels:**
  - Alleen een mail die de check ook leest (inkomend, eigen mailbox, zakelijk, niet in spam of prullenbak) (`dag/routes.mjs:786-790`, `dag/routes.mjs:797-798`).
  - Vers uit Gmail op de tik, nooit bewaard (`dag/routes.mjs:799-806`).
  - Het deel kiest de server: de `.eml` van die dag en het vierkante plaatje van minstens 100 px (`dag/routes.mjs:789-790`, `dag/routes.mjs:803-805`).
  - Alleen een plaatje of PDF, op de eerste bytes (`dag/routes.mjs:166-173`, `dag/routes.mjs:812-813`).
  - Het scherm houdt het beeld aan met Wake Lock waar de browser dat kan; niets in de kopie op het toestel (`app.js:3504-3509`).
- **Gegevens:** leest `mail_messages`, `mailboxes`, `mailbox_grants`, `app_users`, `mail_weging` (via `QR_SQL`).
- **Toets:** `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `GET /api/qr`, `bestandSoort` | `dag/routes.mjs:792`, `dag/routes.mjs:166` |
| `toonQr` | `app.js:3855` |
