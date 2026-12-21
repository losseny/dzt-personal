# ASS-46 Een beslisboom keuren

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een beslisboom staat als tekst in een kennisartikel: vragen (`? id: tekst`), knoppen (`- tekst -> id`) en adviezen (`! id: tekst`); andere regels zijn uitleg. De keuring maakt er een boom van of geeft een zin die de schrijver begrijpt.
- **Stand in v1:** aan; gebruikt bij het bewaren van een artikel in Learning en bij het tonen en aanzetten in Vraag DZT (`learning/kennis.mjs:209`, `vraagdzt/vraag.mjs:108`, `vraagdzt/vraag.mjs:185`, `vraagdzt/vraag.mjs:197`). `[gecontroleerd]`.
- **Wie:** geen eigen recht; volgt de route die hem gebruikt.
- **Schermen:** geen eigen scherm.
- **Routes, functie of taak:** `keurBoom` (`vraagdzt/boom.mjs:17-60`).
- **Regels:** een knoop-id is 1 tot 30 tekens uit a-z, 0-9, `_` of `-` (`vraagdzt/boom.mjs:13`); een knop tot 80 tekens (`vraagdzt/boom.mjs:14`); hooguit 60 knopen (`vraagdzt/boom.mjs:12`, `vraagdzt/boom.mjs:36`); geen dubbele knoop, geen knop zonder vraag, geen knop bij een advies (`vraagdzt/boom.mjs:26`, `vraagdzt/boom.mjs:30-31`); minstens één vraag, de eerste vraag is het begin (`vraagdzt/boom.mjs:37-38`); tekst per knoop tot 1500 tekens; een vraag heeft 2 tot 6 knoppen; elke knop wijst naar een bestaande knoop (`vraagdzt/boom.mjs:39-44`); geen rondje en elke knoop bereikbaar vanaf het begin (`vraagdzt/boom.mjs:45-58`).
- **Gegevens:** geen.
- **Toets:** `vraagdzt/toets.mjs:12` (de keuring, ook van de zaaibomen), `vraagdzt/toets.mjs:150` (een kapotte boom kan niet bewaard worden).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurBoom`, `KNOOP`, `KNOP`, `MAX_KNOPEN` | `vraagdzt/boom.mjs:17`, `vraagdzt/boom.mjs:13`, `vraagdzt/boom.mjs:14`, `vraagdzt/boom.mjs:12` |
