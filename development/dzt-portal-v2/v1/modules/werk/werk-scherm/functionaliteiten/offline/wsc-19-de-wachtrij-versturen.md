# WSC-19 De wachtrij versturen

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wat wacht, gaat vanzelf weg zodra er verbinding is, op volgorde en alleen onder het account dat het schreef. Een item dat blijft hangen, houdt de rest niet op.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** het account dat het item schreef.
- **Schermen:** geen eigen scherm; de stand staat in de offlinebalk en op Wacht op verbinding (WSC-21), met de knop Nu versturen (`werk/scherm.js:181`).
- **Routes, functie of taak:** `OFFLINE.speel` (`werk/offline.js:364-379`), `ronde` (`werk/offline.js:117-133`), `geef` (`werk/offline.js:352-362`), `stuur` (`werk/offline.js:314-316`), `wieNu` met `GET /api/ik` (`werk/offline.js:342-350`).
- **Regels:**
  - Wanneer: bij de start, bij het `online`-event en elke 30000 ms zolang er iets wacht (`werk/offline.js:173`, `werk/offline.js:193-197`); met de knop Nu versturen; na Opnieuw of een keuze bij een botsing (`werk/offline.js:424`, `werk/offline.js:431`).
  - Eerst `GET /api/ik`: geen verbinding of een serverfout, dan niets; een ander account of een verlopen aanmelding, dan niets versturen en de balk zegt het (`werk/offline.js:370-373`).
  - Volgorde: alleen wachtende items van dit account, oudste eerst (`werk/offline.js:85`).
  - Elk verzoek draagt `idempotency-key`, `x-dzt-als` (het account) en `x-dzt-geschreven` (de tijd van schrijven) en wacht hooguit 120000 ms (`werk/offline.js:314-316`). De server weigert een ander account met 409 (`server.mjs:1142-1145`) en neemt de tijd van schrijven alleen tussen 14 dagen terug en nu (`server.mjs:1121-1123`).
  - Uitslag per antwoord (`uitslag`, `werk/offline.js:76-83`): JSON met 2xx is aangekomen en gaat weg; een omleiding, status 0, 401, 403 zonder JSON of 2xx zonder JSON stopt de ronde met "Log opnieuw in"; 5xx, 408 of 429 blijft wachten; 409 is een botsing (WSC-20); elke andere 4xx wordt mislukt, met de reden.
  - Blijft een item wachten, dan houdt het alleen de items erna op hetzelfde pad op (`werk/offline.js:118-125`). Na de tiende fout van de server wordt het mislukt; een time-out blijft het steeds opnieuw proberen (`werk/offline.js:126-129`).
  - Een netwerkfout midden in de ronde stopt de ronde (`werk/offline.js:122`).
  - Een uitkomst wordt in één transactie vastgelegd: wat intussen weggegooid is of in een ander tabblad veranderde, wordt niet teruggezet (`werk/offline.js:374-376`).
  - Er loopt nooit meer dan één ronde tegelijk in een tabblad (`bezig`, `werk/offline.js:365-366`).
- **Gegevens:** IndexedDB `uit`; op de server `command_receipt` voor de sleutel.
- **Toets:** `werk/toets-offline.mjs:68-85`, `werk/toets-offline.mjs:147-177`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `speel`, `ronde`, `geef`, `stuur`, `wieNu`, `uitslag`, `volgorde` | `werk/offline.js:364`, `werk/offline.js:117`, `werk/offline.js:352`, `werk/offline.js:314`, `werk/offline.js:342`, `werk/offline.js:76`, `werk/offline.js:85` |
| `x-dzt-als`, `geschrevenOp` | `server.mjs:1144`, `server.mjs:1123` |
