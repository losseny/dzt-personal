# DEC-08 Een concept uit een reis bevestigen

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na een buitenlandreis zet de module Ritten en reiskosten concept-bonnen klaar (hotel, vlucht, dagvergoeding). De medewerker bevestigt zo'n concept door hem in het bonvenster op te slaan. Kiest hij een project, dan onthoudt het portaal dat project voor de plaatsen van die reis.
- **Stand in v1:** aan in deze module; concepten ontstaan alleen als het beleid `reiskosten.buitenland` op `aan` staat (module Ritten en reiskosten, RIT-27) `[gecontroleerd]` daar, niet hier.
- **Wie:** `decl.eigen`, de eigen bon in een open week (`declaraties.mjs:95`).
- **Schermen:** het label concept op de bon in Command (`app.js:1902`) en in de Uren-app (`urenapp/urenapp.js:276`); openen en Opslaan in het bonvenster.
- **Routes, functie of taak:** `PUT /api/declaraties/:id` (`declaraties.mjs:94`).
- **Regels:**
  - Elke opslag zet `concept = false` (`declaraties.mjs:101`).
  - Een concept mag een bedrag van 0 hebben (`migraties/1270-reiskosten-buitenland.sql:12`), maar `invoer` eist bij opslaan een bedrag groter dan 0 (`declaraties.mjs:22`).
  - Heeft de bon een `reis_id` en een project, dan komt per plaats van die reis (in kleine letters) het project in `reis_plek`; een bestaande rij wordt overschreven (`declaraties.mjs:106-107`).
  - Een concept telt niet mee in het akkoord (DEC-16, `declaraties/bundel.mjs:46`) en houdt de bundel tegen (DEC-21, `declaraties/bundel.mjs:81`).
  - Een bon met `bron` of `reis_id` is nooit vanzelf akkoord (`declaraties/bundel.mjs:60`).
- **Gegevens:** schrijft `declaratie.concept`, `reis_plek`; leest `reis`.
- **Toets:** geen toets gevonden in de bestanden van deze module; `reiskosten-toets.mjs` (module Ritten en reiskosten) niet nagelopen op dit punt `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `concept = false` | `declaraties.mjs:101` |
| `reis_plek` bijwerken | `declaraties.mjs:106-107` |
| Concepten maken (module Ritten en reiskosten) | `reiskosten.mjs:149` |
