# VRL-05 Vrije uren aanvragen

**Module:** [Verlof](../verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de medewerker vraagt een aantal uren vrij op één dag, gewoon van zijn verlof of van zijn saldo overuren.
- **Stand in v1:** flag `verlof` (true) voor de eigenaar; voor het team achter `verlof.team` (false).
- **Wie:** iedereen voor wie Verlof aan staat, met een actieve HR-map, of de eigenaar (`verlof/routes.mjs:200`). Contracturen zijn hier niet nodig (`verlof/routes.mjs:109-113`).
- **Schermen:** Uren-app › Verlof, knop "Vrije uren" (`urenapp/urenapp.js:1597`), venster met Dag, Uren en het vinkje "Van mijn overuren" (`urenapp/urenapp.js:1554`). Het vinkje staat uitgeschakeld als het saldo nul of minder is (`urenapp/urenapp.js:1551`).
- **Routes, functie of taak:** `POST /api/verlof` met `soort: 'vrij'` (`verlof/routes.mjs:197-218`); keuring in `keurAanvraag` (`verlof/routes.mjs:109-113`).
- **Regels:** geen `tot` en geen `deel` (`verlof/routes.mjs:110`). `duur_min` is een geheel aantal kwartieren, minstens 15 en hooguit 1440 (`verlof/routes.mjs:99`, `verlof/routes.mjs:111`). `van_saldo` is ja of nee (`verlof/routes.mjs:112-113`). Van het saldo: de duur mag niet hoger zijn dan het goedgekeurde saldo op dat moment, anders 400 (`verlof/routes.mjs:209-211`); bij goedkeuren wordt het opnieuw gekeurd (VRL-08). Het scherm rekent uren om naar kwartieren (`urenapp/urenapp.js:1560`) en staat standaard op 1 uur, hooguit 24 (`urenapp/urenapp.js:1550`). De algemene regels voor `van`, notitie, audit en belletje gelden zoals bij vakantie (VRL-04).
- **Gegevens:** schrijft `verlof`, `audit_event`, `inbox`; leest `verlof` (saldo), `hr_medewerker`.
- **Toets:** `verlof/toets.mjs:48` (kwartieren); `verlof/toets.mjs:107` (nog geen saldo); `verlof/toets.mjs:109` (zonder HR-map); `verlof/toets.mjs:131-134` (van het saldo met saldo).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurAanvraag` (tak `vrij`), `saldoVan` | `verlof/routes.mjs:109`, `verlof/routes.mjs:57` |
| Saldocontrole bij aanvragen | `verlof/routes.mjs:209` |
| `vAanvraag` (tak `vrij`) | `urenapp/urenapp.js:1554` |
| CHECK op vrij | `migraties/1550-verlof.sql:36` |
