# MLK-51 Werk project bij (projectvoorstel) in de facade

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op een gekoppeld gesprek vraagt de eigenaar een voorstel voor een regel in het projectlog; pas zijn Ja schrijft de regel. De logica staat in `mail/projectvoorstel.mjs` (module mail-naar-werk).
- **Stand in v1:** aan voor de routes (`mail/routes.mjs:701-711`). `[gecontroleerd]` voor de facade.
- **Wie:** alleen de eigenaar; anders 404 (`mail/routes.mjs:702`, `mail/routes.mjs:707`).
- **Schermen:** het losse venster, Werk project bij en de voorstelkaart (`mailclient/scherm.js:124-143`); de open voorstellen komen mee in het gesprek (`mail/routes.mjs:699`).
- **Routes, functie of taak:** `POST /api/v1/threads/:id/projectvoorstel` (`mail/routes.mjs:701-705`); `POST /api/v1/threads/:id/projectvoorstel/beslis` met `{ id, ja, tekst? }` (`mail/routes.mjs:706-711`).
- **Regels:** `id` is een uuid en `ja` een boolean, anders 400 (`mail/routes.mjs:708`). Beslissen in een transactie (`mail/routes.mjs:709`). Een fout met een status wordt die status met de code (`mail/routes.mjs:704`, `mail/routes.mjs:710`).
- **Gegevens:** via `projectvoorstel.mjs` (niet gelezen).
- **Toets:** `mail/toets.mjs:3692` en volgende regels met `projectvoorstel`.
- **Zekerheid:** `[gecontroleerd]` voor de facade.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De projectvoorstelroutes | `mail/routes.mjs:701` |
