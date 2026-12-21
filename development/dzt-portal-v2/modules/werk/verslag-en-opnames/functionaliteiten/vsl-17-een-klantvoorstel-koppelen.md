# VSL-17 Een klantvoorstel koppelen

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** was het model niet zeker genoeg over de klant (onder de drempel), dan toont de notitie "Misschien over <klant>" met een knop Koppel aan <klant>. De klik zet die klant op de notitie.
- **Stand in v1:** aan; geen flag. `[gecontroleerd]`.
- **Wie:** alleen de maker van de notitie (`stemnotitie/routes.mjs:164-166`).
- **Schermen:** Command, de notitie in Notities: een kaart met de knop Koppel aan <klant> (`app.js:2116-2117`).
- **Routes, functie of taak:** `POST /api/notities/:id/stem` met `actie` `koppelen` (`stemnotitie/routes.mjs:168-174`).
- **Regels:** alleen bij status `gepubliceerd` met een voorstel, anders 400 "geen voorstel" (`stemnotitie/routes.mjs:169`). De klant wordt alleen gezet als de notitie nog geen klant heeft; anders 409 en het voorstel blijft staan (`stemnotitie/routes.mjs:170-172`). Met de klant wordt ook `vragen_op` gezet (`stemnotitie/routes.mjs:171`). Daarna is het voorstel leeg (`stemnotitie/routes.mjs:173`). Audit `stem.koppelen` (`stemnotitie/routes.mjs:184`).
- **Gegevens:** schrijft `notitie.klant_id`, `notitie.vragen_op`, `stem_notitie.voorstel_klant_id`, `audit_event`.
- **Toets:** geen toets gevonden (het woord `koppelen` komt in `stemnotitie/toets.mjs` niet voor).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Actie `koppelen` | `stemnotitie/routes.mjs:168-174` |
| Knop in de kaart | `app.js:2116-2117` |
