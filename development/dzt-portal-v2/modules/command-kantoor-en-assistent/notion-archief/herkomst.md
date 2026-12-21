# Notion-archief: herkomst

**Module:** [Notion-archief](notion-archief.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 18 november 2026 | Dennie | gezegd | *"dat we eigenlijk alles in Notion, en dan bedoel ik echt alles, wel ergens hebben staan in de SQL database."* Aanleiding voor het archief | `notion-archief/archiveer.mjs:2-3`, `migraties/1211-notion-archief.sql:1-2`, `CLAUDE.md:2027` (sectie "Het hele Notion-archief in PostgreSQL (18 november 2026)") |
| 18 november 2026 | `[onbekend]` | besluit | Het archief in migratie 1211 en `notion-archief/archiveer.mjs`, volgens het plan `plannen/notion-eruit-18nov.md` (buiten de repo, niet gelezen) | `notion-archief/archiveer.mjs:2-3`, `migraties/1211-notion-archief.sql:1`, `migraties/1211-notion-archief.sql:5`, `CLAUDE.md:2028` |
| 18 november 2026 | `[onbekend]` | regel | Alleen de eigenaar leest het archief, omdat er privézaken, HR en strategie in staan; de app krijgt geen recht | `migraties/1211-notion-archief.sql:4`, `CLAUDE.md:2034` |
| 18 november 2026 | `[onbekend]` | regel | Alleen lezen in Notion; in het log alleen aantallen, nooit titels of inhoud | `notion-archief/archiveer.mjs:11`, `CLAUDE.md:2037` |
| 18 november 2026 | `[onbekend]` | regel | Opmerkingen niet bij databaserijen: "dat zijn er duizenden en ze hebben er geen" | `notion-archief/archiveer.mjs:8` |
| 18 november 2026 | `[onbekend]` | waarneming | De eerste ronde: de aantallen pagina's en databases staan in `CLAUDE.md`; een aantal privépagina's en één database waren niet met de koppeling gedeeld en zijn volgens `CLAUDE.md` met een eigen Notion-toegang (MCP) opgehaald | `CLAUDE.md:2038-2041` `[alleen documentatie]` |
| 18 november 2026 | `[onbekend]` | regel | Het archief gaat mee in de versleutelde back-up naar Drive | `migraties/1211-notion-archief.sql:4-5`, `CLAUDE.md:2035` |
| `[onbekend]` | `[onbekend]` | waarneming | Geen scherm, "nog niet gevraagd"; wat in het archief staat is een kopie, de leidende plek van een onderdeel volgt het plan | `CLAUDE.md:2044` |
| `[onbekend]` | `[onbekend]` | regel | Een pagina met een mislukt bestand wordt niet overgeslagen; een link in een veld of de omslag verloopt na een uur, daarom eerst vers lezen | `notion-archief/archiveer.mjs:103`, `notion-archief/archiveer.mjs:134`, `CLAUDE.md:2042-2043` |
| 17 november 2026 | Dennie | besluit | Versiebeheer van migraties: vanaf 1190 een teruggaand script per migratie (daarom `migraties/terug/1211-notion-archief.sql`) | `db.mjs:64` |
