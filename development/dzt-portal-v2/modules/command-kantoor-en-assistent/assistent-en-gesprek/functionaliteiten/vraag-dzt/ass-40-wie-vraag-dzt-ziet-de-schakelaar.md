# ASS-40 Wie Vraag DZT ziet: de schakelaar vraagdzt

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de instelling `vraagdzt` bepaalt of Vraag DZT uit staat, alleen voor de eigenaar is of voor het team. De eigenaar zet hem met een commando op de pc; `GET /api/ik` zegt de app of de knop Vraag DZT getoond wordt.
- **Stand in v1:** de stand begint op `eigenaar` (`migraties/1344-vraagdzt.sql:34`); zonder rij geldt `uit` (`vraagdzt/vraag.mjs:54-56`). De stand op het meetpunt in productie is `[onbekend]`. `[gecontroleerd]` voor de code.
- **Wie:** stand `team`: de kring (geen agent, finance, partner, marketing, klant of kantoorscherm); stand `eigenaar`: alleen de eigenaar (`vraagdzt/vraag.mjs:63-67`, `hulp.mjs:13-14`). Zonder toegang geven alle routes van Vraag DZT 404 (`vraagdzt/vraag.mjs:70`), behalve de duim op Troubleshoot en Vraag de kennisbank (`vraagdzt/vraag.mjs:155`) en de regelroutes (ASS-44, ASS-45).
- **Schermen:** het zoekvenster in de schil toont de knop alleen als `/api/ik` `vraagdzt: true` geeft (`dzt-schil.js:714-717`, `dzt-schil.js:1143-1144`).
- **Routes, functie of taak:** `magVraag` (`vraagdzt/vraag.mjs:63-67`); het veld `vraagdzt` in `GET /api/ik` (`server.mjs:655`); het commando `node vraagdzt/vraag.mjs stand|uit|eigenaar|team` (`vraagdzt/vraag.mjs:235-248`).
- **Regels:** het commando draait met de databaserol van de eigenaar (`vraagdzt/vraag.mjs:237`) en schrijft `{ stand }` in `instelling` (`vraagdzt/vraag.mjs:240-242`); zonder argument toont het de stand en waarschuwt als de vlag `learning.kennis` uit staat (`vraagdzt/vraag.mjs:247`). De routes van Vraag DZT staan in de paden van het portaal (`server.mjs:267`) en in de routes voor de rol stagiair op `app.` (`server.mjs:328`).
- **Gegevens:** leest en schrijft `instelling` (sleutel `vraagdzt`).
- **Toets:** `vraagdzt/toets.mjs:81` en `vraagdzt/toets.mjs:91` (stand eigenaar en stand team).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `magVraag`, `standVan`, `STANDEN` | `vraagdzt/vraag.mjs:63`, `vraagdzt/vraag.mjs:54`, `vraagdzt/vraag.mjs:21` |
| Het commando | `vraagdzt/vraag.mjs:235` |
