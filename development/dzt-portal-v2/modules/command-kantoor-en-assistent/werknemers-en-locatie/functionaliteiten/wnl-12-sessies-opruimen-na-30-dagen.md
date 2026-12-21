# WNL-12 Sessies opruimen na 30 dagen

**Module:** [Werknemers en locatie](../werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** sessies en gebeurtenissen die ouder zijn dan 30 dagen worden gewist.
- **Stand in v1:** aan.
- **Wie:** geen persoon; een achtergrondtaak.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** de taak `opruimen`, elke `3600e3` ms, die naast het gewone opruimen `werknemersOpruimen` aanroept (`server.mjs:2208`); functie `werknemersOpruimen` (`werknemers/routes.mjs:104-108`).
- **Regels:**
  - Weg: `ai_gebeurtenis` met `tijd` ouder dan 30 dagen en `ai_sessie` met `laatst` ouder dan 30 dagen (`BEWAAR_DAGEN`, `werknemers/kern.mjs:13`, `werknemers/routes.mjs:105-106`).
  - Een gewiste sessie neemt haar gebeurtenissen mee (`ON DELETE CASCADE`, `migraties/1293-werknemers.sql:33`).
  - Geeft alleen aantallen terug (`werknemers/routes.mjs:107`).
  - Tot 20 december 2026 liep dit elke minuut in de taak `werknemers` (`werknemers/routes.mjs:103`).
- **Gegevens:** wist uit `ai_gebeurtenis`, `ai_sessie`.
- **Toets:** `werknemers/toets.mjs:166-173`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `werknemersOpruimen` | `werknemers/routes.mjs:104` |
| De taak `opruimen` | `server.mjs:2208` |
