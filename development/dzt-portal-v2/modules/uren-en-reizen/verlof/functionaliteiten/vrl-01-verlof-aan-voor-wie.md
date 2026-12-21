# VRL-01 Verlof aan voor wie: de twee schakelaars en het menu-item

**Module:** [Verlof](../verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** of Verlof voor iemand bestaat, beslissen twee vlaggen: `verlof` zet het aan voor de eigenaar, `verlof.team` daarnaast voor iedereen in de kring. Staat het voor iemand aan, dan komt Verlof in de zijbalk en de lade van de Uren-app; `#verlof` opent het scherm, ook vanuit het belletje.
- **Stand in v1:** flag `verlof` (beginwaarde true), flag `verlof.team` (beginwaarde false) (`migraties/1550-verlof.sql:53-56`). Voor het team dus uit tot `verlof.team` aangaat.
- **Wie:** iedereen in de kring (`hulp.mjs:13-14`); de eigenaar ook zonder `verlof.team`.
- **Schermen:** Uren-app, zijbalk en lade (`urenapp/urenapp.js:1713-1714`); de hash `#verlof` (`urenapp/urenapp.js:1682-1684`, `urenapp/urenapp.js:1711`); de titel `Verlof` (`urenapp/urenapp.js:1623`); het icoon `verlof` (`urenapp/urenapp.js:117`); de tekst "Verlof staat nog niet aan." als de route `aan: false` geeft (`urenapp/urenapp.js:1581`).
- **Routes, functie of taak:** `GET /api/verlof` geeft `{ aan: false }` als het uit staat (`verlof/routes.mjs:173`); de twee `POST`-routes geven dan 404 (`verlof/routes.mjs:198`, `verlof/routes.mjs:221`). De toets voor aan is de functie `aan` (`verlof/routes.mjs:143`).
- **Regels:** aan = in de kring, vlag `verlof` aan en eigenaar of vlag `verlof.team` aan (`verlof/routes.mjs:143`). De eigenaar is `isFitEigenaar` en geen agent (`verlof/routes.mjs:142`, `fit/routes.mjs:17`). Het menu-item komt alleen als `GET /api/verlof` `aan` zegt; bij een fout komt het niet (`urenapp/urenapp.js:1714`). De hash opent het scherm altijd; de route zegt zelf of het aan staat (`urenapp/urenapp.js:1682-1683`). Op de host `uren.` en het portaal is het pad toegelaten via `UREN_PAD` (`server.mjs:239`, `server.mjs:276`).
- **Gegevens:** leest `feature_flag` via `vlag` (`hulp.mjs:33`).
- **Toets:** `verlof/toets.mjs:91-97` (eerst alleen de eigenaar; het team ziet niets en kan niets aanvragen).
- **Zekerheid:** `[gecontroleerd]`. Welke stand de vlaggen in productie hebben is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `isEig`, `aan` | `verlof/routes.mjs:142`, `verlof/routes.mjs:143` |
| `naarVerlof`, menu-item | `urenapp/urenapp.js:1683`, `urenapp/urenapp.js:1714` |
| Vlaggen in de migratie | `migraties/1550-verlof.sql:53-56` |
