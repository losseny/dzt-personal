# Command: open vragen en niet onderzocht

**Module:** [Command](command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens (de eigenaar of de opdrachtgever van dit onderzoek)

1. Wordt `app.dztechnologies.dev` nog gebruikt? Wanneer gaat het uit? Het commentaar zegt dat dat het woord van de eigenaar is
   (`app.js:123`, `docs/command-naar-portaal-19dec.md:35`).
2. Komt het gesprek met Chief in Command terug, of mag de code achter `GEEN_CHAT` weg (`app.js:78-84`)?
3. Is `toonVandaag` (`app.js:7834`) nog nodig? En de Je dag-kaart in `jedag.js` (`jedag.js:12-76`)?
4. Hoort `jedag.js` bij Command of bij vandaag-en-dag? De toetsen staan in `vandaag/` en twee functies worden door Je dag (`#dagbeeld`)
   gebruikt (`app.js:3623`, `app.js:3684`). Beantwoord: besluit Losseny, 21 december 2026 (*"alles klopt"*): `jedag.js` hoort bij vandaag-en-dag.
5. Welke accounts hebben in productie `cc.eigenaar` (zie knelpunt 3)?

## Buiten de code

6. Opent Command nog op `uren.dztechnologies.dev`? De pagina heeft een melding voor dat adres (`app.js:6429-6431`), maar de host laat op de
   server alleen de paden van de Uren-app door (`server.mjs:1334-1336`).
7. Hoeveel toestellen hebben nog een lokale kopie of een wachtrij op app.? Die blijven daar staan zolang de eigenaar niet doorgestuurd wordt
   (`app.js:138`).
8. Staat Command in productie als app op het beginscherm van toestellen? Vanaf welk adres? Wat een toestel doet met het manifest als
   Command op `/command` op het portaal draait, is niet nagegaan (zie knelpunt 15; `manifest.json:4-5`, `server.mjs:1587`).

## Niet onderzocht

- De inhoud van de schermfuncties in `app.js` (horen bij andere modules), `praatBlok` en `assistent` (`app.js:6520-6957`), `toonVandaag`,
  het Kantoor (`app.js:9900-10624`).
- `dzt-schil.js` (het menu van het portaal), `zoek/scherm.js`, `locatie/scherm.js`, `inbox.js`.
- `docs/onderzoek-offline.md`, `docs/ontwerp-je-dag.md`, `docs/dzt-stijl-norm.md`; `CLAUDE.md:2255` (het portaal offline, fase 2).
- Het tweede slot op het portaal (`isFitEigenaar`, `portaalLeesMag`, `server.mjs:1550`) en de server achter `/api/moment` en `/api/open`.
- Welke blokken van `vandaag/toets.mjs` en `vandaag/toets-moment.mjs` precies welke functie van `jedag.js` dekken (alleen de koppen).
- De opmaak in `index.html` buiten de koppen van de blokken.
