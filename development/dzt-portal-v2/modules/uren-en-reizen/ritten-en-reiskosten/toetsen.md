# Ritten en reiskosten: toetsen

**Module:** [Ritten en reiskosten](ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `reiskosten-toets.mjs` | ja (`package.json:18`); los met `npm run toets:reiskosten` (`package.json:21`) | De lezers van datum, bedrag, Booking en KLM (`reiskosten-toets.mjs:10-25`); de ronde in schaduw, privé, agenda onbekend, ingediende week, concepten, todo en werkblok, één keer per reis (`reiskosten-toets.mjs:47-97`); het vak per project en wie het ziet (`reiskosten-toets.mjs:99-133`); de tab: één rekening, reizen, concepten, gepland en prognose, instellingen (`reiskosten-toets.mjs:136-186`); een reis per plek (`reiskosten-toets.mjs:188-196`). Werkt met verzonnen gegevens in de vorm van echte mails (`reiskosten-toets.mjs:2`) |
| `toets.mjs` (deel) | ja (`package.json:18`) | Ritten nalopen (`toets.mjs:1006-1024`); vliegtuig zonder km (`toets.mjs:1387-1392`); vertrekadres en `ritafstand` met een nep-route (`toets.mjs:1955-1987`, nep-route `toets.mjs:202`); betaalwijzen per vervoer (`toets.mjs:1988-2001`); ritten: keuring, één per punt en dag, lezen, wijzigen, tarieven, ingediende week, overzicht, export, CSV, verwerkt, doorbelasten, Amex inlezen en koppelen (`toets.mjs:2052-2143`); bonnen in de export en handmatig koppelen (`toets.mjs:2144-2183`); de module per persoon uit (`toets.mjs:2185`); correctie (`toets.mjs:2200-2233`); het ritformulier: km-vergoeding, eigen auto, parkeerbon (`toets.mjs:2235-2289`) |
| `urenapp/toets.mjs` (deel) | ja (`package.json:18`) | `ritafstand` met `vanaf=kantoor` (`urenapp/toets.mjs:188`, `urenapp/toets.mjs:216-218`); de rest is module Uren |

Wat de toetsen niet dekken, voor zover te zien in de gelezen kopregels:

- De schermen zelf in een browser: `ritten/schermen.js`, het ritvenster en het blok Reizen in `app.js`, het vak en de tab in `werk/scherm.js`.
- De wachtrij van Command voor ritten.
- De echte routedienst (`echteRoute`): de toetsen gebruiken een nep-route.
- Het Amex-afschrift als PDF in deze route (de PDF-lezer hoort bij de module Bank en AMEX).
- De toetsbestanden zijn niet regel voor regel gelezen; wat een blok precies beweert is `[onbekend]`.

`adresteller.mjs` staat ook in de keten (`package.json:18`) maar hoort niet bij deze module (zie [open vragen](open-vragen.md)).
