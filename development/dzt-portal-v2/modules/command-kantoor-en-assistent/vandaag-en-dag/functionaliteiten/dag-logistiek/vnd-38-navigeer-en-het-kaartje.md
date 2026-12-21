# VND-38 Navigeer en het kaartje van de bestemming

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een knop Navigeer naar de plek van een zakelijke afspraak en een klein kaartje van vier OpenStreetMap-tegels rond de bestemming, geladen via de server.
- **Stand in v1:** aan (`dag/routes.mjs:338-348`, `dag/routes.mjs:973-989`).
- **Wie:** alleen de eigenaar.
- **Schermen:** de onderwegkaart en de autostand (`app.js:7168`, `app.js:7244-7245`); de vertrekmelding (`meldingen/bundel.mjs:163`).
- **Routes, functie of taak:** `GET /api/tegel?z=&x=&y=` (`dag/routes.mjs:973`); `nav` en `kaartVan` (`dag/routes.mjs:340-348`); `navUrl`, `tegelsVan` (`dag/kern.mjs:249`, `dag/kern.mjs:231`).
- **Regels:**
  - Navigeer alleen zakelijk en vóór 18:00, nooit naar het vertrekadres (`dag/routes.mjs:338-340`).
  - Alleen een tegel rond een bestemming die `/api/dag` net gaf, anders 404 (`dag/routes.mjs:341-347`, `dag/routes.mjs:976`).
  - OSM krijgt alleen de tegelnummers; hooguit 64 tegels in het geheugen; alleen PNG (`dag/routes.mjs:969-971`, `dag/routes.mjs:980-986`).
  - Cache op het toestel `private, max-age=86400` (`dag/routes.mjs:988`).
- **Gegevens:** geen.
- **Toets:** `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `GET /api/tegel`, `tegelMag`, `tegels` | `dag/routes.mjs:355`, `dag/routes.mjs:973` |
