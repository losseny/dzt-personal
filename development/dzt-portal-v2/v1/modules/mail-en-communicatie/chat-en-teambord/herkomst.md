# Chat en teambord: herkomst

**Module:** [Chat en teambord](chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 3 november 2026 | Dennie | besluit | De chat voor het team, keuzes C1-C7 "volgens advies": alleen accounts van DZT, alleen leden lezen (ook de eigenaar niet), een vertrokken account leest niet meer, een jaar bewaren, geen AI | `migraties/1081-chat.sql:1-4`; `chat/routes.mjs:2-4`; plan `plannen/inbox-in-command-3nov.md` §7 (buiten de repo) |
| 8 november 2026 | `[onbekend]` | regel | De rol partner valt buiten de chat, ook met een DZT-adres | `chat/routes.mjs:23` |
| 17 november 2026 | Dennie | gevraagd | "Kan ik ook zien als die het gelezen heeft?" | `chat/routes.mjs:206`; `werk/scherm.js:4583` |
| 17 november 2026 | Dennie | gevraagd | @naam in de chat moet een melding geven bij de genoemde collega (het citaat noemt een collega; niet overgenomen); de mail volgt later | `migraties/1207-chat-noemen.sql:1-5` |
| 23 november 2026 | Dennie | besluit | Scherm delen: "Misschien meekijken gewoon via t portaal" en op het advies (in de browser, alleen meekijken) "Goed idee, bouw dat maar" | `migraties/1346-scherm-delen.sql:1-4`; plan `plannen/meekijken-in-portaal-23nov.md` (buiten de repo) |
| 6 december 2026 | Dennie | besluit | Het teambord: "Integreer maar in portal maar gebruik bestaande bouwstenen als die bestaan en bruikbaar zijn"; K1-K7 volgens advies | `teambord/routes.mjs:2-3`; `migraties/1380-teambord-modus.sql:1-2`; plan `plannen/teambord-status-modus-5dec.md` (buiten de repo) |
| 6 december 2026 | `[onbekend]` | regel | K7: eerst alleen de eigenaar en één collega een week, het team pas op zijn Ja | `teambord/schakelaar.mjs:1`; `migraties/1380-teambord-modus.sql:16` |
| 6 december 2026 | Dennie | besluit | Het teambord aan voor het hele team: "zet maar aan voor iedereen dan kan iedereen ermee testen" | `CLAUDE.md:3551` (Het teambord, fase 1) |
| 6 december 2026 | Dennie | besluit | Morning sync: "Project-to-do's worden wel op het bord gezet ... Persoonlijke to-do's. Algemeen houden" en "ja klinkt goed"; keuzes 1-5 volgens advies | `teambord/routes.mjs:74-76`; `CLAUDE.md:3552-3557`; plan `plannen/morning-sync-6dec.md` (buiten de repo) |
| 8 december 2026 | `[onbekend]` | waarneming | Feedback 38: Waar ben je ook op het scherm Team | `portaal/portaal.js:1446` |
| 14 december 2026 | Dennie | gevraagd | "kan je de teamchat wat dynamischer laten voelen zoals een slack ofzo"; op de vraag welke onderdelen: alle vier (basis, reacties, typen, draadjes) | `migraties/1439-chat-slack.sql:1-2`; `chat/routes.mjs:25`; `CLAUDE.md:3672` |
| 14 december 2026 | Dennie | besluit | Koppelbare groepen voor Claude: "Ja, volgens advies" en "Ja, bouw de chat-MCP volgens CLAUDE.md van 14 december" | `migraties/1436-chat-koppelbaar.sql:1-5`; `mcp-tools.mjs:612`; root-`CLAUDE.md` "Uitzondering: koppelbare groepen voor Claude" (buiten de repo, niet gelezen) |
| 14 december 2026 | Dennie | gezegd | "ook oudere berichten mogen gelezen worden" | `chat/routes.mjs:13`; `CLAUDE.md:3693` |
| 14 december 2026 | Dennie | gevraagd | Een eigen chat-icoon: "voor de chatfunctie, die zie je nu niet echt goed misschien een aparte chat icoon?" en "1 plek waar ook je @ uitkomen" | `dzt-schil.js:987-988` |
| 14 december 2026 | Dennie | gevraagd | "chat en notificaties apart van elkaar (en samenkomend in berichten centrum) denk aan fm27" | `CLAUDE.md:3652` (Het berichtencentrum) |
