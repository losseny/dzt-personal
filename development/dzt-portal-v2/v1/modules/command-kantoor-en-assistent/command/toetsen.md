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
| `vandaag/toets.mjs:497` en verder | ja | `jeDag`: Misschien vergeten |
| `vandaag/toets.mjs:1000` en verder | ja | `jeDag.voorstellen` |
| `vandaag/toets.mjs:1300-1304` | ja | `nietNu` in het gesprek; `index.html` |
| `vandaag/toets.mjs:1450` en verder | ja | De autostand |
| `vandaag/toets.mjs:1503` en verder | ja | Spraak verbeteren |
| `vandaag/toets-moment.mjs:189` en verder | via `vandaag/toets.mjs:1583` | `jeDag.opening`, `voorstellen`, `herinnerDagen` per moment |
| `portaal/toets.mjs:39` | ja | `GET /app.js` en `GET /sw.js` staan niet in `portaalEigenaarMag` |

De inventaris zegt "nee" voor `werklijst-toets.mjs` en `vandaag/toets-moment.mjs` ([inventaris/toetsen.md](../../../inventaris/toetsen.md));
beide lopen via een ander toetsbestand mee (`toets.mjs:3029`, `vandaag/toets.mjs:1583`).

**Niet gedekt, voor zover te zien:** het menu, de tellers, de router en het doorsturen naar het portaal (`portaalPlek`,
`naarHetPortaal`); de wachtrij, het samenvoegen en `metWachtrij`; `synchroniseer` en Niet verwerkt; klaarzetten; de inhoud van
`NIET_LOKAAL`; het slot `commandOpPortaal`; de pagina-kant van het startscherm (`toonHome`, `doe`, `autoEl`, `plekCheck`, `huisCheck`,
de rit). Welke blokken van `vandaag/toets.mjs` en `toets-moment.mjs` precies welke functie van `jedag.js` dekken, is alleen op de
koppen gelezen `[onbekend]`.
