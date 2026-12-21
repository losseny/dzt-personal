# ASS-09 Een bouwblok op het scherm zetten

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het gesprek (via de koppeling) kiest een vast bouwblok met eventueel een id en vaste parameters; de server keurt dat en stuurt het naar alle open stromen van de eigenaar. Het antwoord zegt of de app openstond.
- **Stand in v1:** aan; geen flag. `[gecontroleerd]`.
- **Wie:** alleen de eigenaar, ook via het agent-account dat namens hem praat (`scherm/routes.mjs:30`, `scherm/routes.mjs:73`, `server.mjs:380`). Het agent-account mag de blokken `groei`, `leren` en `financien` niet sturen (`scherm/routes.mjs:76`).
- **Schermen:** geen eigen scherm; de app toont het blok (ASS-10 en ASS-11).
- **Routes, functie of taak:** `POST /api/scherm` (`scherm/routes.mjs:72-83`); de keuring `keurOpdracht` met de vaste lijst `BLOKKEN` (`scherm/kern.mjs:18-53`).
- **Regels:**
  - Blokken: `concept`, `concepten`, `dag`, `nu`, `qr`, `project`, `todos`, `herinneringen`, `gesprek`, `tips`, `groei`, `leren`, `learning`, `financien` (`scherm/kern.mjs:18-37`).
  - Per blok of een id moet, mag of niet bestaat; een id is 1 tot 200 tekens uit letters, cijfers, `_` en `-` (`scherm/kern.mjs:10`, `scherm/kern.mjs:43-46`).
  - Per blok de toegestane params met hun keuring: `qr` vraagt `soort` (toegang, parkeren, lijst) en `dag`; `project` vraagt een van `klant`, `thread`, `offerte`; `todos` kent `filter` en `klant` (`scherm/kern.mjs:23-25`, `scherm/kern.mjs:47-51`).
  - Een onbekend blok of param is 400 met een vaste tekst, nooit de invoer zelf (`scherm/kern.mjs:39-42`, `scherm/routes.mjs:75`).
  - Elke opdracht krijgt een uniek nummer `n` en een tijd `op` en wordt de laatste opdracht (`scherm/routes.mjs:77-78`).
  - In het log alleen blok, id en het aantal bezorgingen (`scherm/routes.mjs:81`).
- **Gegevens:** geen tabel.
- **Toets:** `scherm/toets.mjs:27` (de vaste lijst), `scherm/toets.mjs:40` (POST en stroom).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/scherm'` | `scherm/routes.mjs:72` |
| `BLOKKEN`, `keurOpdracht` | `scherm/kern.mjs:18`, `scherm/kern.mjs:40` |
