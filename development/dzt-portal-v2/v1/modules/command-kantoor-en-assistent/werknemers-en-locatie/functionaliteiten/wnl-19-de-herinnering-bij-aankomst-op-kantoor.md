# WNL-19 De herinnering bij aankomst op kantoor

**Module:** [Werknemers en locatie](../werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** komt de eigenaar op kantoor aan, dan krijgt hij één pushmelding met zijn open to-do's van vandaag die voor kantoor zijn.
- **Stand in v1:** achter drie schakelaars: `kantoor.herinnering` in `locatie_beleid`, beginwaarde `aan` (`migraties/1475-kantoor-herinnering.sql:5`); de flag `todo.postgres`, beginwaarde false (`migraties/1210-todo.sql:19`); en `aanwezig` mag niet `uit` staan, want anders komt er geen stand (`locatie/routes.mjs:76`, beginwaarde `uit` in `migraties/701-locatie-aanwezig.sql:5`). Met die beginwaarden gaat er niets uit (`locatie/herinnering.mjs:37`). Ook in de stand `schaduw` van `aanwezig` gaat de melding uit (`locatie/routes.mjs:76`; de toets draait in `schaduw`, `locatie/toets.mjs:293`). De stand in productie is `[onbekend]`.
- **Wie:** alleen de eigenaar, op zijn eigen toestellen; nooit mail (`locatie/herinnering.mjs:9`, `locatie/herinnering.mjs:43-44`).
- **Schermen:** geen scherm; de melding opent Vandaag in Command (`locatie/herinnering.mjs:57`).
- **Routes, functie of taak:** geen route en geen ronde: het seintje roept het aan bij een nieuwe aankomst op kantoor ([WNL-14](wnl-14-het-seintje-ontvangen.md), `server.mjs:1083-1084`). Functies `kantoorHerinnering` (`locatie/herinnering.mjs:35-63`), `voorKantoor` (`locatie/herinnering.mjs:24-27`), `regelVan` (`locatie/herinnering.mjs:30-33`).
- **Regels:**
  - Alleen bij de overgang naar kantoor, een nieuwe "sinds"; een herhaald `kantoor-in` of een korte dip telt niet (`locatie/herinnering.mjs:5-6`, `locatie/routes.mjs:53`).
  - Niets zonder VAPID-sleutels, zonder eigenaar, met `kantoor.herinnering` niet `aan` of met `todo.postgres` uit (`locatie/herinnering.mjs:36-37`).
  - Niets als de stand niet `kantoor` is (`locatie/herinnering.mjs:39`) of als `werkStil` waar is: stille uren of rust (`locatie/herinnering.mjs:40`, zie [WNL-16](wnl-16-rust-en-het-dempen-van-werkpushes.md)). Er komt dan later die dag geen nieuwe poging; pas bij de volgende aankomst.
  - De to-do's: rijen in `todo` die niet weg zijn met `Bij aankomst` = `Kantoor` in `props` (`locatie/herinnering.mjs:19`, `locatie/herinnering.mjs:41`), omgezet met `naarTodo` en dan alleen met status `Today` of een datum tot en met vandaag (`locatie/herinnering.mjs:24-27`). Volgens het commentaar laat `naarTodo` privé en gevoelig weg (`locatie/herinnering.mjs:7-8`); `vandaag/todo.mjs` is niet gelezen. Geen to-do's: geen melding (`locatie/herinnering.mjs:42`).
  - Toestellen: de pushtoestellen van de gebruiker met het e-mailadres van de eigenaar die niet verlopen zijn; geen toestel: niets (`locatie/herinnering.mjs:43-45`).
  - Hooguit één per dag: eerst `herinnerd` op de datum van vandaag zetten in de ene rij van de stand; stond die datum er al, dan niets (`locatie/herinnering.mjs:46-48`, `migraties/1475-kantoor-herinnering.sql:6-7`).
  - Vlak vóór het versturen worden de schakelaar, de stand en `werkStil` opnieuw gelezen; klopt een ervan niet meer, dan gaat `herinnerd` terug naar de vorige waarde en gaat er niets uit (`locatie/herinnering.mjs:49-51`).
  - De melding: titel "Op kantoor: 1 to-do" of "Op kantoor: N to-do's"; de regel met hooguit vier titels gescheiden door " · ", ingekort tot 170 tekens, met " · +N" als het er meer zijn; link naar `/#vandaag`; tag `kantoor-<datum>` (`locatie/herinnering.mjs:29-33`, `locatie/herinnering.mjs:56-57`).
  - Per toestel: verlopen wordt gemarkeerd, aangenomen zet `laatst_ok` (`locatie/herinnering.mjs:59-60`). Een mislukte verzending wordt niet opnieuw geprobeerd (de datum staat er al, `locatie/herinnering.mjs:48`).
  - Geen logregel; de functie geeft alleen een code terug (`locatie/herinnering.mjs:12`, `locatie/herinnering.mjs:62`).
- **Gegevens:** leest `locatie_beleid`, `locatie_aanwezig`, `feature_flag`, `todo`, `push_toestel`, `app_users`, `gebruiker`; schrijft `locatie_aanwezig.herinnerd`, `push_toestel` (`verlopen`, `laatst_ok`).
- **Toets:** `locatie/toets.mjs:289-370`.
- **Zekerheid:** `[gecontroleerd]`; `stuurPush`, `commandLink` en `naarTodo` zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kantoorHerinnering` | `locatie/herinnering.mjs:35` |
| `voorKantoor`, `regelVan` | `locatie/herinnering.mjs:24`, `locatie/herinnering.mjs:30` |
| De aanroep bij aankomst | `locatie/routes.mjs:53`, `locatie/routes.mjs:59`, `server.mjs:1084` |
| Het veld Bij aankomst bij de to-do | `vandaag/todo.mjs:45` |
