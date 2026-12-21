# RIT-19 Een export voor de salarisadministratie maken

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie exporteert, ziet per medewerker wat klaarstaat (goedgekeurde ritten met iets te vergoeden tot en met een datum) en maakt er een batch van. Per rit worden het km-tarief en de vergoeding vastgelegd; een rit komt nooit in een tweede batch. Privé betaalde bonnen van voor 17 november 2026 gaan mee.
- **Stand in v1:** aan; geen flag (`ritten.mjs:313-342`).
- **Wie:** `rit.export` (`ritten.mjs:314`, `ritten.mjs:328`), in de migratie gegeven aan admin en finance (`migraties/017-ritten-export-factuur-amex.sql:63`).
- **Schermen:** Ritten en bonnen, het blok Export voor de salarisadministratie (`ritten/schermen.js:206-228`).
- **Routes, functie of taak:** `GET /api/ritexport?tot=` (`ritten.mjs:313`), `POST /api/ritexport` (`ritten.mjs:327`); de selectie `exporteerbaar` (`ritten.mjs:147-165`).
- **Regels:**
  - `tot` is standaard vandaag in Nederlandse tijd (`ritten.mjs:315`).
  - Een rit doet mee als hij nog niet geëxporteerd is, op of voor `tot` valt en de week goedgekeurd is (`ritten.mjs:148-150`).
  - Vergoeding per rit = km-vergoeding (km maal tarief van die dag, als er km en een tarief zijn) plus het bedrag bij betaald `prive`; alleen een vergoeding boven 0 telt (`ritten.mjs:155-156`).
  - Een rit met eigen auto en km zonder tarief telt als "zonder tarief"; dan weigert de export met 409 (`ritten.mjs:154`, `ritten.mjs:332`). Het scherm zet de knop dan uit (`ritten/schermen.js:212-214`).
  - Bonnen: niet geëxporteerd, `prive`, geen concept, datum voor 17 november 2026, week goedgekeurd (`ritten.mjs:158-163`). Vanaf die datum gaan bonnen via de declaratiebundel (`ritten.mjs:160`; module Declaraties).
  - Niets te exporteren: 409 (`ritten.mjs:333`).
  - De tabel `rit_export` wordt vergrendeld zodat twee exports nooit dezelfde rit pakken; de rijen worden vergrendeld met `FOR UPDATE` (`ritten.mjs:150`, `ritten.mjs:163`, `ritten.mjs:330`).
  - Per rit worden `export_id`, `km_tarief_cent` en `vergoeding_cent` gezet; per bon `export_id` en `vergoeding_cent` (`ritten.mjs:336-339`).
  - Het overzicht toont de laatste 24 batches (`ritten.mjs:323-324`).
  - Audit `rit.export` met tot, aantal en totaal (`ritten.mjs:340`).
- **Gegevens:** schrijft `rit_export`, `rit`, `declaratie`; leest `uur_week`, `rit_tarief`, `gebruiker`.
- **Toets:** `toets.mjs:2100-2108` (alleen goedgekeurd, een keer, 403 voor een medewerker); `toets.mjs:2168-2170` (bon in de export).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `exporteerbaar`, `'POST /api/ritexport'`, `exportKaart` | `ritten.mjs:147`, `ritten.mjs:327`, `ritten/schermen.js:206` |
