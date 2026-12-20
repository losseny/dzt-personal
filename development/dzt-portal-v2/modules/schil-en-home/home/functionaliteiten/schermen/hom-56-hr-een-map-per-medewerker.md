# HOM-56 HR: een map per medewerker

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De eigenaar ziet een map per medewerker, maakt een map, wijzigt de gegevens, voegt items en bestanden toe, wijzigt ze, zet ze op klaar, haalt ze weg en zet ze terug. De inhoud is hier niet overgenomen.
- **Stand in v1:** aan (`portaal/portaal.js:2616-2755`). `[gecontroleerd]`.
- **Wie:** Wie `ik.command` heeft (`portaal/portaal.js:2795`, `portaal/portaal.js:2798`); het commentaar zegt dat een ander van de route 404 krijgt (`portaal/portaal.js:2519`).
- **Schermen:** `/#hr` en `/#hr/<id>`.
- **Routes, functie of taak:** Geen eigen route. `GET /api/hr`, `POST /api/hr`, `GET /api/hr/:id` (met `?weg=1`), `PUT /api/hr/:id`, `POST /api/hr/:id/item`, `PUT /api/hritem/:id`, `GET /api/hritem/:id/bestand` (`portaal/portaal.js:2618`, `portaal/portaal.js:2629`, `portaal/portaal.js:2654`, `portaal/portaal.js:2673`, `portaal/portaal.js:2699-2700`, `portaal/portaal.js:2706`, `portaal/portaal.js:2721`).
- **Regels:** Weghalen vraagt een bevestiging en is terug te zetten (`portaal/portaal.js:2723`, `portaal/portaal.js:2726`). Weggehaalde items zijn alleen zichtbaar met het vinkje Toon weggehaald (`portaal/portaal.js:2751`). De gekozen map wordt in `sessionStorage` onthouden onder `hr-map` (`portaal/portaal.js:2650`). De paden van HR staan niet in de lijst voor offline (`portaal/portaal.js:12-13`).
- **Gegevens:** Leest en schrijft via de module HR.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]` voor de genoemde regels; van de regels 2593-2715 zijn alleen de aanroepen van routes en het commentaar gelezen. De routes zelf zijn niet gelezen; zij horen bij een andere module (zie [koppelingen](../../koppelingen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `hrScherm`, `hrMap`, `hrCijfers`, `hrVenster` | `portaal/portaal.js:2616`, `portaal/portaal.js:2649`, `portaal/portaal.js:2526`, `portaal/portaal.js:2602` |
