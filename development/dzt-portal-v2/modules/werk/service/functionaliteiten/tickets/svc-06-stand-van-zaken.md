# SVC-06 Stand van zaken

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een kaart bovenaan het ticket: volgende stap, opvolgdatum of wie het sloot, wacht sinds, laatste klantcontact, laatste activiteit met dagen stil, aangemaakt en deadline. Een regel, geen AI.
- **Stand in v1:** achter `werk`. `[gecontroleerd]`.
- **Wie:** wie het ticket ziet. Het laatste mailbericht alleen voor wie mail gebruikt en de mailbox mag zien (SVC-05).
- **Schermen:** het ticketdetail (`werk/scherm.js:1095-1125`).
- **Routes, functie of taak:** deel `stand` van `GET /api/werk/:id` (`werk/routes.mjs:348-364`); `standVan` (`werk/kern.mjs:362-382`); `mailVan` (`werk/routes.mjs:51-64`).
- **Regels:** dagen stil = kalenderdagen in Nederland sinds de laatste beweging: aangemaakt, de Linear-tijd, opmerking, gebeurtenis, mail of klantcontact (`werk/kern.mjs:366-372`). Amber vanaf 7, rood vanaf 14 dagen (`werk/kern.mjs:362`, `werk/kern.mjs:373`). De afgeleide volgende stap: dicht, wacht, beantwoorden (laatste mail kwam binnen), wacht op klant (laatste mail van DZT), lang stil of onbekend (`werk/kern.mjs:374-380`). Laatste klantcontact komt alleen uit mail of een vastgelegd contact (SVC-17), niet uit een opmerking (`werk/kern.mjs:365-368`). Het mailgesprek wordt gezocht via `mail_thread_linear`, een Gmail-link of een doorzet-markering in de omschrijving (`werk/routes.mjs:52-53`, `werk/kern.mjs:425-429`); nooit spam, prullenbak of gewist; een privégesprek alleen voor de eigenaar (`werk/routes.mjs:55-61`). Wie het niet mag zien, krijgt alleen "verborgen" (`werk/routes.mjs:62`). Wie sloot en wanneer: de laatste gebeurtenis naar een dichte status, anders `klaar_op` (`werk/routes.mjs:355`, `werk/routes.mjs:364`). Wat niet vastligt is null; het scherm zegt dan "onbekend" of "niet vastgelegd" (`werk/routes.mjs:361`, `werk/scherm.js:1106`).
- **Gegevens:** leest `werkbericht`, `werkitem`, `mail_threads`, `mail_messages`, `mail_thread_linear`, `mailbox_grants`, `app_users`, `mail_weging`.
- **Toets:** `werk/toets-service.mjs` (kop: wacht, opmerking, klantcontact); `werk/toets.mjs`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `standVan`, `STIL_AMBER`, `STIL_ROOD` | `werk/kern.mjs:363`, `werk/kern.mjs:362` |
| `gmailThreadsIn` | `werk/kern.mjs:425` |
| `standKaart`, `VOLGENDE` | `werk/scherm.js:1095`, `werk/scherm.js:1085` |
