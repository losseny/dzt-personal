# SCH-11 Het portaalmenu: de modules die je mag, boven de schermen van elke schil

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in de zijbalk en de lade van elke pagina op het portaal staat één menu met de modules. Elke gebruiker ziet alleen de modules waar zijn rol, zijn rechten of een schakelaar uit `/api/ik` bij past. Het eigen menu van de schil waar hij is hangt ingesprongen onder de module van die schil.
- **Stand in v1:** aan, alleen op de host `portal.dztechnologies.dev` of met `localStorage` `dzt-portaal` = `1` (`dzt-schil.js:656-658`). Buiten het portaal doet dit blok niets. `[gecontroleerd]`.
- **Wie:** per regel van `MODULES` een eigen voorwaarde; zie de tabel in [schil.md](../../schil.md) onder Wie mag wat. De server beslist bij elke route opnieuw; het menu verbergt alleen.
- **Schermen:** de zijbalk `.zij`, de lade `#lade` en de lade `dialog#menu.lade` van Command (`dzt-schil.js:1284`), op elke pagina die een `.lade-kop` heeft (`dzt-schil.js:888`).
- **Routes, functie of taak:** `GET /api/ik` voor rechten, rol en schakelaars (`dzt-schil.js:717`; de route hoort bij de module identiteit). De lijst `MODULES` (`dzt-schil.js:664-691`), `zet` (`dzt-schil.js:886-937`), `teken` (`dzt-schil.js:892-931`), `hier` (`dzt-schil.js:695-701`), `kijk` (`dzt-schil.js:1284-1288`).
- **Regels:** een regel van `MODULES` is pad, naam, voorwaarde en groep (`dzt-schil.js:664`). De voorwaarde krijgt `rechten`, `rol`, `marketing`, `command` en de schakelaars `groei`, `fit`, `financien`, `offboarding` en `kansen` uit `/api/ik` (`dzt-schil.js:717`, `dzt-schil.js:893`). Lukt `/api/ik` niet, dan zijn de rechten leeg (`dzt-schil.js:717`). Het menu wordt opnieuw getekend na `/api/ik`, bij een wijziging van de hash en bij een nieuwe teller (`dzt-schil.js:932`). De module van de huidige pagina krijgt `aria-current` (`dzt-schil.js:920`); welke dat is bepaalt `hier` uit pad en hash (`dzt-schil.js:695-701`); op een Home per sectie is geen module de huidige (`dzt-schil.js:700`). Het eigen menu van de schil (`nav.nav`) hangt onder de eerste module met hetzelfde pad, waarbij een module zonder hash voorgaat (`dzt-schil.js:901`, `dzt-schil.js:921-926`); een link daarin die ook een module is krijgt de klasse `portaal-dubbel` (`dzt-schil.js:925`). In een lade sluit een klik op een module de lade (`dzt-schil.js:919`). Onder de modules staat Feedback geven en Weergave; voor wie `command` heeft is Feedback geven verborgen (`dzt-schil.js:929-930`, `dzt-schil.js:935`). Een `MutationObserver` op `body` zet het menu en de knoppen opnieuw, ten hoogste één keer per beeld (`dzt-schil.js:1292-1293`). De regel voor `/kies` (Kies je dashboard) staat achter een commentaarteken op dezelfde regel en is dus geen onderdeel van de lijst (`dzt-schil.js:684`).
- **Gegevens:** geen tabel.
- **Toets:** `orders/toets.mjs:395` (Sales-regels alleen met `command`, de groepen); `portaal/toets.mjs:618` (de regels naar `/command`).
- **Zekerheid:** `[gecontroleerd]`. Wat `/api/ik` per rol teruggeeft is niet in deze module gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `MODULES` | `dzt-schil.js:664` |
| `hier` | `dzt-schil.js:695` |
| `zet`, `teken` | `dzt-schil.js:886`, `dzt-schil.js:892` |
| `kijk`, `start` | `dzt-schil.js:1284`, `dzt-schil.js:1293` |
| `MENU_ICOON`, `menuLink` | `dzt-schil.js:842`, `dzt-schil.js:861` |
