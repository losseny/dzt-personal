# ASS-47 Een beslisboom openen en aflopen

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een collega opent een beslisboom en loopt hem af: de vraag, de knoppen en Opnieuw, tot een advies. Ook een boom die nog in de schaduw staat, zodat het team hem kan nalopen.
- **Stand in v1:** achter de instelling `vraagdzt` (ASS-40). `[gecontroleerd]`.
- **Wie:** wie Vraag DZT mag (`vraagdzt/vraag.mjs:192`).
- **Schermen:** het zoekvenster (`speler`, `dzt-schil.js:1158-1165`) met de boom die al in het antwoord van ASS-41 zit; het ticketscherm van Werk in de kaart Wat we al weten (`boomSpeler`, `werk/scherm.js:1276-1283`, `werk/scherm.js:1297-1303`).
- **Routes, functie of taak:** `GET /api/vraagdztboom?id=` (`vraagdzt/vraag.mjs:191-199`).
- **Regels:** `id` van 32 hex-tekens (`vraagdzt/vraag.mjs:194`); alleen artikelen van soort Beslisboom (`vraagdzt/vraag.mjs:195`); de boom wordt gekeurd en bij een fout komt `fout` mee in plaats van de boom (`vraagdzt/vraag.mjs:197-198`); lukt het openen niet, dan verwijst het ticketscherm naar het zoekvenster (`werk/scherm.js:1302-1303`).
- **Gegevens:** leest `kennis_item`.
- **Toets:** `vraagdzt/toets.mjs:109-112` (een aangezette boom komt met knopen in het antwoord); geen aparte toets gevonden voor `GET /api/vraagdztboom`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/vraagdztboom'` | `vraagdzt/vraag.mjs:191` |
| `speler`, `boomSpeler` | `dzt-schil.js:1158`, `werk/scherm.js:1276` |
