# WSC-15 Een project offline beschikbaar maken, vernieuwen of weghalen

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met verbinding zet de gebruiker een project op zijn toestel met de knop Offline beschikbaar. Het project, de documentatie, de tekeningen, de notities, de meetings en de foto's van de modellen staan dan in de browser. Daarna kan hij het vernieuwen of weghalen.
- **Stand in v1:** aan, zonder flag; de knop staat op de projectpagina en de documentatie (zie de module Projecten). `[gecontroleerd]`.
- **Wie:** wie het project mag zien (`werk.gebruiken` of partner); de server beslist per pad.
- **Schermen:** `offlineKnop` (`werk/scherm.js:131-150`); de lijst onder Offline beschikbaar op Wacht op verbinding (`werk/scherm.js:183-184`).
- **Routes, functie of taak:** `OFFLINE.bewaarProject` haalt `GET /api/werkprojecten/:id`, `/api/projectdoc/:id`, `/api/projectdoctekeningen/:id`, `/api/projectnotities/:id`, `/api/projectmeetings/:id`, `/api/ik`, `/api/lijsten` en per model `GET /api/projectdocmodel/:rij` (`werk/offline.js:37-38`, `werk/offline.js:382-410`); `OFFLINE.verwijderProject` (`werk/offline.js:411-419`).
- **Regels:**
  - Alles wordt eerst vers opgehaald en dan in één transactie bewaard; bij een fout (bijvoorbeeld een volle opslag) blijft er geen half project achter (`werk/offline.js:398-406`).
  - Een pad dat 403 of 404 geeft, wordt overgeslagen, behalve het project zelf (meetings en lijsten bestaan niet voor een partner) (`werk/offline.js:386`).
  - Per model één foto, als `data:`-adres (`werk/offline.js:388-397`).
  - Voor het bewaren gaan eruit: het geldblok van het project, logins, wachtwoorden, IP-adressen, kabels en de regels van de soort toegang (`werk/offline.js:44-52`). Zie WSC-16.
  - Na bewaren vraagt de app vaste opslag aan (`navigator.storage.persist`) (`werk/offline.js:408`).
  - Weghalen vraagt bevestiging; wat nog wacht op verbinding, blijft staan (`werk/scherm.js:143-144`). Het project gaat eerst uit de lijst, dan zijn kopieën en foto's; staat er geen project meer op het toestel, dan gaan ook `/api/ik` en `/api/lijsten`, behalve `/api/ik` zolang Mijn werk op het toestel staat (`werk/offline.js:411-419`).
  - De meldingen: "Staat nu op dit toestel: ook zonder verbinding te zien en te bewerken, tot 14 dagen na de laatste keer met verbinding", "Vernieuwd op dit toestel", "Daarvoor is verbinding nodig" en bij een browser zonder IndexedDB "Offline bewaren kan in deze browser niet" (`werk/scherm.js:135-136`, `werk/scherm.js:148`).
- **Gegevens:** IndexedDB `dzt-werk-offline`: `kopie`, `beeld`, `project` (`werk/offline.js:146-151`).
- **Toets:** `werk/toets-offline.mjs:22-44` (wat bewaard mag worden en wat eruit gaat), `werk/toets-offline.mjs:130` (weghalen laat `/api/ik` staan).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `offlineKnop` | `werk/scherm.js:131` |
| `bewaarProject`, `verwijderProject`, `projectPaden` | `werk/offline.js:382`, `werk/offline.js:411`, `werk/offline.js:37` |
