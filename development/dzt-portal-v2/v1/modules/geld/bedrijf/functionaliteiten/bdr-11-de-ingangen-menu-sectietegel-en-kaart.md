# BDR-11 De ingangen: menu, sectietegel en kaart

**Module:** [Bedrijf](../bedrijf.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** drie plekken in het portaal sturen naar `/sales#bedrijf`: het menu-item Bedrijf in de groep Bedrijf, een tegel in de sectie Bedrijf op Home en een kaart Bedrijfsgegevens in de groep Team en bedrijf van het portaal.
- **Stand in v1:** aan (`dzt-schil.js:673`, `sectie/sectie.mjs:152`, `portaal/portaal.js:1935`).
- **Wie:**
  - Menu: wie `command` krijgt uit `/api/ik` (`dzt-schil.js:673`); de server zet dat voor de eigenaar zonder agent (`server.mjs:669`).
  - Sectietegel: de tegel staat zonder voorwaarde in de sectie Bedrijf (`sectie/sectie.mjs:152`); de sectie Bedrijf is niet afgesloten voor anderen dan de eigenaar, alleen `sales` en `communicatie` zijn dat (`sectie/sectie.mjs:47`). Of het scherm een tegel verbergt die niet in het menu staat, is niet onderzocht `[onbekend]`.
  - Kaart: in de lijst op `portaal/portaal.js:1935`; voor wie die lijst zichtbaar is, is niet onderzocht `[onbekend]`.
- **Schermen:** het menu (`dzt-schil.js`), Home per sectie (`sectie/sectie.mjs`), het portaal (`portaal/portaal.js`).
- **Routes, functie of taak:** geen eigen route. De tegel heeft geen getal (`tegel('/sales#bedrijf')`, `sectie/sectie.mjs:37`, `sectie/sectie.mjs:152`). Het menu herkent `#bedrijf` op `/sales` als actief item (`dzt-schil.js:695`).
- **Regels:** de kaart beschrijft de pagina als `KvK, btw, bank en adres op offertes en facturen` (`portaal/portaal.js:1935`).
- **Gegevens:** geen.
- **Toets:** `sales/toets.mjs:103-104` (actief menu-item bij `#bedrijf`). Voor de tegel en de kaart geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor de vindplaatsen; zichtbaarheid van tegel en kaart `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| menu-item | `dzt-schil.js:673` |
| actief item | `dzt-schil.js:695` |
| sectietegel | `sectie/sectie.mjs:152` |
| kaart | `portaal/portaal.js:1935` |
