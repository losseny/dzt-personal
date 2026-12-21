# Command: verschillen tussen documentatie en code

**Module:** [Command](command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `CLAUDE.md:586`: `NIET_LOKAAL` is leeg (alles lokaal) | De lijst begint leeg (`app.js:5088`) en wordt daarna gevuld met reis, reisbijlage, urenvoorstel, vraag, feedback, ritvergoeding, de tussenstand van het Kantoor, moment, dag, dagtitels, routesteller en `open?vers` (`app.js:5090-5093`, `app.js:5332`, `app.js:6519`, `app.js:6976-6977`, `app.js:7043`, `app.js:7646`) |
| `CLAUDE.md:582`: een geslaagd `GET`-antwoord gaat per gebruiker naar IndexedDB | Op het portaal niet: `bewaarLokaal` stopt meteen (`app.js:5135`) |
| `CLAUDE.md:584`: de wachtrij is eigen uren, ritten, bonnen en notities | Ook notitievragen, het notitiedossier, het klantdossier, Klaar en Bak in DZT Mail en drie acties op een werkitem (`app.js:5097-5098`, `app.js:5340`, `app.js:6344`) |
| `CLAUDE.md:592`: synchroniseren elke 30 s zolang er iets wacht | Ook elke 30 s zolang de stand niet online is, ook zonder iets in de wachtrij (`app.js:6447`) |
| `CLAUDE.md:591`: een weigering is 4xx of 5 keer 5xx | Ook 429 telt als opnieuw proberen (`app.js:6385`) |
| Commentaar `app.js:265`: zonder hash begint de eigenaar op Je dag | Code en commentaar op `app.js:266` en `app.js:381-383`: wie `cc.eigenaar` heeft begint op Open (`#vandaag`) |
| Commentaar `app.js:5140-5142`: `uitKopie` geeft null bij een kopie ouder dan 12 uur | Klopt met `app.js:5151`; de rest van de app gebruikt 14 dagen (`app.js:5147`). De twee termijnen staan naast elkaar (zie [knelpunten](knelpunten.md)) |
| Commentaar `app.js:80-82`: het gesprek met Chief blijft voor de voorstellen die op zijn Ja wachten | Op het startscherm wordt het gesprek neergezet zonder opener (`app.js:7342`) en zonder snelle vragen (`app.js:7345`); of de voorstelkaarten in het gesprek verschijnen is niet gelezen `[onbekend]` |
| `CLAUDE.md:997-1004` (Je dag, 20 oktober 2026): de ochtendkaart wordt Je dag met samenvatting, Let op en Misschien vergeten | De kaart (`jeDag.blok`) wordt alleen nog getekend via het oude Vandaag en de opener (`app.js:6839`, `app.js:7923`, `app.js:10120`), die niet meer in beeld komen (`app.js:366-367`, `app.js:7342`) |
| Commentaar `sw.js:1` en de standaardtitel van een melding: "DZT Uren" | De app heet DZT Command (`manifest.json`, `index.html:4`, `CLAUDE.md:597`); de standaardtitel in `sw.js:91` is "DZT Uren" |
| `toets.mjs:2654`: commentaar "alles offline met sync" bij de toets `const NIET_LOKAAL = [];` | De toets slaagt op de lege start, terwijl de lijst later gevuld wordt (eerste rij) |

Niet als verschil gevonden in de gelezen secties: het doorsturen naar het portaal (`docs/command-naar-portaal-19dec.md` tegenover
`app.js:117-143`), de servicewerker (`CLAUDE.md:580` tegenover `sw.js`), het klaarzetten (`CLAUDE.md:587` tegenover `app.js:5277-5314`)
en de autostand (`CLAUDE.md:1577-1590` tegenover `jedag.js:721-773`).
