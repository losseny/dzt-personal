# FAC-13 Een concept annuleren met een reden

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een conceptfactuur annuleren met een reden uit een vaste lijst; de uren, ritten, bonnen en termijnen erop komen weer vrij. Het concept blijft bewaard als geannuleerd.
- **Stand in v1:** aan (`facturen.mjs:481-495`). `[gecontroleerd]`.
- **Wie:** `factuur.schrijven` (`facturen.mjs:483`).
- **Schermen:** knop Annuleren op een concept met het venster Concept annuleren (`sales/schermen.js:1956`, `sales/schermen.js:2009-2023`); knop Annuleer bij Lijkt dubbel in het overzicht, met bevestiging, reden `dubbel` en de waarschuwing als toelichting (`sales/schermen.js:1408-1416`, `sales/schermen.js:1435`). De reden staat op de factuur en in het overzicht (`sales/schermen.js:1980`, `sales/schermen.js:1343`).
- **Routes, functie of taak:** `POST /api/facturen/:id/annuleer` (`facturen.mjs:482`); de lijst `ANNULEER_REDENEN` (`facturen.mjs:25-26`).
- **Regels:**
  - De reden is een van `dubbel`, `niet_van_ons`, `harvest`, `bedrag`, `opnieuw`, `anders` (`facturen.mjs:25-26`, `facturen.mjs:484`, `migraties/1339-factuur-annuleer-reden.sql:6`).
  - Toelichting hooguit 200 tekens; bij `anders` verplicht (`facturen.mjs:485-487`).
  - Alleen een concept; een uitgegeven factuur crediteer je (409) (`facturen.mjs:490`).
  - Alle regels krijgen `vrij = true`, waardoor de reserveringen vervallen (`facturen.mjs:491`, `migraties/011-facturen.sql:63`).
  - Status `geannuleerd` met reden en toelichting; daarna ligt de factuur vast (`facturen.mjs:492`, `migraties/011-facturen.sql:78-82`).
  - Audit `factuur.geannuleerd` met alleen de code, nooit de toelichting (`facturen.mjs:493`).
- **Gegevens:** schrijft `factuur`, `factuur_regel`.
- **Toets:** `toets.mjs:597`, `toets.mjs:703-704`, `toets.mjs:866` (annuleren geeft Care-termijnen en meerwerk vrij).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/facturen/:id/annuleer'` | `facturen.mjs:482` |
| `annuleerVenster`, `fxAnnuleer` | `sales/schermen.js:2009`, `sales/schermen.js:1408` |
| De lijst in het scherm (moet gelijk blijven) | `sales/schermen.js:2006-2007` |
