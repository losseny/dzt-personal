# Schil: offline en toestellen

**Module:** [Schil](schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Alles hieronder staat achter `portaal_offline` uit `/api/ik`, dus achter de flag `portaal.offline` (beginwaarde `false`, `migraties/1194-portaal-offline.sql:6`, `server.mjs:664`), behalve het wissen.

## Wat er op het toestel staat

- **De schakelaar en het account.** `dzt.off.aan` en `dzt.off.wie` in `localStorage`, gezet door `na` na een echt antwoord van `/api/ik` (`dzt-schil.js:405`).
- **Kopieën van antwoorden.** `dzt.off.k:<pad>` in `localStorage`: de tijd en het geschoonde antwoord van een `GET` op een pad dat de pagina noemde (`dzt-schil.js:315`, `dzt-schil.js:323`). Ook het antwoord van `/api/ik` zelf (`dzt-schil.js:406`).
- **Kennisartikelen.** Cache-opslag `dzt-kennis`: per gekozen artikel de tekst en de plaatjes; in `localStorage` alleen `dzt.off.kennis` (`dzt-schil.js:244-246`, `dzt-schil.js:268`, `dzt-schil.js:282`).
- **De schil.** Cache-opslag met de naam die de werker meegeeft (Home: `dzt-portaal-1`, Learning: `dzt-learning-1`) en het merkteken `dzt-portaal-aan` (`schilwerker.js:13`, `portaal/sw.js:29`, `learning/sw.js:10`).
- **Voorkeuren zonder vlag.** Thema, Rustig, de lichte stand, de stand van het menu en van de zijbalk (zie [flags en instellingen](flags-en-instellingen.md)).

## Wat er niet op het toestel komt

- Velden waarvan de naam past op `VERBODEN` (`dzt-schil.js:237`).
- Een antwoord boven 400000 tekens (`dzt-schil.js:316`).
- De hele lijst van de kennisbank (`dzt-schil.js:314`).
- Een pad dat de pagina niet noemde (`dzt-schil.js:313`).
- Een antwoord op `/api/` in de cache van de werker (`schilwerker.js:30`).

## Geen wachtrij in de schil

De schil heeft zelf geen wachtrij: de gedeelde `api` geeft bij schrijven zonder verbinding een fout met de tekst dat er niets is opgeslagen (`dzt-schil.js:439-440`). De wachtrijen zijn van de modules uren en werk-scherm; de schil laadt hun script en start het versturen (`dzt-schil.js:410-420`, SCH-37).

## Zonder verbinding

- Een `GET` valt terug op de kopie bij geen antwoord, bij een tijdgrens (8000 ms als er een kopie is), bij een antwoord zonder JSON, bij een afgebroken antwoord en bij status 502 tot en met 530 zonder JSON (`dzt-schil.js:435-438`, `dzt-schil.js:445-447`, `dzt-schil.js:454-456`, `dzt-schil.js:465`).
- De balk `Geen verbinding · stand van <tijd>` toont de oudste kopie in beeld (`dzt-schil.js:305`, `dzt-schil.js:329`).
- De pagina zelf komt uit de cache van de werker als het netwerk na 3000 ms niets gaf (`schilwerker.js:53-55`).
- Het zoekvenster werkt alleen met verbinding (`dzt-schil.js:1233`).

## Botsing en opruimen

- Een ander account op hetzelfde toestel: de kopieën en de kennisartikelen gaan weg voor er iets nieuws wordt bewaard (`dzt-schil.js:403`).
- De schakelaar uit op de server: alles onder `dzt.off.` gaat weg (`dzt-schil.js:402`).
- De server weigert een pad (403 of 404 als JSON): de kopie van dat pad gaat weg (`dzt-schil.js:351`, `dzt-schil.js:463`).
- Het account heeft geen toegang meer (403 op `/api/ik`): alles van `dztOffline` weg en `opslot.js` laden (`dzt-schil.js:350`, `dzt-schil.js:358-359`, `dzt-schil.js:463`).
- Vol: de oudste kopieën gaan weg tot het totaal past (`dzt-schil.js:319-322`); lukt schrijven toch niet, dan is er geen kopie (`dzt-schil.js:324`).
- Een kopie of artikel ouder dan 14 dagen telt niet (`dzt-schil.js:328`, `dzt-schil.js:339`, `dzt-schil.js:404`).
- Een kennisartikel waarvan het merkteken niet geschreven kan worden, wordt niet bewaard (`dzt-schil.js:370`).

## Toestellen

- **Beginscherm.** Command heeft `manifest.json` met `display: standalone` (`manifest.json:6`; het manifest hoort sinds 21 december 2026 bij de module command, CMD-46); de iconen zijn er in 180, 192 en 512 px (`iconen/maak-iconen.py:17`).
- **Geïnstalleerde app zonder herlaadknop.** De verversknop (SCH-32).
- **Telefoon of computer.** De stijl schakelt op 1081 px van kop en tabbalk naar het venster met zijbalk (`dzt-app.css:156-160`). Het deelmenu wordt alleen gebruikt op een toestel zonder muis (`dzt-schil.js:614`). Het zoekveld krijgt alleen met muis meteen de focus (`dzt-schil.js:1265`).
- **Zwak toestel.** De lichte stand (SCH-03).
