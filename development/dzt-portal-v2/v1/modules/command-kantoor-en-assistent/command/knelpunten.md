# Command: knelpunten

**Module:** [Command](command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

1. **Eén bestand voor bijna alle schermen.** `app.js` heeft 10624 regels met schermen van bijna elk domein en het geraamte ertussen;
   `index.html` heeft een stijlblok van ruim 1800 regels voor al die schermen (`index.html:6-1849`). De offline-haken van andere modules
   staan verspreid door het bestand (`app.js:5340`, `app.js:5361`, `app.js:6344-6359`, `app.js:7655`).
2. **De eigenaar herkend aan een vast e-mailadres.** `isEigenaar` en `doelOpPortaal` vergelijken met een adres in de code
   (`app.js:132`, `app.js:3124`; ook `server.mjs:316`; namen niet overgenomen). Een ander adres verandert wat de eigenaar ziet.
3. **Twee toetsen voor "eigenaar".** Het beginscherm kijkt alleen naar `cc.eigenaar` (`app.js:383`), het menu, Alles en de tabbladen naar
   `isEigenaar()` met het e-mailadres (`app.js:240`, `app.js:3124-3135`). Iemand met `cc.eigenaar` en een ander adres begint op het
   startscherm zonder dat Open in zijn menu staat. Of zo'n account bestaat, is `[onbekend]`.
4. **Namen in de code.** Collega's voor de knop Naar en in de spraaklijst, klantnamen in de spraaklijst, een collega in Alles
   (`jedag.js:101`, `jedag.js:807-808`, `app.js:554`, `app.js:9940`; namen niet overgenomen). Het gedrag van Naar en van de
   spraakcorrectie hangt aan die namen.
5. **Drie lijsten van schermen.** Het menu (`app.js:236-261`), Alles (`app.js:528-576`) en op het portaal de tabel `portaalPlek`
   (`app.js:117-122`) plus het menu van `dzt-schil.js` (niet gelezen). Een nieuw scherm moet op meer plekken.
6. **Twee termijnen voor dezelfde kopie.** Een kopie telt 14 dagen (`app.js:5147`), maar het startscherm en Open tekenen eerst alleen uit
   een kopie tot 12 uur (`app.js:5151`).
7. **Offline alleen op app., terwijl app. naar het portaal doorstuurt.** Op het portaal bewaart Command niets en registreert hij geen
   servicewerker (`app.js:5135`, `app.js:6466`); app. stuurt met verbinding en een lege wachtrij door (`app.js:136-143`). Wat er op het
   portaal gebeurt met een wijziging zonder verbinding (de database is niet gekozen, `app.js:5104`) is niet nagegaan `[onbekend]`.
8. **Code die niet meer in beeld komt.** `toonVandaag` (`app.js:366-367`, `app.js:7834`), het vrije gesprek (`GEEN_CHAT`, `app.js:84`),
   de Je dag-kaart (`jedag.js:12-76`; sinds 21 december 2026 module vandaag-en-dag, VND-60) en `vang` (`app.js:7386-7404`) staan er nog en worden niet getoond of alleen via het gesprek
   gebruikt.
9. **Oude namen.** De database op het toestel heet `dzt-uren-<id>` (`app.js:5113`) en een melding zonder titel heet "DZT Uren"
   (`sw.js:91`).
10. **Een toets die de vorm toetst, niet de inhoud.** `toets.mjs:2655` eist de tekst `const NIET_LOKAAL = [];`; welke paden later op de
    lijst komen, toetst niets. Ook het menu, de router, de wachtrij, het synchroniseren en het doorsturen naar het portaal hebben geen
    toets in de gelezen delen (zie [toetsen](toetsen.md)).
11. **Staat in het geheugen.** De set `uitCache` in de servicewerker (`sw.js:24-26`), het tijdstip van de tellers (`app.js:348`) en de
    stand van de rit, de plek en naar huis (`app.js:7021`, `app.js:7097`, `app.js:7128`) gaan verloren bij een herstart; volgens het
    commentaar is dat bewust voor `uitCache`.
12. **Uitloggen alleen met een eigen Google-sessie.** Via Access is er geen knop (`app.js:321`); de lokale kopie blijft dan op het toestel
    tot een andere gebruiker inlogt of de kopie verloopt. Of dat op gedeelde toestellen voorkomt, is `[onbekend]`.
13. **Het startscherm hangt aan veel bronnen van andere modules.** `/api/open`, `/api/moment`, `/api/dag`, `/api/reis`, `/api/denktank`,
    `/api/fit`, `/api/onderweg`, `/api/afstand`, `/api/naarhuis`, `/api/tegel`, `/api/lijst`, `/api/kantoor` (`app.js:6978`,
    `app.js:7057`, `app.js:7115`, `app.js:7136`, `app.js:7168`, `app.js:7487`, `app.js:7583`). De opening laat een regel weg als een bron
    ontbreekt (`jedag.js:179`).
14. **`werklijst-toets.mjs` staat in de hoofdmap bij Command, maar toetst `mailweergave.js`** (`werklijst-toets.mjs:1-5`), dat bij
    mail-kern hoort.
15. **Het manifest start op `/`, ook voor Command op het portaal.** `start_url`, `scope` en `id` zijn `/` (`manifest.json:4-5`,
    `manifest.json:30`) en de server past ze niet per adres aan, anders dan bij `/werk.webmanifest` (`server.mjs:1597-1601`). Op het
    portaal draait Command op `/command` (`server.mjs:1587`) en is `/` de portaalpagina (`server.mjs:1586`). Wat een toestel daar
    installeert of opent, is niet nagegaan `[onbekend]`.
