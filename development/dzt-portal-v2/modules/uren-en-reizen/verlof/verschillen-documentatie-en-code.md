# Verlof: verschillen tussen documentatie en code

**Module:** [Verlof](verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| Commentaar `verlof/routes.mjs:8`: verlofrecht naar rato van een start in het jaar | Ook naar rato van een eind in het jaar (`verlof/routes.mjs:48-50`); `CLAUDE.md:3858` noemt start of eind wel |
| Commentaar `verlof/routes.mjs:14`: de eigenaar ziet "iedereen met een HR-map" | Alleen actieve HR-mappen met een gekoppeld account (`verlof/routes.mjs:187`) |
| `docs/FRONTEND_BACKEND_CONTRACT.md:180`: op het Uren-adres en het portaal (`UREN_PAD`) | `UREN_PAD` en `portaalMag` laten het toe (`server.mjs:239`, `server.mjs:276`). Of de route ook op andere hosts bereikbaar is, is niet vastgesteld `[onbekend]` |
| `CLAUDE.md:3855` en `verlof/routes.mjs:6`: overwerk = geschreven uren + goedgekeurd verlof − contract − 5 uur | Klopt; "goedgekeurd verlof" omvat in de code ook vrije uren die van het saldo gaan (`verlof/routes.mjs:155`). De documentatie zegt daar niets over |
| `CLAUDE.md:3859`: contracturen staan in HR › Gegevens, alleen de eigenaar | Het scherm staat in `portaal/portaal.js:2666-2675`; wie de route `PUT /api/hr/:id` mag, is in deze module niet gelezen `[alleen documentatie]`; `verlof/toets.mjs:147` toont een 404 voor een admin |
| Scherm `urenapp/urenapp.js:1564`: "Notitie (alleen <eigenaar>)" (naam niet overgenomen) | De aanvrager ziet zijn eigen notitie terug in de geschiedenis (`urenapp/urenapp.js:1538`) en de route geeft haar mee in `rijen` (`verlof/routes.mjs:135-136`) |

Niet als verschil gevonden in de gelezen secties: de vlaggen, wie beslist, het belletje zonder notitie, de dagkaart van Mijn week, Wie is waar, de herinnering, de jaarkiezer, de zeven tegels en de foutcodes uit het contract (`CLAUDE.md:3847-3869`, `docs/FRONTEND_BACKEND_CONTRACT.md:178-195`, `docs/overdracht/2026-12-19-verlof.md`) komen overeen met de code.
