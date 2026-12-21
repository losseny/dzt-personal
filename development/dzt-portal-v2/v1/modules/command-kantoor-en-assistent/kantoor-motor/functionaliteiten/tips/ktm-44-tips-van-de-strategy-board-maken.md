# KTM-44 Tips van de Strategy board maken

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op maandag, woensdag en vrijdag maakt het systeem drie concrete tips voor het bedrijf, elk met wat te doen, waarom, waar het speelt en een bron uit een vaste lijst van boeken. De code kiest de onderwerpen uit de zakelijke stand; per tip één modelaanroep, gekeurd in code.
- **Stand in v1:** achter de flag `board.tips` (beginwaarde false, `migraties/616-board-tips.sql:30-31`; `kantoor/tips.mjs:394`). Met de hand ook met de flag uit: `npm run kantoor -- board-tips [--droog]` (`scripts/kantoor.mjs:2-3`, `scripts/kantoor.mjs:13-30`). `[gecontroleerd]`
- **Wie:** het systeem, voor de eigenaar.
- **Schermen:** geen; de tips staan daarna op de kaart (KTM-45).
- **Routes, functie of taak:** taak `board-tips`, elk kwartier (`server.mjs:2256-2260`); `tipsRonde` (`kantoor/tips.mjs:393-404`); `tipsRondeNu` (`kantoor/tips.mjs:378-386`); `maakTips` (`kantoor/tips.mjs:326-364`); `bewaarTips` (`kantoor/tips.mjs:367-375`).
- **Regels:** alleen op maandag, woensdag en vrijdag van 07:00 tot 12:00 Amsterdamse tijd (`kantoor/tips.mjs:29-30`, `kantoor/tips.mjs:41-44`); één ronde per dag, ook als het mislukte: de dag staat in `instelling` `board_tips` vóór de ronde (`kantoor/tips.mjs:397-402`). De stand: offertes en Care uit de database, deadlines, zaken, team en het kwartaaldoel via `GET /api/overzicht` en de kwartaalstand (`kantoor/tips.mjs:54-59`, `kantoor/tips.mjs:74-107`, `server.mjs:1679`); mailonderwerpen alleen als aantallen (`kantoor/tips.mjs:79`). De stand mag niets uit `personal_*` en niets dat privé lijkt bevatten, anders stopt de ronde (`keurStand`, `kantoor/tips.mjs:110-120`, `kantoor/tips.mjs:256`). Het enige uit `personal_groei` is één hoofdstuk van een eigen boek, gelezen met de RLS-sleutel van de eigenaar in een leestransactie (`kantoor/tips.mjs:60-64`, `kantoor/tips.mjs:306-320`). Onderwerpen: de twee sterkste signalen en één op een pijler die per ronde rouleert (`kantoor/tips.mjs:159-201`). Keuring: lengtes, domein `DZT` of `Sales`, bron in de canon en niet twee keer per ronde, geen boek buiten de canon in de tekst, geen link, niets privé, geen getal zonder bron, Nederlands (`kantoor/tips.mjs:276-296`). Hooguit twee pogingen per tip, de tweede met de reden van de afkeuring (`kantoor/tips.mjs:344-357`). Model `sonnet` via `vraagClaudeCli`, hooguit 4 minuten, niet onder `UREN_PG` (`kantoor/tips.mjs:300-303`). Opslaan: dag en nummer uniek, nooit dubbel (`kantoor/tips.mjs:367-375`, `migraties/616-board-tips.sql:22`). In het log alleen codes en tellingen (`kantoor/tips.mjs:18`, `server.mjs:2258`).
- **Gegevens:** schrijft `board_tip`, `instelling`; leest `offerte`, `klant`, `care_contract`, `personal_groei.leer_boek`.
- **Toets:** `kantoor/toets-tips.mjs:15-158`.
- **Zekerheid:** `[gecontroleerd]`; de inhoud van de canon en het profiel (`groei/leerlijnen.mjs`, `groei/route.mjs`) is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `tipsRonde`, `tipsDag`, `rondeNr`, `standVan`, `keurStand`, `kiesOnderwerpen`, `kiesBoekdeel`, `tipsPrompt`, `keurTip`, `maakTips` | `kantoor/tips.mjs:393`, `kantoor/tips.mjs:41`, `kantoor/tips.mjs:46`, `kantoor/tips.mjs:74`, `kantoor/tips.mjs:110`, `kantoor/tips.mjs:181`, `kantoor/tips.mjs:204`, `kantoor/tips.mjs:229`, `kantoor/tips.mjs:276`, `kantoor/tips.mjs:326` |
