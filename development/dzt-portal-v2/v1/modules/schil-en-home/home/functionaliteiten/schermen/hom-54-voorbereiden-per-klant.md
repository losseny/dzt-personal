# HOM-54 Voorbereiden per klant

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Vlak voor een meeting: wat er bij de klant loopt en per notitie de vragen om in te vullen.
- **Stand in v1:** aan (`portaal/portaal.js:2412-2422`). `[gecontroleerd]`.
- **Wie:** Wie `ik.command` heeft (`portaal/portaal.js:2794`).
- **Schermen:** `/#voorbereiden/<klant>`.
- **Routes, functie of taak:** Geen eigen route. `GET /api/voorbereiden/:id`, `GET /api/klantbriefing/:id` (`portaal/portaal.js:2414`).
- **Regels:** Lukt de briefing niet, dan ontbreekt alleen dat blok (`portaal/portaal.js:2414`, `portaal/portaal.js:2417`). Hooguit zes tickets in het blok (`portaal/portaal.js:2418`). De vragen gebruiken hetzelfde blok als in een notitie (`portaal/portaal.js:2420`).
- **Gegevens:** Leest via de modules Notities en Klanten.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`. De routes zelf zijn niet gelezen; zij horen bij een andere module (zie [koppelingen](../../koppelingen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `voorbereidenScherm` | `portaal/portaal.js:2412` |
