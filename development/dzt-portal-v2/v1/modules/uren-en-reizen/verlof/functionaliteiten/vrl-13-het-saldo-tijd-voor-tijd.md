# VRL-13 Het saldo tijd-voor-tijd

**Module:** [Verlof](../verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** goedgekeurd overwerk komt als saldo bij; goedgekeurde vrije uren van het saldo gaan eraf. Het saldo is op te nemen als vrije uren en wordt nooit uitbetaald.
- **Stand in v1:** aan, als rekenregel (`verlof/routes.mjs:57-58`).
- **Wie:** ieder voor zichzelf; de eigenaar ziet het saldo van iedereen (VRL-08, VRL-09).
- **Schermen:** de tegel "Overuren (saldo)" met het opgenomen deel (`urenapp/urenapp.js:1532`); het vinkje bij vrije uren met het saldo (`urenapp/urenapp.js:1554`); de kolom Saldo in het team en bij de open aanvragen (`urenapp/urenapp.js:1587`, `urenapp/urenapp.js:1594`).
- **Routes, functie of taak:** `saldoVan` (`verlof/routes.mjs:57-58`), gebruikt in `overzicht` (`verlof/routes.mjs:82`), bij aanvragen (`verlof/routes.mjs:210`) en bij goedkeuren zonder de aanvraag zelf (`verlof/routes.mjs:232`).
- **Regels:** alleen `goedgekeurd` telt (`verlof/routes.mjs:57`). Het saldo telt over alle jaren, niet per jaar (`verlof/routes.mjs:56`, `urenapp/urenapp.js:1573`). Aangevraagde vrije uren van het saldo verlagen het saldo pas bij goedkeuren; bij het aanvragen wordt alleen gekeken of het saldo nu genoeg is (`verlof/routes.mjs:209-211`). Een negatief saldo toont het scherm met een minteken (`urenapp/urenapp.js:1513`). Nooit uitbetaald en niet naar de salarisverwerking staat in commentaar `[alleen documentatie]` (`verlof/routes.mjs:7`, `migraties/1550-verlof.sql:6`); in de code van de module is geen uitgang naar buiten gevonden `[gecontroleerd]`.
- **Gegevens:** leest `verlof`.
- **Toets:** `verlof/toets.mjs:35-36` (saldo, zonder de aanvraag zelf); `verlof/toets.mjs:107` en `verlof/toets.mjs:131-133` (zonder en met saldo).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `saldoVan` | `verlof/routes.mjs:57` |
| Controle bij aanvragen en goedkeuren | `verlof/routes.mjs:209`, `verlof/routes.mjs:231` |
