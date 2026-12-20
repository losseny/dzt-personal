# TPO-10 Oude toetsdatabases en sjablonen opruimen

**Module:** [Toetsen en poorten](../toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wat een afgebroken run in het toetscluster achterlaat, ruimt een volgende run op.
- **Stand in v1:** aan; draait bij elke aanroep van `toetsDatabase`, voor het maken van de nieuwe database.
- **Wie:** elk script dat `toetsDatabase` aanroept.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; `toetsdb.mjs:105-112`.
- **Regels:**
  - Een database waarvan de naam met `toets_` of `herstel_` begint en waarvan het tweede deel van de naam (milliseconden) ouder is dan 3 uur, wordt verwijderd met `WITH (FORCE)` (`toetsdb.mjs:105-108`).
  - Een database waarvan de naam met `sjabloon_` begint en waarvan het laatste deel van de naam ouder is dan 24 uur, wordt verwijderd zonder `FORCE` (`toetsdb.mjs:110-112`). Het commentaar zegt dat een andere werkmap hem nog kan gebruiken en hem dan opnieuw bouwt (`toetsdb.mjs:109`).
  - Een fout bij het verwijderen wordt genegeerd (`toetsdb.mjs:107`, `toetsdb.mjs:111`).
  - De namen met `herstel_` komen van de herstelproef (`herstelproef.mjs:30`, module uitrol-en-bewaking).
- **Gegevens:** leest `pg_database`; verwijdert databases in het toetscluster.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Opruimen van `toets_` en `herstel_` | `toetsdb.mjs:105-108` |
| Opruimen van `sjabloon_` | `toetsdb.mjs:109-112` |
