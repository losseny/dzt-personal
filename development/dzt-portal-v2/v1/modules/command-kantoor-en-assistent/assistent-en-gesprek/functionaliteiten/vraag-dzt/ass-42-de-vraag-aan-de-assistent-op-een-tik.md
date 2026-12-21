# ASS-42 De vraag aan de assistent op een tik

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** onder de antwoorden van Vraag DZT staat de knop "Vraag het de assistent". Pas op die tik gaat de vraag naar een taalmodel, via Vraag de kennisbank, met alleen de gevonden kennisartikelen en met het privacyfilter aan.
- **Stand in v1:** achter de instelling `vraagdzt` (ASS-40). `[gecontroleerd]`.
- **Wie:** alleen wie de vraag stelde (`vraagdzt/vraag.mjs:133-134`).
- **Schermen:** het zoekvenster (`dzt-schil.js:1183-1191`).
- **Routes, functie of taak:** `POST /api/vraagdzt/:id/ai` (`vraagdzt/vraag.mjs:130-147`), die in het proces `POST /api/learningkennisvraag` aanroept (`vraagdzt/vraag.mjs:142`).
- **Regels:**
  - Een lege body (`vraagdzt/vraag.mjs:132`); één keer per vraag, daarna 409 (`vraagdzt/vraag.mjs:135`); de vraag minstens 4 tekens (`vraagdzt/vraag.mjs:136`).
  - Alleen treffers die geen ticket, project, offerte, kabel of product zijn en een id van 32 hex-tekens hebben; hooguit 8 (`vraagdzt/vraag.mjs:137-138`).
  - Het privacyfilter maskeert de vraag heen en zet het antwoord terug; kan het filter niet gebouwd worden, dan 503 (`vraagdzt/vraag.mjs:139-146`).
  - Het id van de nieuwe kennisvraag is de laatste kennisvraag van deze gebruiker en wordt bij de vraag bewaard (`vraagdzt/vraag.mjs:143-145`).
  - Het antwoord toont de bronnen als links naar `/learning#kennis/<id>` en een duim (`dzt-schil.js:1188-1189`).
- **Gegevens:** leest en schrijft `vraagdzt_vraag` (`ai_vraag_id`); leest `kennis_vraag`.
- **Toets:** `vraagdzt/toets.mjs:123-131` (alleen op een tik, gemaskeerd, één keer, alleen de vrager).
- **Zekerheid:** `[gecontroleerd]`; het model en de daglimiet horen bij Learning.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/vraagdzt/:id/ai'` | `vraagdzt/vraag.mjs:130` |
| `bouwFilter`, `zetTerug` (privacyfilter) | `vraagdzt/vraag.mjs:18` |
