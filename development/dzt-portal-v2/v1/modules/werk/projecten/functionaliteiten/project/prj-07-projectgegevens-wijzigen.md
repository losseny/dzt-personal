# PRJ-07 Projectgegevens wijzigen (leider, uitvoerder, data, on hold, alias, Drive-map)

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de leider (PM), de uitvoerder, de streefdatum (oplevering), de uitvoerdatum, on hold met een reden, aliassen voor de mailkoppeling en de documentatiemap in Drive zetten of wissen.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:175`).
- **Wie:** `werk.gebruiken` (`werk/projecten.mjs:497`). Via Claude met de tool `project_bijwerken` (`urenmcp/mcp.mjs:731`).
- **Schermen:** Werk, projectpagina, de standchip in de kop opent het blad met stand, leider, uitvoerder, uitvoering, oplevering, alias en Drive-map (`projectBlad`, `werk/scherm.js:2050-2086`); de knop PM toevoegen of Wijzig op de kaart en bij het veld (`pmBlad`, `werk/scherm.js:1996-2005`, `werk/scherm.js:2198`).
- **Routes, functie of taak:** `PUT /api/werkprojecten/:id` (`werk/projecten.mjs:496-529`).
- **Regels:**
  - `row_version` moet kloppen (`werk/projecten.mjs:498`, `werk/projecten.mjs:259-264`); niet op een afgerond project (`werk/projecten.mjs:499`).
  - Leider: null of iemand uit `leidersVan` (`werk/projecten.mjs:501-504`). Uitvoerder: null of iemand uit `TEAM` (`werk/projecten.mjs:506-509`, `werk/kern.mjs:459-460`).
  - Streefdatum en uitvoerdatum: een datum of null (`werk/projecten.mjs:510-512`). Een met de hand gezette uitvoerdatum wordt door de regel uit de agenda niet overschreven (`werk/projecten.mjs:511`; zie PRJ-39).
  - On hold: een boolean; de reden 1 tot 500 tekens; weer actief haalt de reden weg (`werk/projecten.mjs:513-517`).
  - Drive-map: een id van 10 tot 100 tekens; het scherm haalt het id uit een link (`werk/projecten.mjs:518`, `werk/scherm.js:2046-2049`).
  - Alias: hooguit 10, elk 3 tot 40 tekens van een vast tekenpatroon, ontdubbeld (`werk/projecten.mjs:31`, `werk/projecten.mjs:520-523`).
  - Niets te wijzigen geeft 400 (`werk/projecten.mjs:525`). Audit `project.werk_gewijzigd` met de velden (`werk/projecten.mjs:527`).
- **Gegevens:** schrijft `project`, `audit_event`; leest `gebruiker`, `rol_permissie`.
- **Toets:** `werk/toets.mjs:443`; `werk/toets-projectauto.mjs:97` (met de hand).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/werkprojecten/:id'`, `ALIAS` | `werk/projecten.mjs:496`, `werk/projecten.mjs:31` |
| `projectBlad`, `pmBlad`, `driveMapId` | `werk/scherm.js:2050`, `werk/scherm.js:1996`, `werk/scherm.js:2046` |
