# PRJ-01 Het projectenbord lezen

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een bord met per project een kaart in een van vijf kolommen (Nog geen plan, Voorbereiding, Uitvoering, Test en oplevering, Klaar voor service). Op de kaart staan klant, leider, de huidige fase met een fasebalk, de standregel (kleur en zin), de streefdatum, taken klaar van totaal, taken over de datum, blokkades, de stand en de geboekte uren. Vier filters: Lopend, Mijn, On hold en Afgerond. Uitzoomen toont kleine kaarten.
- **Stand in v1:** aan achter de vlag `werk` (beginwaarde false, `migraties/1020-werk.sql:135`); de route geeft 404 als de vlag uit staat (`werk/projecten.mjs:175`).
- **Wie:** `werk.gebruiken`, nooit de agent (`werk/projecten.mjs:175`). Een partner ziet alleen de projecten waaraan hij gekoppeld is, zonder uren en zonder standregel (`werk/projecten.mjs:277-279`, `werk/projecten.mjs:296`, `werk/projecten.mjs:320`, `werk/projecten.mjs:325`).
- **Schermen:** Werk, `#projecten`, functie `projecten` (`werk/scherm.js:1939-1985`); het startscherm op `projecten.dztechnologies.dev` voor wie `werk.gebruiken` heeft (`werk/scherm.js:273`, `werk/scherm.js:4994`). De keuze Uitzoomen staat per toestel in `localStorage` onder `werk.bordKlein` (`werk/scherm.js:1981`). Het portaal leest dezelfde route voor zijn eigen blokken (`portaal/portaal.js:238`, `portaal/portaal.js:266`; zie [koppelingen](../../koppelingen.md)).
- **Routes, functie of taak:** `GET /api/werkprojecten` (`werk/projecten.mjs:276-333`), het deel `projecten` en `kolommen`.
- **Regels:**
  - Een project staat op het bord als het een leider, een fase of een open projecttaak heeft (`IN_PORTAAL`, `werk/projecten.mjs:39-40`).
  - Het filter is `lopend` (standaard), `mijn`, `wacht` of `afgerond`; iets anders geeft 400 (`werk/projecten.mjs:286-287`). Mijn = leider, een open ticket op je naam of een open projecttaak op je naam (`werk/projecten.mjs:290-292`).
  - Hooguit 200 projecten, nieuwste id eerst (`werk/projecten.mjs:297`).
  - De kolom volgt de naam van de huidige fase (`kolomVan`, `werk/kern.mjs:208-213`).
  - Volgorde: rood, oranje, groen van de standregel, dan blokkades, dagen tot de uitvoering, streefdatum en naam (`werk/projecten.mjs:325-328`).
  - Per project de telling van de taken (totaal, klaar, over de datum, wie) en de som van `uur.duur_min` (`werk/projecten.mjs:301-304`, `werk/projecten.mjs:316-323`).
- **Gegevens:** leest `project`, `klant`, `gebruiker`, `projectfase`, `werkitem` (tickets), `projectstap`, `projectstap_relatie`, `uur`; via `standenVan` ook `project_auto` en `licentie` (`werk/projectauto.mjs:239-246`).
- **Toets:** `werk/toets.mjs:443` (blok projecten P2); `werk/toets-projectauto.mjs:78` (rood bovenaan); `werk/toets-partner.mjs` (partner).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/werkprojecten'`, `IN_PORTAAL`, `inhoud`, `stand` | `werk/projecten.mjs:276`, `werk/projecten.mjs:39`, `werk/projecten.mjs:52`, `werk/projecten.mjs:64` |
| `projecten()`, `kaartP`, `faseBalk` | `werk/scherm.js:1939`, `werk/scherm.js:1953`, `werk/scherm.js:1839` |
| `kolomVan`, `KOLOMMEN` | `werk/kern.mjs:208-213` |
