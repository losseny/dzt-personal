# HOM-31 Het eigen menu van de persoonlijke Home

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een eigen navigatiebalk en een menuvenster met zoeken, recent geopend, de groepen van het portaalmenu en een uitklap met meer acties en de weergave.
- **Stand in v1:** achter dezelfde flag als HOM-30 (`portaal/portaal.js:767`). `[gecontroleerd]`.
- **Wie:** Alleen het account van de eigenaar.
- **Schermen:** Home in de persoonlijke vorm.
- **Routes, functie of taak:** Geen route; `homeProefMenu` (`portaal/portaal.js:854-968`).
- **Regels:** Het menu kopieert alleen links die het menu van de schil op dat moment al toont (`portaal/portaal.js:855`, `portaal/portaal.js:874-890`). Recent geopend houdt hooguit drie links bij in het geheugen van de pagina (`portaal/portaal.js:862-870`). De acties komen uit de knoppen in de kop van de schil die niet verborgen zijn, plus de knoppen van de themarij (`portaal/portaal.js:901-907`). Het venster sluit bij een klik op een link of bij een veeg van meer dan 56 pixels omlaag op de greep (`portaal/portaal.js:910`, `portaal/portaal.js:919-921`). De balk neemt de tabs van de tabbalk over en voegt Projecten, Mail en Agenda toe als die in het menu staan (`portaal/portaal.js:927-956`).
- **Gegevens:** Geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `homeProefMenu`, `openMenu`, `teken` | `portaal/portaal.js:854`, `portaal/portaal.js:896`, `portaal/portaal.js:871` |
