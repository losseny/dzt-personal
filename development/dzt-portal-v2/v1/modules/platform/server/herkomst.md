# Server: herkomst

**Module:** [server](server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Besluiten en uitspraken over de server, zoals ze in de bron staan. De datum is die uit de bron.

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 12 oktober 2026 | Dennie | besluit | "De eigen server komt later. Tot dan draait het portaal op deze machine." Inloggen gaat via Cloudflare Access | `CLAUDE.md` (Besluiten van Dennie, 12 oktober 2026) |
| 12 oktober 2026 | `[onbekend]` | regel | De server op `127.0.0.1` poort 8096, nooit `0.0.0.0`; de app draait als `dzt_uren`, migraties als `dzt_uren_eigenaar` | `CLAUDE.md` (Opbouw); `db.mjs:1`, `db.mjs:13` |
| 12 oktober 2026 | `[onbekend]` | regel | POST en PUT alleen als JSON en zonder vreemde Origin; elke mutatie één transactie met bon en audit | `CLAUDE.md` (Vaste regels) |
| 13 oktober 2026 | Dennie | gezegd | "accounts per persoon, niet iedereen hoeft bij de facturen" | `migraties/018-toegang-per-persoon.sql:1` |
| 14 oktober 2026 | Dennie | besluit | Schakelaars alleen tonen in Instellingen; zetten blijft via npm op de server | `server.mjs:679` |
| 14 oktober 2026 | `[onbekend]` | besluit | Het portaal heet DZT Command op een nieuw adres; het oude adres blijft werken | `server.mjs:224-225`; `CLAUDE.md` (Naam, adres en app) |
| 14 oktober 2026 | `[onbekend]` | waarneming | Verbindingen open houden: elke nieuwe verbinding was op Windows een nieuw proces dat werd gescand | `db.mjs:23-24` |
| 14 oktober 2026 | `[onbekend]` | waarneming | Een weggevallen verbinding (herstart van PostgreSQL om 03:02) liet de server omvallen; daarna de luisteraar op de pool | `db.mjs:33-34` |
| 15 oktober 2026 | `[onbekend]` (review T-11, T-12) | regel | Een POST vraagt een `Idempotency-Key`; per achtergrondtaak de laatste poging en fout zichtbaar | `server.mjs:1133`, `server.mjs:684`, `server.mjs:1740` |
| 20 oktober 2026 | `[onbekend]` | regel | De server krijgt voorrang boven andere processen op de machine | `server.mjs:1697-1698` |
| 23 oktober 2026 | `[onbekend]` | besluit | Het agent-account: eigen rol, vaste rechten in de code, alleen lokaal met een geheim | `server.mjs:368-374` |
| 27 oktober 2026 | Dennie | besluit | "Stagiair mét uren": de rol stagiair krijgt naast Learning de routes van zijn eigen urenweek | `server.mjs:325` |
| 27 oktober 2026 | `[onbekend]` | regel | Migratienummers mogen vanaf 1000 vier cijfers hebben | `db.mjs:44` |
| 30 oktober 2026 | Dennie | besluit | Het adres voor Werk heet `service.` in plaats van `support.` | `server.mjs:247` |
| 4 november 2026 | Dennie | gezegd | "met z'n allen er al in gaan werken": het portaal als één adres voor het team | `server.mjs:259` |
| 4 november 2026 | Dennie | gezegd | "eigen login, alleen eigen open week, herkenbaar als via Claude": de team-MCP op een eigen adres | `server.mjs:269` |
| 5 november 2026 | `[onbekend]` (QA) | waarneming | Een datum buiten 2000 tot 2099 is een tikfout; een id boven het bereik van een integer gaf een 500 | `hulp.mjs:6`, `hulp.mjs:9`, `server.mjs:1650` |
| 8 november 2026 | Dennie | besluit | "Ja partner rol met project portaal" | `server.mjs:338` |
| 11 november 2026 | Dennie | besluit | "Eigen rol, alleen Marketing" | `server.mjs:346` |
| 12 november 2026 | `[onbekend]` | besluit | Sales op het portaal alleen voor de eigenaar, via een tweede slot dat standaard dicht is | `server.mjs:262-265`, `server.mjs:278-279` |
| 15 november 2026 | `[onbekend]` | waarneming | Vijf mutaties tegelijk hielden elkaar vast; daarna hooguit drie tegelijk | `server.mjs:1117-1120`; `CLAUDE.md` (DZT Werk: Service zonder Linear, het teamoverleg en de overdracht) |
| 15 november 2026 | Dennie | besluit | "volgens advies": de pool van de app naar 15; de factuurvelden van een klant alleen voor wie Sales of de stamdata doet | `server.mjs:1707`, `server.mjs:546` |
| 16 november 2026 | Dennie | gezegd | "maak er dan portal-mcp.dztechnologies.dev van", "uren slaat nergens meer op" | `server.mjs:271` |
| 17 november 2026 | Dennie | besluit | "8 ja versie beheer": vanaf migratie 1190 een teruggaand script | `db.mjs:64` |
| 17 november 2026 | `[onbekend]` | regel | Een verzoek uit de wachtrij van een toestel zegt voor welk account het is geschreven en wanneer | `server.mjs:1121-1123`, `server.mjs:1142-1143` |
| 18 november 2026 | `[onbekend]` | besluit | Mijn DZT zonder Cloudflare Access, met een eigen login en een eigen voordeur | `server.mjs:354-355`, `server.mjs:1793-1795` |
| 18 november 2026 | `[onbekend]` | waarneming | Een klantnaam botste als deel van een woord; daarna alleen hele woorden | `hulp.mjs:23-24` |
| 20 november 2026 | `[onbekend]` | regel | Altijd https en geen toestelrechten die niemand gebruikt; een teller per adres | `server.mjs:1181`, `server.mjs:1769` |
| 24 november 2026 | Dennie | gezegd | "er gaan nog steeds dingen naar dzt command, dat moeten we echt uitfaseren": Command komt op het portaal | `server.mjs:1399-1401` |
| 25 november 2026 | Dennie | gezegd | "alles wat betreft geld is alleen voor mijn ogen" en op de vraag wie nog: "Alleen ik" | `server.mjs:320-321` |
| 3 december 2026 | `[onbekend]` | regel | Health toetst ook de database; bestanden in het geheugen; `keepAliveTimeout` boven dat van de tunnel; nette afsluiting; wachten op een beurt hooguit een minuut; nooit inhoud in het log | `server.mjs:1303-1304`, `server.mjs:467`, `server.mjs:1774-1777`, `server.mjs:1125`, `server.mjs:1654` |
| 15 december 2026 | `[onbekend]` | regel | Het slot op de plek waar de server mag starten | `server.mjs:1695` |
| 18 december 2026 | Dennie | besluit | Het tweede slot van de eigenaar ("1") | `server.mjs:1511-1512` |
| 20 december 2026 | Dennie | gezegd | "1 maar alles van command moet naar de portal": Sales lezen op het portaal met het eigen recht | `server.mjs:310-313` |
| 20 december 2026 | Dennie | besluit | "alles volgens advies": de rol admin of techlead kent alleen de eigenaar toe | `server.mjs:395-396` |
| 20 december 2026 | `[onbekend]` | regel | `unhandledRejection` logt alleen code en plek; de lijsten voor een stagiair zonder facturatievelden; `npm audit` in de keten | `server.mjs:1711`, `server.mjs:548-549`; `CLAUDE.md` (DZT, vaste ontwikkelafspraken) |

De plannen waar het commentaar naar verwijst (`plannen/…`) staan buiten de repo en zijn niet gelezen.
