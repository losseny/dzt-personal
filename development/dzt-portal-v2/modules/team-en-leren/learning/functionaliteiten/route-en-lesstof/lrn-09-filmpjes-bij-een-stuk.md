# LRN-09 Filmpjes bij een stuk

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij elk nieuw stuk zoekt het model hooguit drie YouTube-video's over het onderwerp; de code houdt alleen video's van toegestane kanalen. Bestaande stukken zonder video kunnen apart worden aangevuld. De schil toont ze als kaarten die op YouTube openen.
- **Stand in v1:** aan, bij de batch (`learning/stof.mjs:388-390`); aanvullen met `npm run learning -- videos <e-mail>` (`scripts/learning.mjs:88-96`) `[gecontroleerd]`.
- **Wie:** de batch (als de eigenaar); het aanvullen schrijft als de persoon zelf (`learning/stof.mjs:296-311`).
- **Schermen:** onder een stuk, "Filmpjes om te kijken" (`learning.js:614-616`).
- **Routes, functie of taak:** `zoekVideos` (`learning/stof.mjs:281-289`), `keurVideo` (`learning/stof.mjs:266-278`), `videoPrompt` (`learning/stof.mjs:252-260`), `videosAanvullen` (`learning/stof.mjs:296-311`), `metBeeld` (`learning/routes.mjs:44-47`).
- **Regels:**
  - Alleen de kanalen in `VIDEO_KANALEN`, herkend aan de handle uit de oEmbed van YouTube; de oEmbed moet 200 geven (`learning/stof.mjs:246`, `learning/stof.mjs:266-278`).
  - De zoekvraag haalt DZT, Neryx en namen weg (`learning/stof.mjs:249-250`; namen niet overgenomen).
  - Een video telt nooit als bron voor de getalregel: hij staat in `bronnen` met soort `video` en de server zet hem apart (`learning/routes.mjs:40-47`). Geen video is nooit een fout (`learning/stof.mjs:280-289`).
  - De thumbnail komt van `i.ytimg.com`; de CSP laat dat toe (`server.mjs:1183-1185`).
- **Gegevens:** schrijft `learning.stuk.bronnen`.
- **Toets:** `learning/toets.mjs:34` (plaatjes en filmpjes).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `VIDEO_KANALEN`, `keurVideo`, `zoekVideos`, `videosAanvullen` | `learning/stof.mjs:246`, `learning/stof.mjs:266`, `learning/stof.mjs:281`, `learning/stof.mjs:296` |
| `metBeeld` | `learning/routes.mjs:44` |
