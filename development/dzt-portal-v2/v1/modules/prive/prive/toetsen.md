# Privé: toetsen

**Module:** [Privé](prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Alle zes staan in de keten `toets:keten` (`package.json:18`). Gelezen: de koppen van de blokken, niet elke bewering.

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `fit/toets.mjs` | ja | Toegang (uit = bestaat niet, aan = alleen de eigenaar), plan inlezen met het proefplan, afvinken met `command_id` en versie, check-in, RLS, export, back-up buiten de bedrijfsdump met een eigen dump en herstel, de coach (`fit/toets.mjs:41`, `55`, `67`, `81`, `92`, `103`, `108`, `125`) |
| `verbouwing/toets.mjs` | ja | Toegang, woning en beginstappen, kaarten (dubbel = één), versies, stappen verschuiven en weghalen, RLS, geen bon of audit, back-up (`verbouwing/toets.mjs:38`, `49`, `59`, `76`, `89`, `100`, `104`) |
| `groei/toets.mjs` | ja | De beginroute en coach (puur); leren: keuring, herhaalschema, vormmix, volgorde, de leerroute; toegang; start; kompas; stappen en leesstand; de groei-tools alleen lokaal; tracker; fasen; RLS; geen bon of audit; leren met een nepmodel: batch, boeken, achtergrondtaak, RLS; vraag over een stuk (`groei/toets.mjs:32`, `45`, `114`, `156`, `169`, `181`, `187`, `206`, `240`, `304`, `317`, `335`, `346`, `352`, `399`, `442`, `454`) |
| `groei/rapport-toets.mjs` | ja | De pure delen van het rapport: periodes, eigen woorden zonder klantnaam, keuring (`groei/rapport-toets.mjs:5-21`) |
| `financien/toets.mjs` | ja | Rekenregels (kwartaal, gat naar het doel, terugkerend, prognose, begroting, meldingen, pipeline), ABN-tekstbestand, Harvest naar centen, geen getal zonder bron, geld vooruit, de board, scherm-blok en MCP alleen lokaal; tegen het cluster: toegang, handelingen, audit zonder bedrag, bank, historie, board (`financien/toets.mjs:14`, `25`, `34`, `50`, `69`, `75`, `146`, `177`, `180`, `190`, `245`, `261`, `287`, `291`, `305`, `317`) |
| `strategie/toets.mjs` | ja | Kern (keuren, Notion-tekst), MCP-tools met een nep-API, import uit het archief (droogloop, herhaalbaar), routes (alleen de eigenaar, idempotent, `row_version`, besluit bij besloten) (`strategie/toets.mjs:8`, `29`, `44`, `63`, `81`, `116`) |

Daarnaast: `achtergrond.mjs:408-415` toetst hoe de taak `groei-rapport` in Achtergrond verschijnt.

Wat de toetsen niet dekken, voor zover te zien in de koppen:

- `GET /api/groeirapport` en het maken van een rapport met een model (`groei/rapport.mjs:199-247`); alleen de pure delen.
- Het denkblok (`GET` en `POST /api/leren/:id/werkblok`): geen treffer op `werkblok` in `groei/toets.mjs`.
- De agenda-waarneming van Fit als aparte taak: niet als blok te zien `[onbekend]`.
- De schermen in `app.js`, `financien/scherm.js` en `portaal/portaal.js:2483-2522`.
- `GET /api/financienkort` als route: de rekensom `geldVooruit` wordt puur getoetst (`financien/toets.mjs:146`).
