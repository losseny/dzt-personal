# Beveiliging: toetsen

**Module:** [Beveiliging](beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `beveiliging/toets.mjs` | ja (`package.json:18`); los met `npm run toets:beveiliging` (`package.json:20`) | Puur: versies vergelijken en werkdagen (`:12`); de lezers van de bronnen op de bestanden uit `beveiliging/fixtures/` (`:28`); de matchregel (`:40`). Tegen de database (`:73`): één update (`:80`); ophalen met een nep-fetch (`:119`); de schaduw zonder ticket (`:131`); binnen het tempo niet opnieuw ophalen (`:142`); de lijst in de schaduw (`:153`); software per apparaat (`:163`); de offerte zonder contract (`:174`); aan met tickets, niet dubbel (`:190`); belletje, mailvoorstel, technisch contact en dagmail (`:211-271`); My DZT (`:265`); de teammail (`:273`); de lijst voor het team en Nee (`:338`); de samenvatting zonder klant of apparaat (`:347`); de audit zonder namen (`:354`); uit: niets ophalen (`:358`) |
| `werk/toets.mjs`, `werk/toets-escalatie.mjs`, `klantportaal/toets-klantmail.mjs`, `klantportaal/toets-login.mjs`, `portaal/toets.mjs`, `kantoor/toets.mjs` | niet nagegaan | Noemen `beveiliging` volgens een zoekopdracht; niet gelezen, dus of ze iets van deze module dekken is `[onbekend]` |

`bouwpoort.json:9` heeft een regel voor `beveiliging/toets.mjs`; wat die regel betekent is niet nagegaan `[onbekend]`.

Wat de toetsen niet dekken, voor zover te zien in de gelezen kopregels: het scherm in een browser (`werk/scherm.js`, `portaal/portaal.js`); het script op de opdrachtregel (`beveiliging/bot.mjs:326-349`); de echte verzender: de toets geeft een nepverzender mee die `verstuurd` teruggeeft (`beveiliging/toets.mjs:215`, `beveiliging/toets.mjs:289`); de echte bronnen: de toets gebruikt een nep-fetch (`beveiliging/toets.mjs:119`). Het toetsbestand is niet regel voor regel gelezen; wat een blok precies beweert is `[onbekend]`.
