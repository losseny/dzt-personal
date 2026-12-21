# WNL-21 De stand voor andere modules

**Module:** [Werknemers en locatie](../werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** andere delen van het portaal vragen de huidige stand van de eigenaar op (thuis, kantoor of weg), bijvoorbeeld voor de rijtijd naar huis en voor wie er op kantoor is.
- **Stand in v1:** `huidigeStand` geeft een stand als `aanwezig` niet `uit` staat, dus ook in `schaduw` (`locatie/routes.mjs:73-77`). Het kantoorscherm leest de stand alleen met `aanwezig` = `aan` (`kantoorscherm/routes.mjs:77-78`).
- **Wie:** de aanroepende module bepaalt wie het ziet; zie [koppelingen](../koppelingen.md).
- **Schermen:** geen eigen scherm.
- **Routes, functie of taak:** `huidigeStand` (`locatie/routes.mjs:73-78`); `huidig` uit `locatie/kern.mjs:30`, ook rechtstreeks gebruikt.
- **Regels:**
  - `huidigeStand` geeft `thuis`, `kantoor`, `weg` of null; bij `aanwezig` = `uit` en bij elke fout null (`locatie/routes.mjs:72-77`).
  - Gebruik door `POST /api/naarhuis`: zonder positie en met de stand `thuis` het antwoord `{ thuis: true }`; met `kantoor` het adres van het bedrijf als begin; 's avonds zonder positie alleen bij `kantoor` of `weg` (`dag/routes.mjs:1057-1063`).
  - Gebruik door de herinnering bij aankomst ([WNL-19](wnl-19-de-herinnering-bij-aankomst-op-kantoor.md)) (`locatie/herinnering.mjs:39`, `locatie/herinnering.mjs:49`).
  - Het kantoorscherm leest `locatie_aanwezig` met een eigen query en `huidig`; de gemeten stand gaat boven de agenda en collega's zien alleen de stand (`kantoorscherm/routes.mjs:74-81`, `kantoorscherm/routes.mjs:96`). Het teambord gebruikt dezelfde regel via het kantoorscherm (`teambord/routes.mjs:6`, `teambord/routes.mjs:19`).
  - Het commentaar van Wie is waar noemt het seintje als bron (`wieiswaar/routes.mjs:10`); in de gelezen importregels haalt dat bestand alleen `buitenWerktijd` uit het kantoorscherm (`wieiswaar/routes.mjs:21`) `[onbekend]` of het de stand leest.
- **Gegevens:** leest `locatie_beleid`, `locatie_aanwezig`.
- **Toets:** geen eigen toets voor `huidigeStand` gevonden in `locatie/toets.mjs`; de herinnering gebruikt hem in `locatie/toets.mjs:289-370`.
- **Zekerheid:** `[gecontroleerd]` voor `locatie/`; de andere bestanden zijn alleen op de genoemde regels gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `huidigeStand` | `locatie/routes.mjs:73` |
| `POST /api/naarhuis` | `dag/routes.mjs:1052` |
| `standEigenaar` op het kantoorscherm | `kantoorscherm/routes.mjs:75` |
