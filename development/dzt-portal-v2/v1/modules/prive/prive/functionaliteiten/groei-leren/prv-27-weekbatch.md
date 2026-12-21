# PRV-27 Leren: de weekbatch maakt de stukken

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een achtergrondtaak laat een model vooraf de leerstukken voor de komende werkdagen schrijven, keurt elk stuk in code en
  bewaart alleen goedgekeurde stukken. Eerst de vaste leerroute van drie maanden, daarna de onderwerpen van de leerlijnen; een eigen boek
  levert per keer één hoofdstuk als brontekst.
- **Stand in v1:** achter de flags `cc.groei` en `groei.leren` (beide false); uit = de taak geeft `uit` (`groei/leren.mjs:467`). Gebruikt
  een model: `sonnet` via de CLI; de vorm `artikel` met alleen WebSearch (`groei/leren.mjs:233-240`).
- **Wie:** de taak, voor de eigenaar; ook met de hand: `npm run groei -- leren-batch` (`scripts/groei.mjs:5`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** achtergrondtaak `groei-leren`, elke `30 * 60e3` ms (`server.mjs:2242-2246`), soort `ai`
  (`achtergrond.mjs:39`); `lerenRonde` (`groei/leren.mjs:466-479`), `lerenBatch` (`groei/leren.mjs:401-463`), `maakStuk`
  (`groei/leren.mjs:248-282`), `keurStuk` (`groei/leren.mjs:71`), `keurLinks` (`groei/leren.mjs:108`), `lerenPrompt` (`groei/leren.mjs:130`).
- **Regels:**
  - Draait op zondag vanaf 19:00, of meteen als er vanaf vandaag niets klaarstaat; daarna hooguit eens per 20 uur, maar alleen na een
    gelukte batch (`groei/leren.mjs:469-476`). De tijd van de laatste batch staat in het geheugen van het proces (`groei/leren.mjs:465`).
  - Vult alleen werkdagen zonder stuk, tot zeven dagen vooruit, vanaf morgen als het al middag is (`groei/leren.mjs:401`,
    `groei/leren.mjs:406-409`).
  - Hooguit twee pogingen per stuk, de tweede met de reden; een artikel drie, de derde zonder internet (`groei/leren.mjs:258-259`).
  - Keuring in code vóór opslaan: canon, geen getal zonder bron, lengte (`MIN_WOORDEN`, `MAX_WOORDEN`), Nederlands, geen links, een
    werkende webbron buiten een blokkeerlijst (`groei/leren.mjs:11-13`, `groei/leren.mjs:31`, `groei/leren.mjs:50-53`, `groei/leren.mjs:265`).
  - Afgekeurd = overslaan met een code; bij een stopcode (bijvoorbeeld login of limiet) stopt de batch (`groei/leren.mjs:443`).
  - De prompt krijgt nooit iets uit `personal_groei` over de eigenaar: de batch leest alleen onderwerp, titel, vorm, oordeel en dag van de
    stukken en van de boeken titel, auteur, pijler en aantal hoofdstukken (`groei/leren.mjs:7-10`, `groei/leren.mjs:388-395`).
  - Bij het zoeken op internet zijn de klantnamen uit de tabel `klant` en enkele vaste woorden verboden (`groei/leren.mjs:404-405`, namen
    niet overgenomen).
  - Onder toets geeft het model de code `niet_onder_toets` (`groei/leren.mjs:234`).
  - In het log alleen tellingen en codes (`server.mjs:2241`, `server.mjs:2244`).
- **Gegevens:** leest `personal_groei.leer_stuk`, `leer_boek`, `klant`; schrijft `personal_groei.leer_stuk` en `leer_boek.volgende`.
- **Toets:** `groei/toets.mjs:45`, `groei/toets.mjs:110`, `groei/toets.mjs:352`, `groei/toets.mjs:424`, `groei/toets.mjs:442`.
- **Zekerheid:** `[gecontroleerd]` op de opzet; de keuring (`groei/leren.mjs:60-130`) en de prompt zijn niet regel voor regel nagelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `elke('groei-leren', ...)` | `server.mjs:2242` |
| `lerenRonde`, `lerenBatch`, `BATCH_SQL` | `groei/leren.mjs:466`, `401`, `392` |
| `maakStuk`, `keurStuk`, `keurLinks`, `lerenPrompt` | `groei/leren.mjs:248`, `71`, `108`, `130` |
| `LEERLIJNEN`, `ROUTE` | `groei/leerlijnen.mjs:16`, `groei/route.mjs:48` |
