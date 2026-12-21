# GEH-04 Een geheim verwijderen

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** code op de server haalt het bestand van een geheim weg.
- **Stand in v1:** aan.
- **Wie:** geen recht in de code; binnen de repo roept buiten `geheimen.mjs` alleen `agenda.mjs` dit aan bij ontkoppelen (`agenda.mjs:135`, module vandaag-en-dag).
- **Schermen:** geen scherm in deze module.
- **Routes, functie of taak:** `verwijderGeheim(n)` (`geheimen.mjs:82-88`).
- **Regels:** De waarde in het geheugen gaat eerst weg (`geheimen.mjs:84`). Bestaat het bestand niet: `{ verwijderd: false }` (`geheimen.mjs:85`). Anders wordt het bestand gewist: `{ verwijderd: true }` (`geheimen.mjs:86-87`). Het commentaar zegt: alleen op uitdrukkelijk verzoek en nergens automatisch (`geheimen.mjs:81`).
- **Gegevens:** Bestanden `uren-<naam>.dpapi` in de map `ketting\geheimen` onder `%LOCALAPPDATA%` (`geheimen.mjs:15`, `geheimen.mjs:18-20`); geen tabel.
- **Toets:** de zelftoets `node geheimen.mjs --toets` (`geheimen.mjs:90-108`); die staat niet in `package.json` en dus niet in de keten.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `verwijderGeheim` | `geheimen.mjs:82` |
