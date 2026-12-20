# UIT-35 De proefserver

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** `npm run proef` start het portaal lokaal op een wegwerpdatabase met verzonnen proefgegevens, om schermen door te lopen zonder productie te raken. Met omgevingsvariabelen komen er per module extra proefgegevens en nepkoppelingen bij.
- **Stand in v1:** aan.
- **Wie:** wie een terminal heeft in een werkmap; niet achter het slot op productie, want het script zet zelf `UREN_PG` (`scripts/proef.mjs:39-40`).
- **Schermen:** alle schermen van het portaal op `http://127.0.0.1:<poort>`; de poort is `PROEF_POORT` of 8197 (`scripts/proef.mjs:37`, `scripts/proef.mjs:357`).
- **Routes, functie of taak:** geen eigen route; het script roept `maakServer` aan met nepkoppelingen (`scripts/proef.mjs:340-351`).
- **Regels:**
  - De database is een eigen database in het toetscluster (`toetsDatabase`, module toetsen-en-poorten); de back-upmap wijst naar een tijdelijke map die bij het stoppen weggaat (`scripts/proef.mjs:30-41`).
  - Na de migraties komen de proefgegevens: gebruikers met rollen, klanten, projecten, taken, tarieven en uren (`scripts/proef.mjs:45-71`; de namen en adressen daarin zijn niet overgenomen).
  - Wie je bent kies je met het cookie `proef_als`; zonder cookie een vaste gebruiker uit de proefgegevens (`scripts/proef.mjs:3`, `scripts/proef.mjs:350-351`).
  - De identiteit telt als lokaal (`lokaal: true`), behalve met `PROEF_VERSTUUR=1`: dan doet het script alsof de gebruiker via Access binnenkomt (`scripts/proef.mjs:24-25`, `scripts/proef.mjs:351`).
  - Schakelaars per onderdeel, elk een omgevingsvariabele op `1`: `PROEF_MAIL`, `PROEF_MOMENT`, `PROEF_LINEAR`, `PROEF_POTLOOD`, `PROEF_VERSTUUR`, `PROEF_FACTUREN`, `PROEF_INKOOP`, `PROEF_CARE`, `PROEF_GROEI`, `PROEF_REIS`, `PROEF_OFFLINE`, `PROEF_HOME`, `PROEF_VERLOF`, `PROEF_TEAMBORD`, `PROEF_MARKETING`, `PROEF_SALES`, `PROEF_WERK`, `PROEF_DOCPUNT`, `PROEF_SERVICE`, `PROEF_LEARNING`, `PROEF_BIJLAGEN`, `PROEF_TIPS`, `PROEF_FINANCIEN`, `PROEF_OFFBOARDING`, `PROEF_STEM` (`scripts/proef.mjs:72-288`, `scripts/proef.mjs:345`, `scripts/proef.mjs:490`). Wat elk onderdeel klaarzet hoort bij de module van dat onderdeel.
  - Verschillende schakelaars zetten een vlag in `feature_flag` aan in de wegwerpdatabase (onder meer `scripts/proef.mjs:131`, `scripts/proef.mjs:133`, `scripts/proef.mjs:138`, `scripts/proef.mjs:141`).
  - Met `PROEF_MOMENT` of `PROEF_LINEAR` wordt `globalThis.fetch` vervangen: verkeer naar `127.0.0.1` gaat door, de rest komt van een nepantwoord of faalt (`scripts/proef.mjs:297`, `scripts/proef.mjs:438-450`, `scripts/proef.mjs:466-467`).
  - Met `PROEF_MOMENT` kiest het cookie `proef_klok` de tijd; het commentaar zegt dat de server zelf geen klok-override kent (`scripts/proef.mjs:22-23`, `scripts/proef.mjs:289-293`).
  - `PROEF_PORTAAL=<adres>` laat dat adres tellen als de host van het portaal (`scripts/proef.mjs:354-356`).
  - De server luistert alleen op `127.0.0.1` (`scripts/proef.mjs:357`).
- **Gegevens:** schrijft in de wegwerpdatabase in veel tabellen van andere modules; raakt de productiedatabase niet.
- **Toets:** geen toets gevonden voor het script zelf.
- **Zekerheid:** `[gecontroleerd]` voor de opzet (regels 1-175 en 288-357 gelezen); de functies per onderdeel vanaf regel 387 zijn alleen op hun kop bekeken.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Database en omgeving | `scripts/proef.mjs:30-46` |
| De basisgegevens | `scripts/proef.mjs:47-71` |
| `maakServer` met nepkoppelingen, `wie` | `scripts/proef.mjs:340-351` |
| `mailProef`, `momentProef`, `werkProef`, `learningProef`, `financienProef` | `scripts/proef.mjs:610`, `scripts/proef.mjs:570`, `scripts/proef.mjs:914`, `scripts/proef.mjs:484`, `scripts/proef.mjs:864` |
| `nepLinear`, `nepBuiten`, `nepInkoop`, `nepOffboarding` | `scripts/proef.mjs:439`, `scripts/proef.mjs:467`, `scripts/proef.mjs:421`, `scripts/proef.mjs:397` |
