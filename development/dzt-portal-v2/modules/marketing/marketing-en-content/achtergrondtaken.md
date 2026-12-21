# Marketing en content: achtergrondtaken

**Module:** [Marketing en content](marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De kolom Soort komt uit [inventaris/achtergrondtaken.md](../../../inventaris/achtergrondtaken.md) en `SOORT` in `achtergrond.mjs:40`.

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `content` | ai | `60e3` | Per ronde één ding: de oudste gevraagde vertaling (Claude), anders het uitschrijven van de oudste video (Whisper-API of lokaal) met knipvoorstel, anders één render met ffmpeg (MKT-33). Staat in het blok dat niet draait als `UREN_PG` gezet is | `server.mjs:2262`, `server.mjs:2312-2313`, `content/routes.mjs:196-243` |

Marketing heeft geen achtergrondtaak: de import uit Notion draait alleen als commando (`marketing/import.mjs:2-3`, MKT-18) en de lijst van video's wordt alleen op verzoek gelezen (MKT-17).
