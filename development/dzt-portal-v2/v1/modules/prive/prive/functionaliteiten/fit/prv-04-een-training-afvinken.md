# PRV-04 Fit: een training afvinken

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een training kiest de eigenaar Gedaan (met datum), Overgeslagen, de PT-plek overdragen aan de vervanger of de
  afvinkactie herstellen.
- **Stand in v1:** achter de flag `cc.fit` (false, `migraties/502-fit.sql:159`).
- **Wie:** de eigenaar.
- **Schermen:** Command `#fit`, de knoppen per training (`app.js:9873-9877`); Gedaan vraagt de datum (`app.js:9829`); overdragen
  vraagt eerst bevestiging (`app.js:9833`); na Gedaan een compliment (`app.js:9838`, `app.js:9257`).
- **Routes, functie of taak:** `POST /api/fit` met `{ afvinken }` (`fit/routes.mjs:40-48`); `complete` (`fit/opslag.mjs:79-100`),
  `validateCommand` (`fit/kern.mjs:66-79`), `nextCompletion` (`fit/kern.mjs:80-89`).
- **Regels:**
  - Precies de sleutels `afvinken` of `checkin` (`fit/routes.mjs:43`); de sessiesleutel is 1 tot 180 tekens uit een vaste set (`fit/routes.mjs:46`).
  - Acties `done`, `skip`, `replacement`, `reset` (`fit/kern.mjs:68`); `replacement` alleen bij het sjabloon PT (`fit/kern.mjs:71`).
  - `done`: datum binnen het programma en niet na vandaag, minuten 1 tot 240 (`fit/kern.mjs:75-77`); andere acties mogen die velden
    niet hebben (`fit/kern.mjs:72`).
  - `command_id` is een UUID (`fit/kern.mjs:70`). Hetzelfde id met dezelfde inhoud geeft het eerste antwoord terug; met andere inhoud
    409 `COMMAND_ID_REUSED` (`fit/opslag.mjs:86-91`).
  - `expected_version` moet gelijk zijn aan de versie, anders 409 `VERSION_CONFLICT` (`fit/opslag.mjs:92`).
  - Een overgedragen PT-plek telt nooit als training van de eigenaar; de database dwingt dat af (`migraties/502-fit.sql:48-50`).
  - De app stuurt voor `/api/fit` geen Idempotency-Key (`app.js:172`); de route staat in `ZONDER_BON` (`server.mjs:1116`).
- **Gegevens:** schrijft `personal_fit.sessions`, `personal_fit.commands`; leest `personal_fit.programs`.
- **Toets:** `fit/toets.mjs:67`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/fit'` | `fit/routes.mjs:40` |
| `validateCommand`, `nextCompletion` | `fit/kern.mjs:66`, `fit/kern.mjs:80` |
| `complete` | `fit/opslag.mjs:79` |
| knoppen in `toonFit` | `app.js:9824-9839` |
