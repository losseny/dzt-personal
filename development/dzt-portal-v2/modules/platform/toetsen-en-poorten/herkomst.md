# Toetsen en poorten: herkomst

**Module:** [Toetsen en poorten](toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| `[onbekend]` (de opdracht volgt op de inventarisatie van 12 oktober 2026) | Dennie (in de opdracht genoemd als `owner`) | regel | `toets.mjs` begon als de toets van fase 0B met de eisen FUND-01 tot en met FUND-09; daarna kwamen de regressies van fase 1 en 2 erbij | `toets.mjs:1`; `docs/fase-0b-opdracht.md:3-8`, `docs/fase-0b-opdracht.md:58-66` |
| 14 oktober 2026 | `[onbekend]` (in de bron: "melding Pand-sessie") | waarneming | `initdb` per run zette ongeveer 1.800 bestanden in de tijdelijke map die de virusscanner allemaal scande, samen 100% processor. Daarna één blijvend toetscluster met per run een eigen database | `toetsdb.mjs:2-6`; `mail/toets.mjs:2` |
| 14 oktober 2026 | Dennie | regel | "Toetsen en uitrollen", na 158 toetsruns en 8 herstarts op één middag: per commit alleen de toets van de eigen module; de hele keten één keer, vlak voor het samenvoegen | `CLAUDE.md:78-80` |
| 15 oktober 2026 | `[onbekend]` | waarneming | Een gelijktijdige run kreeg fout 42501 op het schema `public` doordat de overname ook databases van andere runs verhing; daarna het advisory lock in de hoofdtoets | `toets.mjs:38-40` |
| 20 oktober 2026 | `[onbekend]` | regel | Toetsen en de proefserver draaien met een lagere prioriteit dan de echte server | `toetsdb.mjs:95-96` |
| 27 oktober 2026 | `[onbekend]` | regel | Een migratienummer mag vier cijfers hebben vanaf 1000 | `db.mjs:44` |
| 30 oktober 2026 | `[onbekend]` | regel | "Datumbommen": hulpfuncties in de hoofdtoets voor vaste datums die met de echte klok samenspelen | `toets.mjs:216-217` |
| 20 november 2026 | `[onbekend]` | waarneming en regel | Vier ketens tegelijk uit verschillende sessies en werkmappen zetten de processor op 99%; het portaal werd traag en een toets viel om op een time-out van de database. Daarna één volle keten tegelijk | `toets-slot.mjs:1-3` |
| 27 november 2026 | Dennie | gezegd | "zorg wel dat SQL injection bullshit niet mogelijk is". Daarna de SQL-poort, stap 3 van het plan `plannen/sql-injectie-27nov.md` | `sql-poort.mjs:1`; `CLAUDE.md:14-18` |
| 20 december 2026 | `[onbekend]` | regel | Verbeterpunt 24: de SQL-poort keurt ook SQL die eerst in een variabele staat | `sql-poort.mjs:8-9`; `CLAUDE.md:18-19` |
| 20 december 2026 | `[onbekend]` | regel | `npm audit --audit-level=critical` als tweede stap van `toets:keten` | `CLAUDE.md:20-22` |
| 20 december 2026 | `[onbekend]` | regel | Verbeterpunt 46a: het sjabloon, omdat elke toets alle migraties opnieuw draaide | `toetsdb.mjs:9-13`; `db.mjs:98-99` |
| 20 december 2026 | `[onbekend]` | regel | Verbeterpunt 46b: de volle keten als runner met de tijd per stap | `toets-keten.mjs:1-2` |
| 20 december 2026 | `[onbekend]` | regel | Verbeterpunten 46c, d en e: de bouwpoort (migratienamen, terugdraaien, datumbommen) | `bouwpoort.mjs:1-7` |
| 20 december 2026 | `[onbekend]` | regel | Verbeterpunt 46f: Node vastgezet op de hoofdversie van productie | `toets-keten.mjs:18` |
| 20 december 2026 | `[onbekend]` | waarneming | Gemeten duur van de keten voor en na het sjabloon | `docs/handboek/uitrollen.md:53` |

De lijst met verbeterpunten waar de nummers 24 en 46 uit komen, is in de repo niet gevonden (gezocht op `verbeterpunt` in `docs/`, `CLAUDE.md` en `AGENTS.md`; alleen de verwijzingen zelf). Het plan `plannen/sql-injectie-27nov.md` staat niet in de repo.
