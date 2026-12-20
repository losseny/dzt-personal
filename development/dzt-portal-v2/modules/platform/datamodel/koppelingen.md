# Datamodel: koppelingen

**Module:** [Datamodel](datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

De map `migraties/` is van deze module. De code die de migraties leest, toepast, terugdraait en keurt staat in bestanden van andere modules ([indeling](../../../aanpak/indeling.md)).

| Module | Bestand | Wat deze module ervan gebruikt of andersom |
|---|---|---|
| server | `db.mjs` | `migraties`, `migreer`, `terugMigratie`, `neemOver`, `openDb` (`db.mjs:16-128`): het hele mechanisme van DAT-01 tot en met DAT-05 |
| server | `server.mjs` | Past bij de start alle migraties toe als eigenaar-rol (`server.mjs:1701-1703`) |
| uitrol-en-bewaking | `setup.mjs` | Maakt de twee rollen en de database en migreert (`setup.mjs:37-63`) |
| uitrol-en-bewaking | `uitrol.mjs` | De opdracht `terugmigratie` (`uitrol.mjs:155-170`); `terugrollen` noemt de migraties die in de database blijven (`uitrol.mjs:93`, `uitrol.mjs:150`) |
| uitrol-en-bewaking | `herstelproef.mjs` | Vergelijkt na een herstel het hoogste nummer in `schema_migratie` met de laatste migratie op schijf (`herstelproef.mjs:59-61`) |
| uitrol-en-bewaking | `backup.mjs` | Slaat de privé-schema's over in de bedrijfsdump en maakt per schema een lokale dump (`backup.mjs:135-136`, `backup.mjs:144`, `backup.mjs:151`, `backup.mjs:158`) |
| uitrol-en-bewaking | `productieslot.mjs` | Het slot voor de start, het inrichten en `terugmigratie` (`server.mjs:1696`, `setup.mjs:17`, `uitrol.mjs:156`) |
| toetsen-en-poorten | `bouwpoort.mjs`, `bouwpoort.json` | Keurt de migratiemap (DAT-06) |
| toetsen-en-poorten | `toetsdb.mjs` | Bouwt per stand van `migraties/` en per dag een sjabloon met alle migraties (`toetsdb.mjs:64-90`) |
| toetsen-en-poorten | `toets.mjs` | FUND-01 en FUND-08 (`toets.mjs:37-92`) |
| geheimen-en-koppelingen | `geheimen.mjs` | De wachtwoorden van de twee rollen (`db.mjs:7`, `db.mjs:21`) |
| harvest-en-overstap | `harvest.mjs` | Migreert voor de import als eigenaar-rol (`harvest.mjs:199-200`); zet `app.import` (`harvest.mjs:69`) |
| elke module met tabellen | de eigen routes en rondes | Leest en schrijft de tabellen van de groepen DAT-08 tot en met DAT-45; per groep staat in het groepsbestand welke mappen de tabellen volgens de inventaris gebruiken |

Scripts die zelf migreren: `scripts/harvest-afkoppelen.mjs:26`, `scripts/proef.mjs:46`, `klantportaal/proef.mjs:65`, `webofferte/proef-upload.mjs:15`.

De beschrijving van wat een tabel betekent voor de gebruiker hoort bij de module die hem gebruikt. Voorbeeld: [gegevens van Uren](../../uren-en-reizen/uren/gegevens.md).

## Extern

| Systeem | Wat erheen en terug gaat | Vindplaats |
|---|---|---|
| PostgreSQL 17 op dezelfde machine | Alle SQL van de migraties; de verbinding gaat naar `127.0.0.1` poort 5432 | `db.mjs:1`, `db.mjs:26` |
| De extensie `unaccent` | Wordt door een migratie aangezet | `migraties/1060-zoeken-accenten.sql:5` |

Migraties halen niets op van buiten. Vulgegevens die uit een extern systeem komen staan als tekst in de migratie zelf (bijvoorbeeld de omzetting uit een tijdelijke tabel in `migraties/1586-productdatabase.sql:97-148`).

## Claude (MCP)

Deze module heeft geen MCP-tools. De tabel `mcp_limiet` voor de team-MCP staat bij de groep die hem bevat (`migraties/1190-mcp-limieten.sql:5`); de tools horen bij de module uren-mcp.
