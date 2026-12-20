# Identiteit: achtergrondtaken

**Module:** [Identiteit](identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De kolom Soort komt uit [inventaris/achtergrondtaken.md](../../../inventaris/achtergrondtaken.md).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `opruimen` | regel | `3600e3` | Verwijdert sessies waarvan `verloopt` of `max_tot` voorbij is (IDT-13). Dezelfde taak verwijdert ook oude bonnen, foute inlogpogingen van een andere login en afgekeurde webaanvragen en ruimt op voor de AI-werknemers; dat hoort bij andere modules | `server.mjs:2208`, `achtergrond.mjs:270-276` |

De taak loopt via het register `elke`; het raamwerk hoort bij de module achtergrond-en-ai.

Geen taak, wel opruimen tijdens een aanvraag:

- Verlopen rijen in `eigenaar_ontgrendeling` gaan weg bij elke nieuwe ontgrendeling (`eigenaarslot/slot.mjs:81`).
- Verlopen challenges in het geheugen gaan weg bij elke nieuwe challenge (`eigenaarslot/slot.mjs:58-59`).
- Verlopen pogingen in de limiet per IP gaan weg bij elke nieuwe poging van dat IP; de hele lijst wordt alleen boven 10_000 sleutels nagelopen (`server.mjs:1267-1271`).
- De publieke sleutels van Access en Google worden opgehaald tijdens een aanvraag, niet door een taak (`access.mjs:75-81`).
