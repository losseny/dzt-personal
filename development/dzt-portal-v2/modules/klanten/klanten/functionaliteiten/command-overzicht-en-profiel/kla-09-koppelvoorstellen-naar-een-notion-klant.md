# KLA-09 Koppelvoorstellen naar een Notion-klant

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op een profiel zonder koppeling met een klantpagina uit het CRM (vroeger Notion) staan voorstellen op naam; een admin koppelt met één klik. Een locatie zonder Notion-project krijgt een keuzelijst om te koppelen.
- **Stand in v1:** aan, zonder flag (`klanten/routes.mjs:357`). `[gecontroleerd]`.
- **Wie:** `koppeling.beheer` (`klanten/routes.mjs:43`, `klanten/routes.mjs:357`, `app.js:9070`).
- **Schermen:** Command `#klant/<id>`: de melding Nog niet gekoppeld met knoppen per voorstel (`app.js:8936-8942`) en de keuzelijst per locatie (`app.js:9070-9082`).
- **Routes, functie of taak:** de voorstellen zijn onderdeel van `GET /api/klanten/:id` (`klanten/routes.mjs:357`, `voorstellen` in `klanten/kern.mjs:163-169`); het koppelen zelf gaat via `POST /api/koppelingen` (`app.js:8903-8904`), een route buiten deze module.
- **Regels:** alleen Notion-klanten die nog niet gekoppeld zijn (`klanten/routes.mjs:357`); een voorstel deelt minstens één naamwoord van drie letters of meer, zonder woorden uit een vaste lijst van algemene woorden en plaatsnamen (`klanten/kern.mjs:158-161`); CRM-segment "Klant of partner" eerst, dan het aantal gedeelde woorden, dan op naam, hooguit 8 (`klanten/kern.mjs:164-168`). Een voorstel is geen koppeling (`klanten/kern.mjs:163`).
- **Gegevens:** leest `externe_ref` en de klantgegevens van KLA-10.
- **Toets:** `klanten/toets.mjs:340`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `voorstellen`, `LEEG` | `klanten/kern.mjs:164`, `klanten/kern.mjs:159` |
