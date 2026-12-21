# Mail naar werk: herkomst

**Module:** [Mail naar werk](mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Citaten alleen zoals ze in de bron staan. Waar de bron een plan buiten de repo noemt (`plannen/...`, de root-`CLAUDE.md`), is dat plan niet gelezen.

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 13 oktober 2026 | niet genoemd | besluit | Besluit A: een todo rechtstreeks via de Notion-API; de sleutel van de integratie overgenomen op 14 oktober | `mail/notion-todo.mjs:2-3` |
| 15 oktober 2026 | niet genoemd | regel | Bij een offerteaanvraag van een klant Priority High (beleid `aanvraag`) | `mail/notion-todo.mjs:11-12` |
| 15 oktober 2026 | niet genoemd | regel | Het potlood: één item onder voorbehoud, alleen met de eigen toestemming; opnieuw keuren vlak voor het zetten (review) | `mail/notion-todo.mjs:223-226` |
| 16 oktober 2026 | Dennie | gezegd | Werkblok in de agenda: tussen 09:00 en 17:30, altijd 15 minuten tussen afspraken, rekening houden met reistijd, sport is bezet | `mail/planblok.mjs:2-3`; `migraties/129-mail-planblok.sql:1` |
| 16 oktober 2026 | Dennie | gezegd | "de dag niet plannen en mij laten weten dat er geen reistijd in staat" | `mail/planblok.mjs:9-10`; `migraties/129-mail-planblok.sql:15` |
| 16 oktober 2026 | Dennie | gezegd | "doorzetten, inplannen zijn ook nog opties": Inplannen op zijn klik | `mail/planblok.mjs:436`; `docs/voorstel-doorzetten-inplannen.md:1-3` |
| 20 oktober 2026 | Dennie | besluit | "Max 2 per dag" voor werkblokken (eerst vier, keuze van Claude) | `mail/planblok.mjs:13` |
| 20 oktober 2026 | Dennie | besluit | "Drie voorstellen" voor Ander moment | `mail/planblok.mjs:150` |
| 20 oktober 2026 | Dennie | gezegd | Een todo uit de mail krijgt ook een werkblok: "automatisch bij een kaart zodra de mail langskomt" | `mail/planblok.mjs:181-182` |
| 22 oktober 2026 | niet genoemd | regel | Geen werkblok op een klant-, trainings- of reisdag, na een telling van blokken op klantdagen | `mail/planblok.mjs:49-50` |
| 22 oktober 2026 | Dennie | besluit | Een losse todo uit meetingnotities: "Ja, na mijn Ja" | `mail/notion-todo.mjs:93-94` |
| 23 oktober 2026 | Dennie | gezegd | "het gesprek van mij mag het allemaal uitsplitsen in to-do's" (`maakGesprekTodo`) | `mail/notion-todo.mjs:119-120` |
| 23 oktober 2026 | Dennie | besluit | Heropenen: "alleen open als het dezelfde offerte betreft, en ja dan is het niet done meer" | `mail/notion-todo.mjs:163`; `migraties/606-offertewijziging.sql:2` |
| 28 en 30 oktober 2026 | niet genoemd | regel | Concepten niet meer meteen in Gmail maar als voorstel in Command; de klik zet ze in Gmail | `mail/notion-todo.mjs:204` (voor de offertewijziging: `mail/offertewijziging.mjs:227`, sinds 21 december 2026 bij mail-weging-en-concepten) |
| 29 oktober 2026 | Dennie | besluit | Eén vast bestaand label voor orders | `mail/notion-todo.mjs:29` |
| 4 november 2026 | Dennie | besluit | Teamticket in DZT Service in plaats van Linear: "Ja, ombouwen" | `mail/notion-todo.mjs:275` |
| 18 november 2026 | Dennie | gezegd | "En ook te checken als er nog to-do's of andere dingen via Notion lopen, wil ik niet. Het moet allemaal via de portal en dan met de MCP." | `mail/todo-db.mjs:2-3`; `migraties/1210-todo.sql:1-2`; `CLAUDE.md` (Kleine to-do's in PostgreSQL) |
| 3 december 2026 | niet genoemd | besluit | De koppelregel, keuze M1 in de root-`CLAUDE.md` "Mail aan projecten"; plan `plannen/mailclient-portaal-3dec.md` §3.2 | `mail/koppelregel.mjs:1-2`; `migraties/1345-mail-koppelregel.sql:1` |
| 4 december 2026 | Dennie | besluit | Projectnaam in het onderwerp telt: "ja eens" op een casus (naam niet overgenomen) | `mail/koppelregel.mjs:12` |
| 4 december 2026 | Dennie | besluit | Vaste aliassen van een project | `migraties/1359-project-alias-doc-geinstalleerd.sql:1-3` |
| 4 december 2026 | Dennie | besluit | Bijlagen: "Kopie in Drive" en "Team ziet bijlagen" | `mail/projectbijlage.mjs:1-2`; `migraties/1359-project-alias-doc-geinstalleerd.sql:14` |
| 4 december 2026 | Dennie | besluit | De mailregel in het projectlog en Werk project bij: "ja eens"; wie het ziet: "Alleen ik"; plan `plannen/mailclient-volwaardig-4dec.md` §4b | `mail/projectlog-regel.mjs:1`; `mail/projectvoorstel.mjs:1`; `migraties/1358-mail-projectlog.sql:1` |
| 5 december 2026 | Dennie | besluit | De duur van een werkblok leren: "Ja, zelf bijstellen" (L1) | `mail/planblok.mjs:17-18` |
| 10 december 2026 | Dennie | besluit | De mailronde: "Ja, volgens advies" op K1 tot en met K4; begint in de schaduw; aan alleen op zijn Ja | `mail/mailronde.mjs:2`; `migraties/1405-mail-ronde.sql:1`; `CLAUDE.md` (De mailronde: mail wordt projecttaak) |
| 15 december 2026 | niet genoemd | regel | Een todo met herinnering bij aankomst op kantoor | `mail/notion-todo.mjs:147` |
| 19 december 2026 | niet genoemd | regel | Alleen een mailronde zonder fout telt als ok (P1) | `server.mjs:1870`; `CLAUDE.md:3963` |

Verhuisd op 21 december 2026: twee regels over de offertewijziging (22 oktober 2026, de bug per gesprek; 23 oktober 2026, ook een mail aan de distributeur) staan sinds het besluit van Losseny van 21 december 2026 in de [herkomst van mail-weging-en-concepten](../mail-weging-en-concepten/herkomst.md), bij `mail/offertewijziging.mjs` (MLW-47 tot en met MLW-49).
