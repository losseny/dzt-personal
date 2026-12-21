# RIT-11 Het eigen vertrekadres

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de medewerker legt het adres vast waar hij vanuit reist. Daarvandaan rekent het portaal de km naar een bestemming (RIT-12). Hij kan het adres lezen, zetten en leegmaken. Alleen hijzelf ziet het.
- **Stand in v1:** aan; geen flag (`vertrekadres.mjs:52-69`).
- **Wie:** iedere ingelogde gebruiker, alleen de eigen rij; er is geen route die het adres van een ander geeft (`vertrekadres.mjs:6`, `vertrekadres.mjs:49`, `vertrekadres.mjs:53`, `vertrekadres.mjs:59`). De schermen vragen het alleen met `rit.eigen` (`urenapp/urenapp.js:291`, `urenapp/urenapp.js:652`).
- **Schermen:** Command, de adresregel in het ritvenster met wijzig (`app.js:1789-1804`); Uren-app: het venster Mijn vertrekadres (`urenapp/urenapp.js:681-692`), de kaart in Instellingen (`urenapp/urenapp.js:652-662`; module Uren, URN-43) en een vraag bovenaan Mijn week zolang er geen adres is (`urenapp/urenapp.js:637-641`).
- **Routes, functie of taak:** `GET /api/mijnvertrekadres` (`vertrekadres.mjs:52`), `PUT /api/mijnvertrekadres` (`vertrekadres.mjs:57`).
- **Regels:**
  - Lezen geeft `adres` en `row_version`; zonder adres `null` en 0 (`vertrekadres.mjs:53-54`).
  - Een adres heeft 4 tot en met 200 tekens; `null` maakt leeg (`vertrekadres.mjs:19`, `vertrekadres.mjs:58`).
  - `row_version` moet gelijk zijn; 0 betekent dat er nog niets stond (`vertrekadres.mjs:56`, `vertrekadres.mjs:59-60`). Twee gelijktijdige eerste keren: de tweede krijgt 409 (`vertrekadres.mjs:62-65`).
  - Leegmaken wist de rij (`vertrekadres.mjs:61`).
  - Audit `vertrekadres.gewijzigd` of `vertrekadres.gewist` zonder het adres (`vertrekadres.mjs:7`, `vertrekadres.mjs:67`).
  - Het adres staat in een eigen tabel, zodat een vraag op `gebruiker` het nooit ziet (`migraties/024-vertrekadres.sql:3`).
  - In de Uren-app onthoudt Later op dit toestel dat de vraag weg mag (`urenapp/urenapp.js:638`, `urenapp/urenapp.js:641`).
- **Gegevens:** schrijft en leest `gebruiker_vertrekadres`.
- **Toets:** `toets.mjs:1955-1966` (leeg, 409 zonder adres, te kort, oude versie, een admin ziet alleen zijn eigen adres, audit zonder adres); `toets.mjs:1982-1983` (leegmaken).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakVertrekRoutes`, `eigen`, `adresGoed`, `'PUT /api/mijnvertrekadres'`, `vertrekVenster` | `vertrekadres.mjs:47`, `vertrekadres.mjs:49`, `vertrekadres.mjs:19`, `vertrekadres.mjs:57`, `urenapp/urenapp.js:682` |
