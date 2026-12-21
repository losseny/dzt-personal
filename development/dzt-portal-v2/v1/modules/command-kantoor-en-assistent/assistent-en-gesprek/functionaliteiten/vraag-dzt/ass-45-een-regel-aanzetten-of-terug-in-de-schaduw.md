# ASS-45 Een regel aanzetten of terug in de schaduw

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar of de techlead zet een Snelantwoord of Beslisboom aan voor het team, of terug in de schaduw. Een regel in de schaduw vuurt niet als antwoord maar telt wel mee.
- **Stand in v1:** aan. De tien beslisbomen en het ene snelantwoord uit de migratie beginnen in de schaduw met status Ongetest (`migraties/1344-vraagdzt.sql:10`, `migraties/1344-vraagdzt.sql:30`, `migraties/1344-vraagdzt.sql:38-197`). `[gecontroleerd]`.
- **Wie:** de eigenaar of de techlead, nooit het agent-account (`vraagdzt/vraag.mjs:58-61`, `vraagdzt/vraag.mjs:179`).
- **Schermen:** het zoekvenster: bij een regel in de schaduw de knop "Klopt: zet aan voor het team" (`dzt-schil.js:1175-1178`). Terug in de schaduw heeft geen knop in de gelezen schermen.
- **Routes, functie of taak:** `POST /api/vraagdztregel` (`vraagdzt/vraag.mjs:178-189`).
- **Regels:** `id` van 32 hex-tekens en `aan` als boolean; een onbekend veld is 400 (`vraagdzt/vraag.mjs:180-182`); alleen voor de soorten Snelantwoord en Beslisboom (`vraagdzt/vraag.mjs:183`); een beslisboom die niet door de keuring komt kan niet aan (`vraagdzt/vraag.mjs:185`). Audit `vraagdzt.regel.aan` of `vraagdzt.regel.schaduw` met alleen het id (`vraagdzt/vraag.mjs:187`). Wordt de tekst of soort van een regel in Learning gewijzigd, dan gaat hij terug in de schaduw (`learning/kennis.mjs:233`).
- **Gegevens:** schrijft `kennis_item.regel_aan`; schrijft `audit_event`.
- **Toets:** `vraagdzt/toets.mjs:97-112`, `vraagdzt/toets.mjs:150` (een gewijzigde regel gaat terug in de schaduw), `vraagdzt/toets.mjs:156` (in de audit alleen ids).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/vraagdztregel'` | `vraagdzt/vraag.mjs:178` |
| De zaairegels | `migraties/1344-vraagdzt.sql:38` |
