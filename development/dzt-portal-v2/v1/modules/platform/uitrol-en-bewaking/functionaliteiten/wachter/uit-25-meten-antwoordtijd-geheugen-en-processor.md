# UIT-25 Meten: antwoordtijd, geheugen en processor

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke ronde meet de wachter de antwoordtijd lokaal en van buitenaf, het vrije geheugen en de belasting van de processor, bepaalt daaruit de soort van de ronde (`weg`, `tunnel`, `traag`, `krap` of geen) en schrijft één regel in `logs/wachter-meting.jsonl`.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm; `node wachter.mjs stand` toont de laatste meting (UIT-31).
- **Routes, functie of taak:** geen route; `ronde` (`wachter.mjs:384-391`, `wachter.mjs:408-410`); `soortVan` (`wachter.mjs:58-64`).
- **Regels:**
  - De grenzen staan in `GRENS`: lokaal 2000 ms, van buitenaf 3000 ms, krap onder 600 MB vrij (`wachter.mjs:42`).
  - Traag is twee metingen boven de grens met 30.000 ms ertussen (`wachter.mjs:386-387`).
  - De volgorde van de soort: lokaal geen antwoord is `weg`; van buitenaf geen antwoord is `tunnel`; dan `traag`; dan `krap` (`wachter.mjs:58-64`).
  - Vrij geheugen komt van `os.freemem()`; de processor wordt over 1000 ms gemeten (`wachter.mjs:313-317`, `wachter.mjs:388`).
  - Een regel heeft de velden `t`, `l`, `b`, `v`, `c`, `s`; bij een probleem ook `top` (de vijf zwaarste programma's uit `tasklist`, per naam opgeteld) en bij een actie `a` (`wachter.mjs:390-391`, `wachter.mjs:408`, `wachter.mjs:67-76`).
  - Bij een probleem komt er ook een regel in `logs/wachter.log` met de vier waarden (`wachter.mjs:410`).
  - Opruimen: één keer per dag, buiten de stille uren, worden metingen ouder dan 14 dagen weggehaald; `wachter.log` boven 5 MB wordt `wachter.log.1` (`wachter.mjs:435-443`). Dat blok loopt alleen als er die dag nog minder dan 4 mails zijn verstuurd (`wachter.mjs:435`).
- **Gegevens:** geen tabellen; `logs/wachter-meting.jsonl`, `logs/wachter.log`.
- **Toets:** `wachter-toets.mjs:9` (soort), `wachter-toets.mjs:16` (tasklist, ook met Nederlandse punten). `wachter-toets.mjs` staat niet in de keten.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `GRENS` | `wachter.mjs:42` |
| `soortVan`, `groepeer`, `cpu`, `processen`, `getimed` | `wachter.mjs:58`, `wachter.mjs:67`, `wachter.mjs:313`, `wachter.mjs:347`, `wachter.mjs:305` |
| `leesMetingen` | `wachter.mjs:448` |
