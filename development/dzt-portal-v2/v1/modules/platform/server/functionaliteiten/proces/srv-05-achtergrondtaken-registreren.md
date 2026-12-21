# SRV-05 Achtergrondtaken registreren

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het opstartblok meldt bijna alle achtergrondtaken van het portaal aan bij het register van `achtergrond.mjs`, elk met een naam, een interval en een ronde. De rondes zelf komen uit de modules.
- **Stand in v1:** aan. Een deel staat binnen `if (!process.env.UREN_PG)` en start dus niet tegen een proefcluster (`server.mjs:2261-2262`).
- **Wie:** het proces zelf.
- **Schermen:** geen scherm hier; de stand is te zien via `GET /api/achtergrond` (SRV-28).
- **Routes, functie of taak:** `maakAchtergrond` en `elke(naam, ms, ronde)` (`server.mjs:1742-1743`); 85 aanroepen van `elke(` in `server.mjs` (telling met zoeken op `elke('`). De volledige lijst staat in [achtergrondtaken](../../achtergrondtaken.md).
- **Regels:**
  - `maakAchtergrond` krijgt `aiUit`: met de AI-route op `uit` draaien periodetaken niet (`server.mjs:1742`).
  - `privacyfilter` en `ai-route` draaien ook één keer direct bij de start, voor de eerste aanroep van een model (`server.mjs:1746-1750`).
  - Enkele rondes krijgen daarnaast een eenmalige start met `setTimeout`: de opener van het Kantoor na 5000 ms (`server.mjs:1829`), `handtekening` na 20.000 ms (`server.mjs:2270`), `regels` na 45.000 ms (`server.mjs:2289`).
  - De taak `harvest-facturen` wordt alleen aangemeld als er een Harvest-sleutel is (`server.mjs:1986`).
  - `startKantoor` krijgt `elke` mee en meldt zijn eigen taak aan (`server.mjs:1816`).
  - Bij de start gaan projectnotities met status `bezig` terug naar `wacht` (`server.mjs:2297`).
  - Twee taken horen bij Uren en begrenzen zichzelf op het uur in Nederlandse tijd: voor 06:00 geven ze `buiten` (`server.mjs:1817`, `server.mjs:2386-2398`).
- **Gegevens:** `projectnotitie` (één UPDATE bij de start); de rest via de rondes van andere modules.
- **Toets:** `achtergrond.mjs --toets` (module achtergrond-en-ai) toetst het register; geen toets gevonden die de aanmeldingen in `server.mjs` naloopt.
- **Zekerheid:** `[gecontroleerd]` voor namen, intervallen en regels; wat elke ronde doet is niet gelezen en hoort bij de module van die ronde.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakAchtergrond`, `elke` | `server.mjs:1742-1743`, `achtergrond.mjs:191` |
| Eerste aanmelding | `server.mjs:1746` |
| Blok dat alleen zonder `UREN_PG` loopt | `server.mjs:2262-2410` |
| `SOORT` | `achtergrond.mjs:38` |
