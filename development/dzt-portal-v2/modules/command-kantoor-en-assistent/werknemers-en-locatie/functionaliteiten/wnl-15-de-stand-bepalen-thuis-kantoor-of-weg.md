# WNL-15 De stand bepalen: thuis, kantoor of weg

**Module:** [Werknemers en locatie](../werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** uit de seintjes volgt één stand: thuis, op kantoor of weg, met sinds wanneer. Een korte onderbreking van het netwerk verandert de stand niet.
- **Stand in v1:** aan zodra `aanwezig` niet `uit` staat (zie [WNL-14](wnl-14-het-seintje-ontvangen.md)).
- **Wie:** geen persoon; een regel. Er is één stand, van de eigenaar (`migraties/701-locatie-aanwezig.sql:14-17`).
- **Schermen:** geen eigen scherm; de stand staat in de chip ([WNL-17](wnl-17-de-chip-op-vandaag.md)).
- **Routes, functie of taak:** `huidig` (`locatie/kern.mjs:30-34`) en `na` (`locatie/kern.mjs:37-41`).
- **Regels:**
  - Opgeslagen standen zijn alleen `thuis` en `kantoor` (`migraties/701-locatie-aanwezig.sql:18`). `weg` wordt nooit opgeslagen maar volgt uit `uit_op` (`locatie/kern.mjs:5`, `migraties/701-locatie-aanwezig.sql:15`).
  - Geen rij, of het laatste seintje is 24 uur of ouder: geen stand (`VERVALT_NA_UUR`, `locatie/kern.mjs:16`, `locatie/kern.mjs:31`).
  - Verbroken (`uit_op` gezet) en dat 5 minuten of langer geleden: `weg`, sinds `uit_op` (`WEG_NA_MIN`, `locatie/kern.mjs:15`, `locatie/kern.mjs:32`). Anders de opgeslagen stand met "sinds" (`locatie/kern.mjs:33`).
  - Een `-in` met dezelfde stand als nu: `uit_op` leeg, "sinds" blijft (de korte dip) (`locatie/kern.mjs:39`).
  - Een `-in` met een andere stand, of na `weg`: nieuwe stand met "sinds" nu (`locatie/kern.mjs:39`).
  - Een `-uit` met dezelfde stand als nu: `uit_op` wordt gezet als het nog leeg was (`locatie/kern.mjs:40`).
  - Een `-uit` van een andere stand, of zonder stand: genegeerd (`locatie/kern.mjs:40`).
  - Elk geldig seintje zet `gezien_op` op nu (`locatie/kern.mjs:39-40`).
  - Alles wordt bij elke lezing opnieuw uitgerekend; geen timer, geen ronde (`locatie/kern.mjs:6`).
- **Gegevens:** `locatie_aanwezig` (`stand`, `sinds`, `uit_op`, `gezien_op`).
- **Toets:** `locatie/toets.mjs:15-40`.
- **Zekerheid:** `[gecontroleerd]`. Of 5 minuten op een toestel past, is volgens het commentaar niet op een toestel getoetst (`locatie/kern.mjs:15`).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `huidig` | `locatie/kern.mjs:30` |
| `na` | `locatie/kern.mjs:37` |
| `WEG_NA_MIN`, `VERVALT_NA_UUR` | `locatie/kern.mjs:15-16` |
