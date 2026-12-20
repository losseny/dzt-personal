# Schil: toetsen

**Module:** [Schil](schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `huisstijl/toets.mjs` | ja (`package.json:18`); los met `npm run toets:huisstijl` (`package.json:160`) | Zes blokken: de vaste kopieën gelijk aan `bron.json` en de mailblokken gelijk aan het sjabloon (`huisstijl/toets.mjs:22`); de keuring van vorm en inhoud (`:36`); de HTML (`:84`); `controle.py` op gemaakte PDF's (`:99`); een echte PDF, overgeslagen en gemeld als er geen browser is (`:127`, `:260`); de koppeling: de vlag begint uit, de drie tools, alleen de maker en de eigenaar, `vervangt` alleen van jezelf, de daglimiet, finance nooit, het pad op het portaal, de audit zonder inhoud en migratie 1340 heen en terug (`:152`) |
| `portaal/toets.mjs` | ja (`package.json:18`) | Van de schil: de deellink met `?naar=` (`portaal/toets.mjs:54`); de lichte stand in `dzt-schil.js` en `dzt-app.css` (`:107`, `:122`); `dztOffline` zonder browser (`:125`), met de kennisartikelen (`:232`), de terugval in `api` (`:348`), de aanroepen in Home, Learning, Service en Uren (`:397-401`), Sales en Marketing bewaren nooit iets (`:413`), `opSlot` (`:444`); `schilwerker.js` (`:462-481`); de datumkiezer (`:533`); de snelle ticketinvoer (`:555`); de regels naar `/command` in het menu (`:618`) |
| `volgende/toets.mjs` | ja (`package.json:18`) | `dztKleur` (`volgende/toets.mjs:11`) |
| `sales/toets.mjs` | ja (`package.json:18`) | Het gedeelde blok `h`, `vul`, `toast`, `api` en de sleutel bij elke wijziging (`sales/toets.mjs:17`, `:63`, `:140`); klassen in `dzt-app.css` (`:108`) |
| `orders/toets.mjs` | ja (`package.json:18`) | Het portaalmenu: Sales alleen met `command`, de groepen (`orders/toets.mjs:395-402`) |
| `toets.mjs` | ja (`package.json:18`) | De drie iconen en het manifest (`toets.mjs:2571-2574`); het herladen van Command (`toets.mjs:3002-3003`) |
| `kantoorscherm/toets.mjs`, `marketing/toets.mjs`, `werk/toets-partner.mjs`, `werk/toets-offline.mjs`, `urenmcp/toets.mjs` | ja (`package.json:18`) | Of `dzt-app.css`, `dzt-schil.js`, `logo-wit.png` en een icoon op hun adres bereikbaar zijn of juist niet (`kantoorscherm/toets.mjs:214`, `marketing/toets.mjs:101`, `werk/toets-partner.mjs:190`, `werk/toets-offline.mjs:192`, `urenmcp/toets.mjs:64`) |

De toetsen van de schil werken zonder browser: ze lezen de bron als tekst, knippen een blok tussen twee markeringen uit (bijvoorbeeld `/* dzt-datum begin */` en `/* dzt-datum eind */`, `dzt-schil.js:101`, `dzt-schil.js:214`) en draaien dat in een nagebootste omgeving, of ze zoeken of een regel letterlijk in de bron staat (`portaal/toets.mjs:59-61`, `portaal/toets.mjs:130`, `portaal/toets.mjs:394`).

## Wat de toetsen niet dekken, voor zover te zien

Gezocht in de toetsbestanden op de naam van het onderdeel, zonder treffer: de tijdregel van het thema en de keuzeknoppen (`dztThema`), Rustig (`dzt-rustig`), de bevestiging en de tekstvraag (`dztBevestig`), de avatar (`dztAvatar`), getallen die oplopen (`data-tel`), het feedbackvenster (`portaal-fb`, `dztFbFase`), de check-in (`dztCheckin`), het zoekvenster (`zoekVenster`), het ticketvenster (`dztTicket`), de tellers (`dzt-mailteller`), de knoppen Volgende, Chat en Verversen (`portaal-volgende`, `portaal-chat`, `portaal-ververs`), `dztSecties`, het sectiemenu (`sectiemenu`), het inklapbare menu (`zij-klap`), de link op de oude adressen (`naar-portaal`), `iconen/maak-iconen.py` en `huisstijl/stijl-cli.mjs`.

Niet gelezen: de toetsbestanden regel voor regel. Van `huisstijl/toets.mjs` zijn de kop, de koppen van de blokken en de regels 152-160, 200-215 en 240-258 gelezen; van `portaal/toets.mjs` de regels die op de namen van de schil zoeken oplevert. Wat een blok precies beweert is voor de rest `[onbekend]`.
