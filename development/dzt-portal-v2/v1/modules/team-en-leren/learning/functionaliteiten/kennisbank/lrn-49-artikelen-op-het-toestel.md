# LRN-49 Artikelen offline op het toestel

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op een artikel kiest de collega Offline beschikbaar; het artikel staat dan met zijn plaatjes op het toestel en is zonder verbinding te lezen en te doorzoeken. Van dit toestel halen haalt het eraf. Bewerken of Aanpassen werkt de kopie meteen bij.
- **Stand in v1:** alleen met de offline-stand van het portaal (`dztOffline.kennisMag()`, `learning.js:1033`) `[gecontroleerd]`; de voorwaarden van die stand staan in `dzt-schil.js` (niet gelezen).
- **Wie:** de gebruiker zelf; niet tijdens meekijken (`learning.js:1033`).
- **Schermen:** onder een artikel (`learning.js:1032-1049`, `learning.js:1172`); het blok "Op dit toestel" in `#kennis` (`learning.js:1158-1159`).
- **Routes, functie of taak:** geen eigen route; `dztOffline.kennisZet`, `kennisIds`, `groteKopie`, `kennisBeeld` uit `dzt-schil.js` (module Schil); `kennisLaad`, `kennisOffline` (`learning.js:1025-1049`).
- **Regels:**
  - Met artikelen op het toestel wacht de eerste lijstvraag hooguit 8 seconden; Opnieuw proberen geeft de volle tijd (`learning.js:1023-1031`).
  - Een lijst die van het toestel kwam, is alleen lezen en zoeken: geen Nieuw artikel, Bewerken, Aanpassen of Vraag de kennisbank (`learning.js:1017-1018`, `learning.js:1134`, `learning.js:1155`, `learning.js:1182-1184`).
  - Na Bewerken of Aanpassen wordt de kopie bijgewerkt (`learning.js:1258`, `learning.js:1301`).
- **Gegevens:** Cache-opslag van de browser (beheerd door `dzt-schil.js`).
- **Toets:** geen toets in `learning/` gevonden.
- **Zekerheid:** `[gecontroleerd]` voor `learning.js`; de opslag zelf `[onbekend]` (niet gelezen).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kennisLaad`, `kennisOffline`, `kennisOpnieuwKnop` | `learning.js:1025`, `learning.js:1032`, `learning.js:1031` |
| `KENNIS`, `KPAD` in `dztOffline` | `dzt-schil.js:246` |
