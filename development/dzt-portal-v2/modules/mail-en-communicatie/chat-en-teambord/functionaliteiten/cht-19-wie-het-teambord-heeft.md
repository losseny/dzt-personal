# CHT-19 Wie het teambord heeft

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bepaalt per persoon of hij het teambord heeft (en daarmee Chat in het menu) en wie er op het bord staat.
- **Stand in v1:** vlaggen `teambord` (false), `teambord.team` (false) en per persoon `teambord.account:<id>` (bestaat pas als de schakelaar hem zet) (`migraties/1380-teambord-modus.sql:17-20`, `teambord/schakelaar.mjs:13-14`).
- **Wie:** iedereen in de kring: niet de agent en niet `agent`, `finance`, `partner`, `marketing`, `klant` of `kantoorscherm` (`inKring`, `hulp.mjs:13-14`).
- **Schermen:** geen eigen; bepaalt CHT-18, CHT-20, CHT-21, CHT-25 en CHT-26.
- **Routes, functie of taak:** `bordAan` (`teambord/routes.mjs:37-41`), `opBord` (`teambord/routes.mjs:106-112`).
- **Regels:**
  - `bordAan`: in de kring en `teambord` aan; daarbij moet het de eigenaar zijn (e-mail gelijk), of `teambord.team` aan, of `teambord.account:<id>` aan (`teambord/routes.mjs:39-40`).
  - `opBord`: met `teambord` uit niemand; met `teambord.team` aan het hele team uit de kring; anders de eigenaar en wie per persoon aan staat (`teambord/routes.mjs:107-111`). Zo staat alleen iemand op het bord die het bord zelf heeft (`teambord/routes.mjs:11-12`).
  - De routes van het teambord geven 404 aan wie het bord niet heeft (`teambord/routes.mjs:160`, `teambord/routes.mjs:179`, `teambord/routes.mjs:201`).
  - `focusVan` geeft alleen focus van een collega die het bord heeft (`teambord/routes.mjs:117`).
- **Gegevens:** leest `feature_flag`, `gebruiker`.
- **Toets:** `teambord/toets.mjs:67` (K7: uit voor niemand, aan voor de eigenaar en per persoon), `teambord/toets.mjs:76` (het team, nooit de partner).
- **Zekerheid:** `[gecontroleerd]`; de stand van de vlaggen in productie is `[onbekend]` (`CLAUDE.md:3551` noemt aan voor het hele team, `[alleen documentatie]`).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bordAan`, `opBord`, `VLAG`, `TEAM_VLAG` | `teambord/routes.mjs:38`, `teambord/routes.mjs:107`, `teambord/routes.mjs:27` |
| `inKring`, `BUITEN_KRING` | `hulp.mjs:14`, `hulp.mjs:13` |
