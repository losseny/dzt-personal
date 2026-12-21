# PRV-11 Verbouwing: stappen beheren

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een stap (kolom) toevoegen, hernoemen, een plaats naar links of rechts schuiven of weghalen als hij leeg is.
- **Stand in v1:** achter de flag `cc.verbouwing` (false, `migraties/602-verbouwing.sql:61`).
- **Wie:** de eigenaar.
- **Schermen:** Command `#verbouwing`: knoppen per kolom voor links, rechts, hernoemen en weghalen (`app.js:9332-9335`) en + Stap in
  de kop (`app.js:9350`).
- **Routes, functie of taak:** `POST /api/verbouwing` met `{ stap }` (`verbouwing/routes.mjs:106-111`), `{ stapWijzig }`
  (`verbouwing/routes.mjs:112-132`) of `{ stapWeg }` (`verbouwing/routes.mjs:133-142`).
- **Regels:**
  - Naam 1 tot 80 tekens (`verbouwing/routes.mjs:107`, `verbouwing/routes.mjs:117`); een nieuwe stap komt achteraan (`verbouwing/routes.mjs:108-109`).
  - Wijzigen vraagt id en `row_version`; verouderd = 409 (`verbouwing/routes.mjs:113-115`).
  - Schuiven met `richting` -1 of 1; alleen stappen waarvan de volgorde echt verandert krijgen een nieuwe versie (`verbouwing/routes.mjs:120-129`).
  - Weghalen alleen als er geen kaarten in staan, anders 409 (`verbouwing/routes.mjs:138-139`); de database weigert het ook
    (`migraties/602-verbouwing.sql:32`). `row_version` is bij weghalen niet verplicht (`verbouwing/routes.mjs:134-137`).
  - Het scherm toont de knop Weghalen alleen bij een lege stap en vraagt bevestiging (`app.js:9335`).
- **Gegevens:** schrijft `personal_verbouwing.stap`; leest `personal_verbouwing.taak`.
- **Toets:** `verbouwing/toets.mjs:76`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `case 'stap'`, `'stapWijzig'`, `'stapWeg'` | `verbouwing/routes.mjs:106`, `112`, `133` |
| `stapVan` | `verbouwing/routes.mjs:50` |
