# KNS-10 Vandaag in Sales

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de salestaken van vandaag in een vaste volgorde: aanvragen van de website, zaken met geld en offertedossiers uit Open, stille kansen uit Opvolgen, leads zonder besluit; per regel een voorgestelde volgende stap. Bovenaan "Eerst dit" (de eerste drie). Daaronder Hapert (signalen uit Orders), todo's op High en verstuurde offertes zonder besluit.
- **Stand in v1:** aan (achter `salesapp`). Sinds 19 november 2026 de enige Sales Vandaag; `/sales#vandaag` en Command `#opvolgen` op het portaal wijzen hierheen (`salesapp/salesapp.js:337-340`, `sales/sales.js:150-153`, `app.js:121`). `[gecontroleerd]`.
- **Wie:** zie KNS-01; aanvragen van de website en Open alleen voor de eigenaar (`salesapp/routes.mjs:57`, `salesapp/routes.mjs:64`; `salesapp/kern.mjs:128`).
- **Schermen:** DZT Sales › Vandaag, adres `/salesapp#vandaag` (`salesapp/salesapp.js:369-382`, `salesapp/salesapp.js:730-732`).
- **Routes, functie of taak:** `vandaag` en `volgendeStap` (`salesapp/kern.mjs:106-140`) binnen `GET /api/salesapp` (`salesapp/routes.mjs:75`). De onderste groepen leest de schil zelf: `GET /api/orders`, `GET /api/todo`, `GET /api/offertes` (`salesapp/salesapp.js:343-348`). De knoppen staan in KNS-11, KNS-29 en KNS-37.
- **Regels:** rang 0 voor aanvragen, geld en dossiers, rang 1 voor stille kansen, rang 2 voor leads; binnen een rang langst stil eerst (`salesapp/kern.mjs:128-139`). Geld is het vaste veld `geld` van een zaak uit Open, nooit een woord in de tekst (`salesapp/kern.mjs:124-125`). De volgende stap is een regel: bij 45 of meer dagen stil met een e-mailadres de knoppen Vaste opvolgmail en AI-voorstel, zonder adres de raad om te bellen (`salesapp/kern.mjs:101`, `salesapp/kern.mjs:106-120`). Hapert toont alleen de signaalcodes uit `SV_HAPERT`, in die volgorde (`salesapp/salesapp.js:341`, `salesapp/salesapp.js:353-354`); todo's op High zonder domein Finance, Sales eerst (`salesapp/salesapp.js:355-356`); verstuurde offertes hoogste bedrag eerst (`salesapp/salesapp.js:357`). Een groep die niet gelezen is, toont een zin in plaats van een lege lijst (`salesapp/salesapp.js:351-352`).
- **Gegevens:** via andere lezers: Open, `deal`, `kantoor_lead`, `web_aanvraag`, orders, todo's, `offerte`.
- **Toets:** `salesapp/toets.mjs:69`, `salesapp/toets.mjs:80`; `webaanvraag/toets.mjs:67` (aanvragen bovenaan).
- **Zekerheid:** `[gecontroleerd]`. Op `sales.dztechnologies.dev` staan `/api/orders`, `/api/todo` en `/api/offertes` niet in `SALES_PAD` (`server.mjs:256`); daar zijn die groepen dus "niet gelezen". Wat `GET /api/orders` en `GET /api/todo` precies teruggeven is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `vandaag`, `volgendeStap`, `OPVOLG_DAGEN`, `PAKKET_NL` | `salesapp/kern.mjs:122`, `salesapp/kern.mjs:106`, `salesapp/kern.mjs:101`, `salesapp/kern.mjs:12` |
| `vandaagBlok`, `svBlokken`, `laadSv`, `lijstRij` | `salesapp/salesapp.js:369`, `salesapp/salesapp.js:349`, `salesapp/salesapp.js:343`, `salesapp/salesapp.js:294` |
