# Command: toetsen

**Module:** [Command](command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `toets.mjs:2569-2617` | ja | `sw.js`: iconen, manifest (alleen de naam en een `maskable` icoon, `toets.mjs:2573-2574`), de drie push-luisteraars, `/api/` en `sw.js` nooit via de cache, netwerk eerst, de klok van 3 s, één bron per pagina, elke navigatie buiten `/` één keer |
| `toets.mjs:2618-2653` | ja | `api()` en `zonderServer()` uit `app.js` in een nagebootste pagina: gateway-fouten, eigen fouten, `/api/ik` op een eigen en een gedeeld toestel, 401 en omleiding; de start naar de inlogpagina |
| `toets.mjs:2654-2655` | ja | `NIET_LOKAAL`, `OVERLAY` en `KLAARZETTEN` bestaan (letterlijk `const NIET_LOKAAL = [];`) |
| `toets.mjs:2656-2674` | ja | ETag en 304 op `/app.js`; `/jedag.js` geserveerd, in de schil van `sw.js` en vóór `app.js` in `index.html`; segmentknoppen 44 px |
| `toets.mjs:2997-2999` | ja | Scripts in `index.html` en in `VOORAF` van `sw.js`; sales-schermen vóór `app.js` |
| `toets.mjs:3029` | ja | Laadt `werklijst-toets.mjs` |
| `werklijst-toets.mjs` | nee als los bestand; wel via `toets.mjs:3029` | De werklijst-logica in `mailweergave.js` (veeg, Focus, groepen, eindstaat, concept, knoppen, brief); hoort bij mail-kern |
| `vandaag/toets.mjs:1293-1312` | ja | Het deel over de pagina van Command: `nietNu` in `praatBlok` van `app.js`, de ruimte onder de laatste ballon en de plakkende momentkaart in `index.html`. De rest van de toetsen van `jedag.js` staat bij [vandaag-en-dag](../vandaag-en-dag/toetsen.md) |
| `portaal/toets.mjs:39` | ja | `GET /app.js` en `GET /sw.js` staan niet in `portaalEigenaarMag` |

De inventaris zegt "nee" voor `werklijst-toets.mjs` ([inventaris/toetsen.md](../../../inventaris/toetsen.md)); het loopt via
`toets.mjs:3029` mee. De toetsen van `jedag.js` in `vandaag/toets.mjs` en `vandaag/toets-moment.mjs` staan sinds 21 december 2026 bij
de module vandaag-en-dag, omdat `jedag.js` daar hoort (besluit Losseny, 21 december 2026).

**Niet gedekt, voor zover te zien:** het menu, de tellers, de router en het doorsturen naar het portaal (`portaalPlek`,
`naarHetPortaal`); de wachtrij, het samenvoegen en `metWachtrij`; `synchroniseer` en Niet verwerkt; klaarzetten; de inhoud van
`NIET_LOKAAL`; het slot `commandOpPortaal`; de pagina-kant van het startscherm (`toonHome`, `doe`, `autoEl`, `plekCheck`, `huisCheck`,
de rit).
