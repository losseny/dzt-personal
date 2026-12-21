# PDO-17 De geschiedenis van een apparaat

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per apparaat zien wat er vroeger stond, wie het veranderde en wanneer; ook wat Neryx bijwerkte.
- **Stand in v1:** de route is aan (`werk/projectdoc.mjs:230-233`); het blok Geschiedenis in het formulier staat er alleen als de plekken aan staan (`werk/scherm.js:3162`), dus achter de vlag `projectdoc.punten` (begint uit, `migraties/1420-projectdoc-punten.sql:37-39`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken` of de partner van het project (`werk/projectdoc.mjs:231`, `server.mjs:343`).
- **Schermen:** Werk, formulier `docBlad`, inklapblok Geschiedenis dat pas bij openen laadt (`werk/scherm.js:2547-2560`, `werk/scherm.js:3162`).
- **Routes, functie of taak:** `GET /api/projectdocrij/:id/geschiedenis` (`werk/projectdoc.mjs:230`).
- **Regels:** de laatste 100 rijen uit `projectdoc_versie` met de naam van wie of "Neryx" bij bron `neryx` (`werk/projectdoc.mjs:183-184`). Login en wachtwoord staan er nooit in (`werk/projectdoc.mjs:143`).
- **Gegevens:** leest `projectdoc_versie`, `gebruiker`.
- **Toets:** `werk/toets-projectdoc.mjs:594-596`, `werk/toets-projectdoc.mjs:649`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `geschiedenis`, `geschiedenisBlok` | `werk/projectdoc.mjs:183`, `werk/scherm.js:2547` |
