# Werk-scherm: herkomst

**Module:** [Werk-scherm](werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 29 oktober 2026 | `[onbekend]` | besluit | DZT Werk fase 1 op `service.dztechnologies.dev`: Mijn werk, Open, Zoeken en het ticket, alleen lezen plus uren tot de overstap; dezelfde schil ook op `app.dztechnologies.dev/werk` | `werk/scherm.js:1-5`; `docs/werk-fase1-dennie.md:1-30`; plan `plannen/dzt-werk-plan-29okt.md` (buiten de repo) |
| 29 oktober 2026 | `[onbekend]` | besluit | `projecten.dztechnologies.dev`: dezelfde schil en routes met een eigen Access-app; alleen het startscherm verschilt | `server.mjs:245-246`, `werk/scherm.js:272` |
| 29 oktober 2026 | Dennie | gezegd | "per portaal of functie mag je best een ? in de hoek doen" (de ? met de uitleg) | `werk/scherm.js:4772` |
| 30 oktober 2026 | Dennie | besluit | `service.` in plaats van `support.` ("Dennie koos service.") | `server.mjs:247`, `werk/scherm.js:274` |
| 30 oktober 2026 | Dennie | gezegd | "vanaf de learning wel weer terug kunnen naar ander scherm in de app.dztechnologies.dev" (Naar Command) | `werk/scherm.js:54-55` |
| 31 oktober 2026 | `[onbekend]` | besluit | DZT-style stap 8: tabbalk en lade op de telefoon, zijbalk op de computer, uit één lijst; lijniconen; Naar Command onderin | `werk/scherm.js:4947-4948`, `werk/scherm.js:12`, `werk/scherm.js:56`, `werk/werk.html:10` |
| 4 november 2026 | `[onbekend]` | waarneming | Kliktest: Terug op een ticket gaat naar het scherm waar je vandaan kwam | `werk/scherm.js:269` |
| 4 november 2026 | `[onbekend]` | besluit | De ? rechtsboven ("Hoe werkt het?") in plaats van een blok, Volgende in de kop; plan `plannen/overzicht-per-module-3nov.md` §7 | `werk/scherm.js:4961-4962` |
| 5 november 2026 | `[onbekend]` | waarneming | QA: een project, klant of gesprek dat niet bestaat, is geen uitgezette module | `werk/scherm.js:5021` |
| 5 november 2026 | Dennie | gezegd | "naast de popup klik dat ik verwacht terug te gaan" (een tik buiten het blad sluit het) | `werk/scherm.js:5055` |
| 11 november 2026 | Dennie | besluit | "we moeten sowieso offline kunnen werken, vooral fotos maken, notes maken en documentatie aanpassen": kopie per project, wachtrij, servicewerker | `werk/offline.js:2`, `werk/sw.js:1-2`, `server.mjs:1222` |
| 11 november 2026 | `[onbekend]` | besluit | Delen naar DZT vanaf Android via `share_target` | `werk/scherm.js:4970-4971` |
| 13 november 2026 | Dennie | besluit | Delen per taak of ticket; "hij koos: link delen met een collega" | `werk/scherm.js:45` |
| 13 november 2026 | `[onbekend]` | waarneming | Feedback 14: alleen sluiten als ook buiten het blad werd ingedrukt | `werk/scherm.js:5056` |
| 15 november 2026 | `[onbekend]` | besluit | Markdown veilig tonen, alleen DOM-elementen | `werk/scherm.js:223-224` |
| 17 november 2026 | `[onbekend]` | waarneming | Melding 4 "Kan de ticket niet goed delen": delen via `dztDeel` met `?naar=` | `werk/scherm.js:48-49` |
| 17 november 2026 | Dennie | besluit | "Beide doen" op het onderzoek met zes zwakke plekken: de wachtrij hersteld (fase 1), migratie 1193 | `CLAUDE.md:2216-2221` |
| 17 november 2026 | Dennie | besluit | "Beide doen. Maar niet alleen uren, alles offline": het portaal offline (fase 2), migratie 1194, eerst alleen de eigenaar | `migraties/1194-portaal-offline.sql:1-4`, `CLAUDE.md:2255-2263` |
| 19 november 2026 | Dennie | besluit | "ja 14 dagen": een kopie telt 14 dagen na de laatste keer van de server; projecten verversen bij elke start | `werk/offline.js:134-135`, `CLAUDE.md:2306-2308` |
| 19 november 2026 | `[onbekend]` | regel | Geen actief account meer: de kopieën van het toestel weg | `werk/scherm.js:101` |
| 20 november 2026 | Dennie | besluit | "Ja, bouw fase A" (veldwerk op tablet): geen IP's, toegangsregels en kabels op het toestel; per persoon `portaal.offline.account:<id>`. Of een engineer offline de IP's van zijn project mag hebben, is een open vraag voor hem | `CLAUDE.md:2393-2402`, `werk/offline.js:27`, `werk/offline.js:50` |
| 25 november 2026 | `[onbekend]` | waarneming | Schermreview A5: elk scherm een eigen tabtitel | `werk/scherm.js:4999` |
| 4 december 2026 | `[onbekend]` | waarneming | Feedback 35: Weggooien op de timerkaart (getoetst in `werk/toets-offline.mjs`) | `werk/scherm.js:293`, `werk/toets-offline.mjs:124-125` |
