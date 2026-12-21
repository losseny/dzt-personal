# Zoeken en inbox: achtergrondtaken

**Module:** [Zoeken en inbox](zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `inbox-fases` | regel | `3600e3` | Roept `inbox_fases_laat()` aan: een melding voor de leider van elk lopend project met een fase over de streefdatum, één per fase en streefdatum. Geeft `ok` terug | `server.mjs:2219`, `migraties/1105-inbox-breed.sql:113-118`, `achtergrond.mjs:47` |

Zoeken en de eigen todo's hebben geen achtergrondtaak. Het opruimen van oude regels in de inbox is geen taak: het loopt mee met een verzoek van de gebruiker ([ZOE-14](functionaliteiten/inbox/zoe-14-oude-regels-opruimen-na-30-dagen.md)).

In de browser draait wel een klok: het belletje ververst elke 60 seconden zolang de pagina zichtbaar is (`inbox/inbox.js:427-430`).

Taken van andere modules die de tabel `inbox` lezen of vullen (bijvoorbeeld `werk-push`) staan in [koppelingen](koppelingen.md).
