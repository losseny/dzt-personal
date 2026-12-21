# Beveiliging: herkomst

**Module:** [Beveiliging](beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 10 december 2026 | niet overgenomen | waarneming | De aanleiding: iemand vroeg zelf om de .NET-update van 8 december 2026 (naam niet overgenomen) | `migraties/1435-securitybot.sql:1-2`; `CLAUDE.md` (De securitybot), regel 3700 |
| 14 december 2026 | Dennie | besluit | "Ja, volgens advies" op de keuzes K1 tot en met K7 van het plan | `beveiliging/bot.mjs:2`; `migraties/1435-securitybot.sql:2` |
| 14 december 2026 | Dennie | gevraagd | De vervolgstap moet meteen helder zijn: "wat, op welke server, wie, wanneer, hoe lang, met of zonder contract" | `beveiliging/match.mjs:197`; `migraties/1435-securitybot.sql:2-3` |
| 14 december 2026 | `[onbekend]` (keuze K1 uit het plan) | besluit | Bronnen: MSRC, CVE.org en CISA KEV; geen pagina's van fabrikanten uitlezen | `beveiliging/bronnen.mjs:2-3` |
| 14 december 2026 | Claude | regel | De vaste minuten per apparaat in de raming zijn "door Claude gekozen" | `beveiliging/match.mjs:183` |
| 14 december 2026 | Dennie | gevraagd | "Kan je dit koppelen naar de portal? die een melding of mail verstuurd als er een beveiligings update gedaan moet worden bij klanten"; op de vragen: "Hele team" en "Eén dagmail" | `beveiliging/melding.mjs:2-3`; `migraties/1445-securitybot-melding.sql:1-2` |
| 14 december 2026 | Dennie | gezegd | "ja maak maar een dagmail met taken ... en een mail te sturen naar niet care klanten" | `beveiliging/bot.mjs:335`; `beveiliging/melding.mjs:8` |
| 14 december 2026 (avond) | Dennie | besluit | "Zeker, technisch contact op de klantkaart. ... En eigen schakelaar. Zeker doen." en "Het team gaat uiteindelijk kijken naar welke klanten we wat gaan sturen" | `migraties/1460-securitybot-voorstel-uit.sql:2-3`; `beveiliging/melding.mjs:122` |
| 14 december 2026 | Dennie | gezegd | "Het tabblad beveiliging bij My DZT is ook een hele slimme" | `klantportaal/scherm.js:410` |
| 14 december 2026 | `[onbekend]` | regel | RustDesk als fabrikant: alleen op een toegangsregel met die naam, zonder versie, dus altijd waarschijnlijk | `beveiliging/match.mjs:29`; `CLAUDE.md` (RustDesk als toegang op afstand), regel 3786 |
| 15 december 2026 | Dennie | besluit | De mail aan de klant in de opmaak van de template: hij koos "optie 2" | `beveiliging/melding.mjs:92` |
| 15 december 2026 | Dennie | gezegd | "ik heb geen idee voor welke klant of partner dit nu is"; daarna de klantnaam in het onderwerp en op de kaart in Command | `beveiliging/melding.mjs:100`; `mail/stapel.mjs:282` |
| 15 december 2026 | Dennie | besluit | "ja, maak een vaste teammail ook aan", op het voorstel "bij een nieuwe kritieke update één mail aan het team, met een knop Plan in" | `beveiliging/melding.mjs:173-174`; `migraties/1485-securitybot-teammail.sql:1-2` |
| 17 december 2026 | Dennie | besluit | "alleen nog 1 malig 1 ticket met dat er een nieuwe update moet worden gemaakt": één ticket per update in plaats van per klant per melding | `beveiliging/bot.mjs:149`; `CLAUDE.md` (De securitybot), regels 3718-3723 |
| 18 december 2026 | Dennie | besluit | "volgens advies": tickets van de securitybot gaan niet langs de trappen van de escalatie | `werk/escalatie.mjs:17-18` |

Het plan waar de code naar verwijst (`plannen/securitybot-14dec.md`, `beveiliging/bot.mjs:2`) staat niet in de repo; de inhoud van de keuzes K1 tot en met K7 is alleen bekend voor zover de code en `CLAUDE.md` ze noemen.
