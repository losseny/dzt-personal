# Uitrol en bewaking: herkomst

**Module:** [Uitrol en bewaking](uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 30 september 2026 | `[onbekend]` | waarneming | Bij een koude start waren de geheimen onleesbaar: aanmelding S4U kan niet bij DPAPI. Daarom de taak met aanmelding met wachtwoord | `scripts/taak-uren.ps1:4-5` |
| 9 oktober 2026 | `[onbekend]` (review) | waarneming | `backup.mjs` is een kopie van de back-up van een ander systeem "met review"; eerst wissen liet bij een open bestand een halve dagmap achter, daarom de wissel met hernoemen | `backup.mjs:1-2`, `backup.mjs:52-54`; `scripts/taak-uren.ps1:25-26` |
| 12 oktober 2026 | `[onbekend]` | besluit | Fase 0B: de back-up gaat versleuteld naar Google Drive | `CLAUDE.md:46` |
| 12 oktober 2026 | `[onbekend]` | waarneming | De server draait als taak in een andere aanmeldsessie en is vanuit een terminal niet te stoppen; daarom de terugval via de taak | `herstart.mjs:14`; `CLAUDE.md` (Dienst, back-ups en Claude) |
| 14 oktober 2026 | Dennie | regel | Toetsen en uitrollen "na 158 toetsruns en 8 herstarts op één middag": alleen in een eigen worktree werken; productie heeft nooit ongecommit werk | `CLAUDE.md:78-81` |
| 29 oktober 2026 | `[onbekend]` | waarneming | Het netwerk was om 03:30 even weg en de Drive-kopie mislukte; sindsdien telt dat als mislukt met elk uur een nieuwe poging | `backup.mjs:47`, `backup.mjs:320` |
| 17 november 2026 | Dennie | besluit | "8 ja versie beheer": migraties krijgen een terugdraaiscript | `db.mjs:64` |
| 18 november 2026 | Dennie | gezegd | "backuppen naar google drive elke 4 uur op een effectieve manier" | `backup.mjs:32`; `CLAUDE.md:175-176` |
| 18 november 2026 | Dennie | gezegd | "ik wil het klantenportaal niet via Cloudflare doen ... gewoon een HTTPS met eigen login en 2FA" en "geef me gewoon een volledig beveiligde verbinding zonder Cloudflare" | `voordeur/LEESMIJ.md:3-4` |
| 20 november 2026 | Dennie | besluit | De code buiten de machine: "Jazeker"; "plannen ook meenemen" | `backup.mjs:204`, `backup.mjs:220` |
| 20 november 2026 | Dennie | besluit | "uitrollen bundelen ja maar dat mag dan 2x per dag"; de tijden koos Claude | `CLAUDE.md:82-86` |
| 20 november 2026 | `[onbekend]` | waarneming | De taak `DZT Uren` startte niet meer (`schtasks /run` gaf SUCCESS en er gebeurde niets); de herhaling op de opstarttrigger werkte niet | `wachter.mjs:3`, `scripts/taak-uren.ps1:47-48` |
| 21 november 2026 | Dennie | gevraagd | "kunnen we een tool maken die dit checkt en automatisch fixed als er issues zijn" | `wachter.mjs:1-2`; `CLAUDE.md` (De wachter) |
| 25 november 2026 | `[onbekend]` | waarneming | De dump in één buffer liet de server crashen met "Array buffer allocation failed"; daarna versleutelen in stukken | `backup.mjs:83-84` |
| 30 november 2026 | Dennie | gevraagd en besluit | "een portal monitoring ... die mij een mail stuurt als de werking degraded of langzaam is? (En automatisch misschien apps en processen pauzeert?)"; op de keuzes "1 c en 2 c, portal speed gaat voor en als iets structureel een issue is, dan wil ik dat ook zien" | `wachter.mjs:9-11` |
| 30 november 2026 | Dennie | gezegd | "portal en building nooit afsluiten" | `wachter.mjs:16`, `wachter.mjs:79` |
| 30 november 2026 | Dennie | gevraagd | "Kan je de mail mooier en duidelijker maken? Als een echt system rapport" | `wachter.mjs:169` |
| 30 november 2026 | Claude | regel | De drempels in `GRENS` koos Claude | `CLAUDE.md:3384` |
| 1 december 2026 | Dennie | gezegd | Een uitrolmoment om 08:00 erbij: "zo'n herstart ook om 8 uur 's ochtends ... Het portaal wordt daarna gebruikt en niet ervoor" | `CLAUDE.md:83-84` |
| 1 december 2026 | Dennie | gevraagd | Bewaking van de AI-login: "Okay wel goeie om daar ook een monitoring en email op te zetten?" | `wachter.mjs:116-117` |
| 3 december 2026 | `[onbekend]` | waarneming | De gezondheidsroute antwoordde altijd ok, ook zonder database; sindsdien met de database erbij | `server.mjs:1303-1304` |
| 3 december 2026 | `[onbekend]` | waarneming | Het adres van het portaal geeft ook zonder tunnel een 302; de wachter meet daarom het adres van het klantportaal | `wachter.mjs:308` |
| 3 december 2026 | `[onbekend]` | waarneming | De hele dump van Drive in het geheugen paste niet goed; daarna als stream naar schijf | `herstelproef.mjs:132` |
| 15 december 2026 | Dennie | besluit | Het portaal wordt door Claude en Codex gebouwd; daaruit het slot op productie (S3) | `productieslot.mjs:1-2`; `CLAUDE.md:117-130` |
| 16 december 2026 | Dennie | gezegd | "ChatGPT met rust laten" | `wachter.mjs:43` |
| 20 december 2026 | `[onbekend]` | regel | Verbeterpunten 7 (signalen en externe controle), 8 (factuurback-up), 21 (log zonder inhoud), 25 (uitrollen met terugval), 27 (ontsleutelen in stukken), 28 (GitHub-push) en 47 (opruimen); het plan `plannen/verbeterpunten-20dec.md` staat niet in de repo | `uitrol.mjs:1`, `wachter.mjs:20`, `backup.mjs:232`, `herstart.mjs:65`, `backup.mjs:110`, `backup.mjs:265`, `scripts/opruimen.mjs:1` |
