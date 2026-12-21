# Module: Toetsen en poorten

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 20 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

Deze module is geen onderdeel van het portaal dat een gebruiker ziet. Het is het gereedschap waarmee de code wordt gecontroleerd voordat ze wordt samengevoegd: één commando (`npm run toets`) draait een vaste rij controles en toetsen na elkaar. De rij begint met twee poorten die de code en de migraties lezen zonder iets uit te voeren (de bouwpoort en de SQL-poort), gevolgd door de hoofdtoets `toets.mjs` en de toetsen van de modules. Toetsen met een database krijgen elk een eigen database in een apart PostgreSQL-cluster op de computer. De module heeft geen scherm, geen route, geen menu en geen host; alles gaat via de opdrachtregel.

## Afbakening en bestanden

Erbij: de runner van de keten, het slot voor één keten tegelijk, het toetscluster met een database per run en het sjabloon, de bouwpoort met haar nulmeting, de SQL-poort met haar nulmeting, de plaats van `npm audit` in de keten en de opzet van de hoofdtoets `toets.mjs`.

Niet erbij (zie [koppelingen](koppelingen.md)): wat de blokken van `toets.mjs` en de toetsen per module inhoudelijk dekken (dat staat in `toetsen.md` van elke module); `uitrol-toets.mjs`, de uitrol, het terugdraaien van een migratie en de herstelproef (module uitrol-en-bewaking); `migreer` en `migraties` in `db.mjs`, `package.json`, `.nvmrc` en `.gitignore` (module server); de proefserver `scripts/proef.mjs` (module uitrol-en-bewaking); de werkregels over wanneer de keten draait in `CLAUDE.md`, `AGENTS.md` en `docs/` (module samenwerking).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `toets-keten.mjs` | De runner: stappen uit `package.json`, versiecontrole van Node, `--vanaf`, `--alleen`, `--hervat`, het tijdenlog, de eindregel | 57 |
| `toets-slot.mjs` | Eén volle keten tegelijk op de computer | 43 |
| `toetsdb.mjs` | Het toetscluster, een database per run, het sjabloon, opruimen | 127 |
| `bouwpoort.mjs` | Migraties keuren (naam, nummer, terugdraaiscript) en vaste datums in toetsen tellen | 87 |
| `bouwpoort.json` | Nulmeting van de bouwpoort: `terug_vanaf` en het aantal vaste datums per toetsbestand | 120 |
| `sql-poort.mjs` | Invoegingen in SQL-tekst keuren | 130 |
| `sql-poort.json` | Nulmeting van de SQL-poort: per bestand per uitdrukking een aantal | 295 |
| `toets.mjs` | De hoofdtoets van veel modules | 3108 |
| `package.json` | De scripts `toets`, `toets:bouw`, `toets:keten` en de losse `toets:*` (module server) | 200 (deel) |
| `db.mjs` | Het deel van `migreer` dat een kopie van het sjabloon herkent; `migraties()` (module server) | (deel) |
| `.nvmrc` | De versie van Node waar de keten op controleert (module server) | 1 |

Routes, taken en schermen van deze module in gedeelde bestanden: geen. In `server.mjs`, `app.js`, `werk/scherm.js` en `dzt-schil.js` komt geen van de bestandsnamen van deze module voor (gezocht op `toetsdb`, `toets-slot`, `toets-keten`, `bouwpoort`, `sql-poort` in alle `.mjs`-, `.js`-, `.json`-, `.yml`- en `.ps1`-bestanden). De inventaris noemt voor deze bestanden geen route, tabel, achtergrondtaak, vlag, scherm of MCP-tool.

Gelezen, helemaal: `toets-keten.mjs`, `toets-slot.mjs`, `toetsdb.mjs`, `bouwpoort.mjs`, `bouwpoort.json`, `sql-poort.mjs`. Gelezen, deels: `sql-poort.json` (regels 1-80 en een steekproef van de rest; het geheel geteld met een script); `toets.mjs` (regels 1-262, 3085-3108 en alle kopregels van de blokken); `package.json` (helemaal de scripts, regels 1-200); `db.mjs` (regels 36-62 en 85-112); `CLAUDE.md` (regels 8-22 en 70-110); `docs/handboek/uitrollen.md` (regels 40-60); `docs/handboek/moduleoverzicht.md` (regels 26-34); `docs/ARCHITECTURE.md` (regels 70-76 en 96-99); `.nvmrc`; `.gitignore`. Niet gelezen: de rest van `toets.mjs` (de inhoud van de blokken hoort bij de modules), de andere toetsbestanden, `uitrol-toets.mjs`, `uitrol.mjs`, `herstelproef.mjs`, `scripts/proef.mjs` (andere modules; alleen de regels die `toetsdb.mjs` noemen). Niets is uitgevoerd.

## Wie mag wat

De module kent geen rollen of rechten van het portaal. Wie in een werkmap van de repo een commando kan draaien, kan alles.

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| Iedereen met een opdrachtregel in een werkmap | De keten draaien, een poort draaien, een nulmeting vastleggen | `package.json:16-18`, `bouwpoort.mjs:70-75`, `sql-poort.mjs:114-117` |
| De rol `postgres` in het toetscluster | Databases en rollen maken en verwijderen; zonder wachtwoord (`--auth=trust`), alleen op `127.0.0.1` | `toetsdb.mjs:33`, `toetsdb.mjs:54`, `toetsdb.mjs:56`, `toetsdb.mjs:99` |
| De rollen `dzt_uren_eigenaar` en `dzt_uren` in het toetscluster | Eigenaar van de toetsdatabase en de gewone rol van de server, zoals in productie; `LOGIN NOSUPERUSER` | `toetsdb.mjs:102-104`, `toetsdb.mjs:116`, `toets.mjs:17-18` |

Wie in de praktijk een nulmeting mag vastleggen, staat alleen als afspraak in commentaar en documentatie (`sql-poort.mjs:6-7`, `bouwpoort.mjs:9`, `CLAUDE.md:17-18`); de code dwingt het niet af.

## Functionaliteiten

Eén bestand per functionaliteit, in `functionaliteiten/`. De groepen: de keten (TPO-01 tot en met TPO-06), de toetsdatabase (TPO-07 tot en met TPO-10), de bouwpoort (TPO-11 tot en met TPO-15), de SQL-poort (TPO-16 tot en met TPO-19), de overige stappen en de hoofdtoets (TPO-20 tot en met TPO-23).

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| TPO-01 | De volle toetsketen draaien | aan | [tpo-01-de-volle-toetsketen-draaien.md](functionaliteiten/tpo-01-de-volle-toetsketen-draaien.md) |
| TPO-02 | Eén keten tegelijk: het toetsslot | aan | [tpo-02-een-keten-tegelijk-het-toetsslot.md](functionaliteiten/tpo-02-een-keten-tegelijk-het-toetsslot.md) |
| TPO-03 | De keten weigert een andere Node-versie | aan | [tpo-03-de-keten-weigert-een-andere-node-versie.md](functionaliteiten/tpo-03-de-keten-weigert-een-andere-node-versie.md) |
| TPO-04 | Een deel van de keten draaien (`--vanaf` en `--alleen`) | aan | [tpo-04-een-deel-van-de-keten-draaien.md](functionaliteiten/tpo-04-een-deel-van-de-keten-draaien.md) |
| TPO-05 | Hervatten op dezelfde commit (`--hervat`) | aan | [tpo-05-hervatten-op-dezelfde-commit.md](functionaliteiten/tpo-05-hervatten-op-dezelfde-commit.md) |
| TPO-06 | Tijd per stap vastleggen en de traagste stappen tonen | aan | [tpo-06-tijd-per-stap-vastleggen.md](functionaliteiten/tpo-06-tijd-per-stap-vastleggen.md) |
| TPO-07 | Het blijvende toetscluster aanmaken en starten | aan | [tpo-07-het-blijvende-toetscluster.md](functionaliteiten/tpo-07-het-blijvende-toetscluster.md) |
| TPO-08 | Een eigen database per run | aan | [tpo-08-een-eigen-database-per-run.md](functionaliteiten/tpo-08-een-eigen-database-per-run.md) |
| TPO-09 | Het sjabloon van gemigreerde databases | aan; uit met `{ leeg: true }` of `UREN_TOETS_SJABLOON=uit` | [tpo-09-het-sjabloon-van-gemigreerde-databases.md](functionaliteiten/tpo-09-het-sjabloon-van-gemigreerde-databases.md) |
| TPO-10 | Oude toetsdatabases en sjablonen opruimen | aan | [tpo-10-oude-toetsdatabases-opruimen.md](functionaliteiten/tpo-10-oude-toetsdatabases-opruimen.md) |
| TPO-11 | Bouwpoort: namen en nummers van migraties | aan | [tpo-11-bouwpoort-namen-en-nummers-van-migraties.md](functionaliteiten/tpo-11-bouwpoort-namen-en-nummers-van-migraties.md) |
| TPO-12 | Bouwpoort: een terugdraaiscript of de regel geen-terug | aan; de grens `1659` ligt boven het hoogste nummer op het meetpunt | [tpo-12-bouwpoort-terugdraaiscript-of-geen-terug.md](functionaliteiten/tpo-12-bouwpoort-terugdraaiscript-of-geen-terug.md) |
| TPO-13 | Bouwpoort: geen nieuwe vaste datum in een toets | aan | [tpo-13-bouwpoort-vaste-datums-in-toetsen.md](functionaliteiten/tpo-13-bouwpoort-vaste-datums-in-toetsen.md) |
| TPO-14 | Bouwpoort: waarschuwing bij een vaste datum binnen 14 dagen | aan | [tpo-14-bouwpoort-waarschuwing-datum-binnen-14-dagen.md](functionaliteiten/tpo-14-bouwpoort-waarschuwing-datum-binnen-14-dagen.md) |
| TPO-15 | Bouwpoort: de nulmeting van de datums vastleggen | aan | [tpo-15-bouwpoort-nulmeting-vastleggen.md](functionaliteiten/tpo-15-bouwpoort-nulmeting-vastleggen.md) |
| TPO-16 | SQL-poort: invoegingen in SQL-tekst keuren | aan | [tpo-16-sql-poort-invoegingen-in-sql-keuren.md](functionaliteiten/tpo-16-sql-poort-invoegingen-in-sql-keuren.md) |
| TPO-17 | SQL-poort: wat een constante is | aan | [tpo-17-sql-poort-wat-een-constante-is.md](functionaliteiten/tpo-17-sql-poort-wat-een-constante-is.md) |
| TPO-18 | SQL-poort: de nulmeting vastleggen | aan | [tpo-18-sql-poort-nulmeting-vastleggen.md](functionaliteiten/tpo-18-sql-poort-nulmeting-vastleggen.md) |
| TPO-19 | Zelftoets van de poorten | aan | [tpo-19-zelftoets-van-de-poorten.md](functionaliteiten/tpo-19-zelftoets-van-de-poorten.md) |
| TPO-20 | Controle op een kritiek lek in een afhankelijkheid | aan | [tpo-20-npm-audit-in-de-keten.md](functionaliteiten/tpo-20-npm-audit-in-de-keten.md) |
| TPO-21 | De hoofdtoets: opzet | aan | [tpo-21-de-hoofdtoets-opzet.md](functionaliteiten/tpo-21-de-hoofdtoets-opzet.md) |
| TPO-22 | De hoofdtoets: de blokken | aan | [tpo-22-de-hoofdtoets-de-blokken.md](functionaliteiten/tpo-22-de-hoofdtoets-de-blokken.md) |
| TPO-23 | Eén toets los draaien | aan | [tpo-23-een-toets-los-draaien.md](functionaliteiten/tpo-23-een-toets-los-draaien.md) |

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Gegevens | [gegevens.md](gegevens.md) |
| Regels en harde grenzen | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Instellingen en vaste grenzen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Koppelingen | [koppelingen.md](koppelingen.md) |
| Herkomst | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen en niet onderzocht | [open-vragen.md](open-vragen.md) |

Geen bestand `achtergrondtaken.md`: de module heeft geen taak in het register `elke(...)` van `server.mjs`; alles draait alleen op een commando. Geen bestand `offline-en-toestellen.md`: de module heeft geen scherm en bewaart niets op een toestel van een gebruiker.
