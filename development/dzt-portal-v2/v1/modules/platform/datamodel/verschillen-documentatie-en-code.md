# Datamodel: verschillen tussen documentatie en code

**Module:** [Datamodel](datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie of het commentaar zegt | Wat de code doet |
|---|---|
| `db.mjs:64-65` en `CLAUDE.md:3083-3084`: vanaf 1190 heeft elke migratie een teruggaand script in `migraties/terug/` | Van de 165 migraties vanaf 1190 hebben 62 een script en 103 niet (telling over de map). De bouwpoort eist het pas boven 1659 (`bouwpoort.json:2`, `bouwpoort.mjs:29`; zo ook `CLAUDE.md:102`) |
| `CLAUDE.md:3084`: de toetsen draaien heen, terug en weer heen | Drie toetsen doen dat, elk alleen als hun migratie de laatst toegepaste is (`klanten/toets-crm.mjs:133`, `ketens/toets-db.mjs:90`, `mail/toets-todo-db.mjs:100`); de laatste migratie op het meetpunt is 1650 |
| `db.mjs:88`: de optie `tot` is er voor de toets "vorige versie naar nieuwe" | Geen aanroep van `migreer` met `tot` gevonden in de `.mjs`-bestanden van de repo |
| `CLAUDE.md:64` en `db.mjs:42`: de naam is `NNN-omschrijving.sql` | Drie of vier cijfers (`db.mjs:45`); 282 van de 407 bestanden hebben vier cijfers (de blokken 1000 tot en met 1699 in [migraties per nummerblok](migraties-per-nummerblok/migraties-per-nummerblok.md)) |
| `setup.mjs:4`: de app-rol krijgt zijn rechten via migratie 007 | Ook 157 latere migraties delen rechten uit of trekken ze in, elk in een eigen blok (telling; voorbeeld `migraties/1190-mcp-limieten.sql:20-23`) |
| `migraties/007-rechten-runtime-rol.sql:10`: tabellen uit latere migraties krijgen dezelfde basisrechten | Dat geldt voor het schema `public`; de tabellen in `finance`, `learning` en de drie privé-schema's krijgen hun rechten in hun eigen migratie (`migraties/941-financien.sql:79-84`, `migraties/961-learning.sql:182`) |
| `migraties/1189-klantportaal.sql:6`, `migraties/1336-troubleshoot.sql:4` en `migraties/1344-vraagdzt.sql:11-12`: het terugdraaien staat beschreven in het commentaar | Voor deze drie staat geen bestand in `migraties/terug/`; `terugMigratie` werkt alleen met een bestand (`db.mjs:71-73`) |
| `migraties/001-basis.sql:9`: de rol van een account is een van vier waarden | De lijst is zeven keer vervangen; de laatste heeft elf waarden (`migraties/1196-kantoorscherm.sql:5-6`; zie [DAT-08](functionaliteiten/platform/dat-08-stamdata.md)) |
| `migraties/001-basis.sql:77` en `:80`: een vergrendeld uur wijzigt alleen met `app.import` | Sinds migratie 007 ook alleen als niet de app-rol de wijziging doet (`migraties/007-rechten-runtime-rol.sql:21-27`) |
| `docs/ARCHITECTURE.md:74`: alleen Claude maakt migraties | Niet in de code vast te stellen `[alleen documentatie]` |

Verschillen tussen het commentaar van een migratie en de code van de module die de tabel gebruikt staan bij die module, niet hier.

Niet als verschil gevonden: `docs/ARCHITECTURE.md:73-74` (nummers niet doorlopend, sha256 in `schema_migratie`, migraties bij elke start) komt overeen met `db.mjs:45-47`, `db.mjs:107` en `server.mjs:1702`.
