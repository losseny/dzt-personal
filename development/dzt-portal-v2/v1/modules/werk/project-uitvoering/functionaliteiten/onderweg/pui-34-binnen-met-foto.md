# PUI-34 Binnen afvinken met foto

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie het pakket ontvangt, maakt een foto van het pakket of de pakbon en vinkt het af; de inkoopregel gaat naar 5 (binnen).
- **Stand in v1:** achter de flag `werk` (false). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken` of `werk.eigen` voor een inkoopregel; alleen het team voor een los pakket (`ontvangst/ontvangst.mjs:156`, `ontvangst/ontvangst.mjs:180`).
- **Schermen:** knop Binnen: maak foto met de camera en een opmerking op `/onderweg` (`ontvangst/scherm.js:30-46`). De pagina verkleint de foto tot hooguit 1600 px als JPEG; een HEIC-foto geeft een duidelijke melding (`ontvangst/scherm.js:10-18`).
- **Routes, functie of taak:** `POST /api/ontvangstbinnen` met `stap_id` of `id` (`ontvangst/ontvangst.mjs:155-190`).
- **Regels:**
  - Een foto is verplicht voor een pakket: JPEG, PNG of WebP, herkend aan de eerste bytes, hooguit 4000000 bytes (413) (`ontvangst/ontvangst.mjs:23-24`, `ontvangst/ontvangst.mjs:118-124`). Het verzoek mag hooguit 7100000 bytes zijn (`server.mjs:1621`).
  - Opmerking hooguit 300 tekens (`ontvangst/ontvangst.mjs:158-159`).
  - Inkoopregel: vers gelezen met `FOR UPDATE`, van een lopend project, met een orderstatus onder 5 (409) (`ontvangst/ontvangst.mjs:163-166`). Een rij in `ontvangst` wordt gemaakt of uit `schaduw`, `onderweg` of `weg` gehaald (`ontvangst/ontvangst.mjs:168-169`); de titel wordt de tekst van de regel (`ontvangst/ontvangst.mjs:170-172`).
  - Staat het pakket al op binnen maar de regel niet, dan 409 met de vraag eerst Ongedaan te doen; door een ander net afgevinkt ook 409 (`ontvangst/ontvangst.mjs:173-175`).
  - De regel gaat naar 5, met `nog_naar_notion` en een hogere `row_version`; daarna wordt hij teruggelezen (`ontvangst/ontvangst.mjs:176-177`). De oude status staat in `van_status` voor Ongedaan (`ontvangst/ontvangst.mjs:171`).
  - Los pakket: alleen stand `onderweg` zonder regel (`ontvangst/ontvangst.mjs:182-184`).
  - Daarna het belletje (PUI-40) en audit `ontvangst.binnen` (`ontvangst/ontvangst.mjs:186-188`).
- **Gegevens:** schrijft `ontvangst`, `projectstap`, `inbox`.
- **Toets:** `ontvangst/toets.mjs:105`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/ontvangstbinnen'`, `leesFoto`, `FOTO`, `MAX_FOTO` | `ontvangst/ontvangst.mjs:155`, `ontvangst/ontvangst.mjs:118`, `ontvangst/ontvangst.mjs:23`, `ontvangst/ontvangst.mjs:24` |
| `binnenKnop`, `fotoVan` | `ontvangst/scherm.js:31`, `ontvangst/scherm.js:11` |
