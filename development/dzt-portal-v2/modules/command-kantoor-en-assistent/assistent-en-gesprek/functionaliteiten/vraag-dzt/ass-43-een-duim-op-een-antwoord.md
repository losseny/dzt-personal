# ASS-43 Een duim op een antwoord

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie een vraag stelde, geeft een duim omhoog of omlaag met eventueel een reden: op een antwoord van Vraag DZT, van Troubleshoot op een ticket of van Vraag de kennisbank. Zo wordt gemeten of de assistent helpt.
- **Stand in v1:** aan; voor de soort `vraag` achter de instelling `vraagdzt` (`vraagdzt/vraag.mjs:155`). `[gecontroleerd]`.
- **Wie:** alleen wie de vraag stelde; een ander krijgt 404 (`vraagdzt/vraag.mjs:24-28`, `vraagdzt/vraag.mjs:156-157`).
- **Schermen:** het zoekvenster, bij een Vraag DZT-antwoord met kaarten of regels en bij het antwoord van de assistent (`dzt-schil.js:1151-1156`, `dzt-schil.js:1189`, `dzt-schil.js:1192`); het ticketscherm van Werk bij Troubleshoot (`werk/scherm.js:1269-1274`, `werk/scherm.js:1340`).
- **Routes, functie of taak:** `POST /api/vraagdztduim` (`vraagdzt/vraag.mjs:149-159`).
- **Regels:** `soort` is `vraag`, `troubleshoot` of `kennis`; `duim` is 1 of -1; `reden` hooguit 300 tekens; een onbekend veld is 400 (`vraagdzt/vraag.mjs:150-154`). Per soort een vaste query (`vraagdzt/vraag.mjs:23-28`). Een duim kan opnieuw gezet worden: de query overschrijft (`vraagdzt/vraag.mjs:25-27`).
- **Gegevens:** schrijft `vraagdzt_vraag`, `werk_troubleshoot` of `kennis_vraag` (kolommen `duim` en `duim_reden`, `migraties/1344-vraagdzt.sql:23-24`, `migraties/1344-vraagdzt.sql:31-32`).
- **Toets:** `vraagdzt/toets.mjs:133` (alleen op je eigen vraag).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/vraagdztduim'`, `DUIM_SQL` | `vraagdzt/vraag.mjs:149`, `vraagdzt/vraag.mjs:24` |
