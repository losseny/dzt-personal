# CMD-38 De autostand

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** onderweg met een doel ligt een donker scherm over het startscherm: het doel en de plek, een ring met nog N minuten, aankomst
  en start (ruim of te laat), één let-op, de knoppen Navigeer en QR plus Briefing voorlezen. Op de terugweg: naar huis of kantoor. In de
  auto zonder doel een eenvoudige stand met de volgende zakelijke afspraak.
- **Stand in v1:** aan. De knop Praat valt weg zolang `GEEN_CHAT` aan staat (`app.js:7622`).
- **Wie:** de gebruiker van het startscherm.
- **Schermen:** `section.auto` op `#vandaag` (`app.js:7339`, `autoEl`, `app.js:7164-7229`; opmaak `index.html:1246` en verder).
- **Routes, functie of taak:** `jeDag.autostand` (`jedag.js:721-773`), `autoEenvoudig` (`jedag.js:711-720`); `autoTeken`
  (`app.js:7609-7623`); `GET /api/tegel` voor het kaartje (`app.js:7168`); `GET /api/lijst` voor de deelnemers (`app.js:7618`). De functies in `jedag.js` horen sinds het besluit van Losseny van 21 december 2026 bij de module vandaag-en-dag; daar staan ze beschreven in [VND-65](../../../vandaag-en-dag/functionaliteiten/jedag/vnd-65-de-gegevens-van-de-autostand.md). Deze functionaliteit beschrijft wat Command ermee doet.
- **Regels:**
  - Aankomst: de live rit voor dit doel wint, anders vertrek plus reistijd, maar niet als die al voorbij is (`jedag.js:742-746`).
  - Let-op: eerst de receptiezin uit de toegangsmail (hooguit 34 tekens) en "ID mee", dan wat niet geregeld is; hooguit twee delen
    (`jedag.js:748-759`, `jedag.js:770`).
  - Briefing: wie de toegang regelde, het aantal deelnemers met hun organisaties en wat mee moet; anders de klantbriefing
    (`jedag.js:760-765`).
  - In de auto: `?auto=1` zet `localStorage` `dzt-auto` op dit toestel; vervalt na 3 uur of met Gewone weergave (`app.js:374-378`,
    `app.js:7091-7096`).
  - Gewone weergave zet de stand uit voor dit doel, alleen op deze pagina (`app.js:7606-7612`, `app.js:7621`).
  - Zonder kaartje van de server een vaste tekening (`app.js:7160-7161`, `app.js:7171`).
  - De terugweg toont nooit een huisadres; de QR parkeren blijft zolang de reservering loopt (`jedag.js:724-735`).
- **Gegevens:** `localStorage` `dzt-auto`.
- **Toets:** `vandaag/toets.mjs:1450-1454` en verder (de autostand).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `lijstZin`, `autoEenvoudig`, `autostand` | `jedag.js:705-773` |
| `inAuto` | `app.js:7091-7096` |
| `AUTO_ICOON`, `autoEl` | `app.js:7155-7229` |
| `autoTeken` | `app.js:7609-7623` |
