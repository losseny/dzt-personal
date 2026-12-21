# Toetsen en poorten: koppelingen

**Module:** [Toetsen en poorten](toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

- **Server** (`db.mjs`, `package.json`, `.nvmrc`, `.gitignore`): de keten leest zijn stappen uit `package.json` (`toets-keten.mjs:11-12`) en de versie uit `.nvmrc` (`toets-keten.mjs:19`). `toetsdb.mjs` importeert `migraties` en `migreer` uit `db.mjs` voor het sjabloon (`toetsdb.mjs:65`). Omgekeerd bevat `migreer` een deel dat alleen voor een kopie van het toetssjabloon bestaat (`db.mjs:98-103`, `db.mjs:108`). De bouwpoort gebruikt dezelfde vorm voor een migratienaam als `migraties()` (`bouwpoort.mjs:15`, `db.mjs:45`); de twee staan los van elkaar in de code. De hoofdtoets importeert `maakServer` en andere onderdelen uit `server.mjs` (`toets.mjs:24`).
- **Uitrol en bewaking** (`uitrol-toets.mjs`, `uitrol.mjs`, `herstelproef.mjs`, `scripts/proef.mjs`, `scripts/opruimen.mjs`): `node uitrol-toets.mjs` is de tweede stap van de keten (`package.json:17`). De bouwpoort eist een bestand in `migraties/terug/` dat `uitrol.mjs terugmigratie` gebruikt (`bouwpoort.mjs:29`, `uitrol.mjs:7`). `toetsdb.mjs` ruimt databases op waarvan de naam met `herstel_` begint; die naam maakt de herstelproef (`toetsdb.mjs:106`, `herstelproef.mjs:30`). De proefserver vraagt zijn database bij `toetsDatabase` (`scripts/proef.mjs:31-32`). `scripts/opruimen.mjs` laat de map van het toetscluster staan (`scripts/opruimen.mjs:60`). De hoofdtoets importeert `maakBackup`, `versleutel` en `herstel` (`toets.mjs:29-30`).
- **Samenwerking** (`CLAUDE.md`, `AGENTS.md`, `docs/`): daar staan de afspraken over wanneer de keten draait en wie een nulmeting mag vastleggen (`CLAUDE.md:14-22`, `CLAUDE.md:76-80`, `CLAUDE.md:98-105`, `docs/handboek/uitrollen.md:51-60`, `AGENTS.md:45`).
- **Alle modules met een toets**: 110 bestanden roepen `toetsDatabase(` aan (eigen telling); elke stap in `toets:keten` is een bestand van een module (`package.json:18`). Wat die toetsen dekken, staat in `toetsen.md` van de module. Niet-toetsen die `toetsDatabase` gebruiken: `klantportaal/proef.mjs:58` en `webofferte/proef-upload.mjs:7`.
- **Modules waarvan de hoofdtoets code importeert** (`toets.mjs:22-30`): `db.mjs` en `server.mjs` (server), `harvest.mjs` (Harvest-import), `uren.mjs` (uren), `facturen.mjs` (facturen), `access.mjs` (toegang), `sales.mjs` (offertes), `backup.mjs` en `herstelproef.mjs` (uitrol en bewaking). Verderop in het bestand volgen meer imports; die zijn niet geteld.
- **Modules met code in de nulmeting van de SQL-poort**: de 67 bestanden in `sql-poort.json` zijn van andere modules (bijvoorbeeld `acquisitie/routes.mjs`, `care.mjs`, `klanten/routes.mjs`, `hulp.mjs`); een wijziging van zo'n uitdrukking in dat bestand raakt de nulmeting (`sql-poort.json:2-80`).
- **Modules met toetsen in de nulmeting van de bouwpoort**: de 115 toetsbestanden in `bouwpoort.json:4-118`.

## Extern

- **PostgreSQL op de computer**: `initdb.exe`, `pg_ctl.exe` en `psql.exe` van een vaste installatiemap (`toetsdb.mjs:25`, `toetsdb.mjs:54`, `toetsdb.mjs:56`, `toetsdb.mjs:122`). Verbinden gaat met het pakket `pg` (`toetsdb.mjs:23`).
- **git**: `git rev-parse HEAD` en `git status --porcelain` in de runner (`toets-keten.mjs:25`); `git ls-files` in beide poorten (`bouwpoort.mjs:67`, `sql-poort.mjs:86`).
- **npm**: `npm audit --audit-level=critical` als stap (`package.json:18`). Waar npm de gegevens over lekken vandaan haalt, staat niet in de code van het portaal `[onbekend]`.
- **Geen andere diensten.** De hoofdtoets gebruikt nagebootste versies van Notion, Google-agenda, Gmail, de routeberekening en de PDF-makers (`toets.mjs:165-202`).

## Claude (MCP)

De module heeft geen MCP-tools. De hoofdtoets start wel de MCP-server van het portaal over echte stdio om hem te toetsen (`toets.mjs:2697-2704`); die tools horen bij een andere module.
