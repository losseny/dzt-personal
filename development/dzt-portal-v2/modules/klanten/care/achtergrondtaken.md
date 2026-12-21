# Care: achtergrondtaken

**Module:** [Care](care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De kolom Soort komt uit `SOORT` in `achtergrond.mjs:47` en [inventaris/achtergrondtaken.md](../../../inventaris/achtergrondtaken.md).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `care-reis` | regel | `3600e3` | Vanaf 07:00 Nederlandse tijd: de momenten van de lopende contracten klaarzetten of in de schaduw vastleggen (CAR-11). Zonder actief account van de eigenaar: `geen_eigenaar` | `server.mjs:2173-2183`, `care/ronde.mjs:30-64` |
| `care-rapport` | regel | `3600e3` | Vanaf 07:00: per contract het concept over de vorige maand of het vorige kwartaal, in de eerste 30 dagen (CAR-18) | `server.mjs:2184-2191`, `care/rapport.mjs:410-429` |
| `care-rapport-tekst` | ai | `5 * 60e3` | De korte tekst van hooguit één concept door het model `sonnet`, tijdslimiet `3 * 60e3` (CAR-20) | `server.mjs:2200`, `care/rapport.mjs:435-449` |

Alle drie lopen via `elke` (`achtergrond.mjs:191`) en staan buiten het blok dat niet draait als `UREN_PG` gezet is (`server.mjs:2262`). Wat `elke` verder regelt, hoort bij de module achtergrond-en-ai.

Buiten de rondes, maar ook niet in het verzoek zelf: het versturen van een Care-mail loopt na de commit in `setImmediate` (`care/rapport.mjs:478-493`).
