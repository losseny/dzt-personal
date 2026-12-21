# CMD-43 Je dag-kaart: samenvatting, Let op en Misschien vergeten

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een kaart met de samenvatting van de dag, wat niet gelezen is, Let op (met tijd of afzender) en Misschien vergeten: alleen wat
  niet op Wat nu staat, drie in beeld en de rest onder "en N meer", met per rij Vraag Chief.
- **Stand in v1:** niet in beeld. De kaart wordt getekend door `ochtend()` in het gesprek (`app.js:10120`, `app.js:6833`) en
  `jeDag.wat` door het oude Vandaag (`app.js:7923`); het gesprek vraagt de opener alleen nog vanaf het oude Vandaag (`app.js:6839`)
  en het startscherm zet hem zonder opener neer (`app.js:7342`); `toonVandaag` wordt niet getoond (`app.js:366-367`). Vraag Chief valt
  weg zolang `GEEN_CHAT` aan staat (`jedag.js:37`).
- **Wie:** de eigenaar.
- **Schermen:** geen in beeld.
- **Routes, functie of taak:** `sleutelsVan`, `filter`, `blok`, `wat` (`jedag.js:12-76`); de inhoud komt van de server als `kaart.jedag`
  in `GET /api/kantoor?opener` (module kantoor-motor en vandaag-en-dag, `CLAUDE.md:1001` `[alleen documentatie]`).
- **Regels:**
  - Is Wat nu niet helemaal gelezen, dan zegt de kaart dat in plaats van stil te verbergen (`jedag.js:3-5`, `jedag.js:42`, `jedag.js:51`).
  - Niet opnieuw tekenen wat niet veranderd is (`jedag.js:43-47`).
  - Vraag Chief één keer per rij tot herladen (`jedag.js:25-34`).
  - Een agenda-item opent Google Agenda in een nieuw tabblad, een zaak in de app (`jedag.js:27-28`).
- **Gegevens:** geen.
- **Toets:** `vandaag/toets.mjs:497-500` en verder (Misschien vergeten).
- **Zekerheid:** `[gecontroleerd]` voor de code; of de kaart nog ergens in beeld komt is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `sleutelsVan`, `filter` | `jedag.js:12-20` |
| `vraag`, `rij`, `tekenVergeten`, `blok`, `wat` | `jedag.js:29-76` |
| Aanroepen | `app.js:7923`, `app.js:10120` |
