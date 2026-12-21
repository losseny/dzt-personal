# FAC-15 De PDF en het voorbeeld van een concept

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** van een uitgegeven factuur de bewaarde PDF openen; van een concept een voorbeeld-PDF met het watermerk CONCEPT en zonder nummer, die niet wordt bewaard.
- **Stand in v1:** aan (`facturen.mjs:552`, `facturen.mjs:207-222`). `[gecontroleerd]`.
- **Wie:** `factuur.lezen` (`facturen.mjs:209`).
- **Schermen:** knop PDF of Voorbeeld-PDF op de factuur, in een nieuw tabblad (`sales/schermen.js:1951`).
- **Routes, functie of taak:** `GET /api/facturen/:id/pdf` (`facturen.mjs:552`) met `conceptPdf` (`facturen.mjs:208`). De server stuurt het bestand inline, zonder cache (`server.mjs:1640-1643`).
- **Regels:**
  - Heeft de factuur een opgeslagen PDF, dan komt die terug als `factuur-<nummer>.pdf` (`facturen.mjs:212`, `facturen.mjs:141`).
  - Zonder PDF alleen voor een concept, anders 409 "geen PDF" (`facturen.mjs:213`). Een geannuleerd concept heeft geen PDF en geeft dus 409.
  - Het voorbeeld: datum vandaag, vervaldatum zoals bij uitgifte, de klant met zijn gewone naam (niet de juridische naam), de weergaveregels en de taal van de klant; bestandsnaam `concept-<id>.pdf` (`facturen.mjs:214-221`).
- **Gegevens:** leest `factuur`, `factuur_regel`, `klant`, `instelling`.
- **Toets:** `toets.mjs:636-637` (watermerk, geen nummer); `toets.mjs:888-891` (een echte PDF met Chrome).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `conceptPdf` | `facturen.mjs:208` |
| Bestand naar de browser | `server.mjs:1640` |
