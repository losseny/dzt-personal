# RGL-08 Signaal: factureren na een getekende pakbon

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een getekende pakbon van de laatste 60 dagen wordt een signaal Factureren op Open met een link naar de pakbon. Het signaal blijft tot de eigenaar het wegveegt (Klaar). Er wordt niets gefactureerd.
- **Stand in v1:** aan; regel `pakbon-getekend`, alleen voorstel (`regels/werkstromen.json:51-57`). `[gecontroleerd]`.
- **Wie:** het systeem; het signaal is voor de eigenaar.
- **Schermen:** Open, groep Signalen; de link is een volledig adres `https://portal.dztechnologies.dev/pakbon#<project_id>` en opent in een nieuw venster (`regels/kern.mjs:90`, `app.js:7747`).
- **Routes, functie of taak:** trigger `pakbon_getekend` (`regels/kern.mjs:87-92`); bron `leesPakbonnen` (`regels/routes.mjs:41-42`).
- **Regels:**
  - De bron leest pakbonnen met `getekend_document_id` en `getekend_op` binnen 60 dagen (`regels/routes.mjs:42`). Daarna valt de rij vanzelf dicht (RGL-02).
  - Nooit een melding: de klantnaam staat in de titel (`regels/kern.mjs:85`, `regels/kern.mjs:88`). Sleutel `pakbon:<id>`.
  - De link op het portaal mag sinds migratie 1640 in `regel_treffer` (`migraties/1640-regel-link-https.sql:5-7`).
- **Gegevens:** leest `pakbon`, `project`, `klant`.
- **Toets:** `regels/toets.mjs:48-51`, `regels/toets.mjs:147`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `TRIGGERS.pakbon_getekend`, `leesPakbonnen` | `regels/kern.mjs:87`, `regels/routes.mjs:41` |
