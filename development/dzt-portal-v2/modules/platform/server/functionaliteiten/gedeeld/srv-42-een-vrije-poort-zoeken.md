# SRV-42 Een vrije poort zoeken

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een hulpfunctie die een vrije TCP-poort op `127.0.0.1` teruggeeft, voor tijdelijke databaseclusters in toetsen en de herstelproef.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `vrijePoort()` (`hulp.mjs:63-67`). Gebruikt in `herstelproef.mjs`, `werk/toets-projectdoc.mjs` en `werk/engineering.mjs` (zoeken op de naam).
- **Regels:** opent een server op poort 0, leest de toegewezen poort en sluit hem weer (`hulp.mjs:66`).
- **Gegevens:** geen.
- **Toets:** geen eigen toets.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `vrijePoort` | `hulp.mjs:64` |
