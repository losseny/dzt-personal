# VND-07 Uren en facturen op Open

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de groep Uren en facturen toont weken om te beoordelen, ritten die nog vastgelegd moeten worden, twijfel bij uren uit de agenda en facturen die klaar zijn om uit te geven of te versturen. Alleen tonen; een tik opent het scherm dat erbij hoort.
- **Stand in v1:** aan (`vandaag/open.mjs:352-403`). Facturen alleen voor de eigenaar met `factuur.lezen` (`server.mjs:626`).
- **Wie:** weken met `uur.goedkeuren`, ritten met `rit.eigen`, twijfel-uren met `uur.eigen` (`server.mjs:625`).
- **Schermen:** de groep Uren en facturen op Open; een factuurrij opent Sales of de Uren-app in het portaal (`vandaag/open.mjs:378`, `vandaag/open.mjs:401`).
- **Routes, functie of taak:** `urenRijen` (`vandaag/open.mjs:352`), `factuurRijen` (`vandaag/open.mjs:379`); bronnen `/api/weken`, `/api/agenda`, `/api/ritten`, `/api/urenvoorstel?vragen=1`, `/api/facturen`, `/api/factureerbaar`, `/api/care` en `urenNietGoedgekeurd` (`vandaag/open.mjs:526-547`, `server.mjs:632`).
- **Regels:**
  - Week: alleen status `ingediend` (`vandaag/open.mjs:355`).
  - Rit: een afspraak op een echte plek die voorbij is zonder rit eraan of op die dag aan iets anders (`vandaag/open.mjs:353-357`).
  - Twijfel: "Was je … bij …?" per voorstel, of één vraag voor een reis over meerdere dagen (`vandaag/open.mjs:360-366`).
  - Facturen: concept dat uitgegeven kan worden (geen dubbel), uitgegeven maar niet verstuurd en niet betaald (niet volledig gecrediteerd), factureerbaar werk per project, Care-termijnen of meerwerk; factureerbare uren die nog niet goedgekeurd zijn (`vandaag/open.mjs:384-402`). Eén route niet gelezen = het hele blok niet (`vandaag/open.mjs:544-547`).
  - Er wordt niets uitgegeven of verstuurd (`vandaag/open.mjs:371`).
- **Gegevens:** geen eigen tabel; via de routes van uren, ritten en facturen.
- **Toets:** `vandaag/toets.mjs:713` en verder `[onbekend]` welk blok facturen dekt.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `urenRijen`, `factuurRijen`, `SALES` | `vandaag/open.mjs:352-403` |
