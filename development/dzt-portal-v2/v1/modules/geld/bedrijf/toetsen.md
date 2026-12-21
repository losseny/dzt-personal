# Bedrijf: toetsen

**Module:** [Bedrijf](bedrijf.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `bedrijf/toets.mjs` | ja (`package.json:18`); los met `npm run toets:bedrijf` (`package.json:62`) | Het uitlezen van het archief, puur (`bedrijf/toets.mjs:8-41`); `uitBeheer` (`bedrijf/toets.mjs:38-40`); de import tegen een toetsdatabase: ontbrekende bronnen, opnieuw draaien, overslaan bij een leeg archief (`bedrijf/toets.mjs:53-70`); de app schrijft niet en leest het archief niet (`bedrijf/toets.mjs:71-73`); de route voor de eigenaar en voor anderen, in Command en op het portaal (`bedrijf/toets.mjs:82-96`); `/sales` op het portaal (`bedrijf/toets.mjs:97-98`) |
| `sales/toets.mjs` | ja (`package.json:18`) | `bedrijf` in `SCHERMEN` (`sales/toets.mjs:88`); het actieve menu-item bij `#bedrijf` (`sales/toets.mjs:103-104`) |
| `portaal/toets.mjs` | ja (`package.json:18`) | De route en `/sales` in de lijst van het portaal (`portaal/toets.mjs:14`, `portaal/toets.mjs:35`) |

De toets gebruikt vaste namen en e-mailadressen voor de toetsaccounts (`bedrijf/toets.mjs:50`, namen niet overgenomen).

Wat de toetsen niet dekken, voor zover te zien: de opdrachtregel `node bedrijf/bedrijf.mjs importeer` (`bedrijf/bedrijf.mjs:101-105`); een import waarbij een deel van de bronnen ontbreekt en de rest de oude rijen vervangt; een botsing op de unieke sleutel `rubriek` en `label` (`migraties/1250-bedrijfsgegevens.sql:15`); de notitie met de conceptversie van de reiskostenregeling (`bedrijf/bedrijf.mjs:48`); de weergave van `toonBedrijf`; de tegel en de kaart.
