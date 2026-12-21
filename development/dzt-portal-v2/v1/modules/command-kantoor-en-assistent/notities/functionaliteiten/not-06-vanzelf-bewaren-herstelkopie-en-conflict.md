# NOT-06 Vanzelf bewaren, herstelkopie en de keuze bij een conflict

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het scherm bewaart 1,5 seconde na de laatste wijziging, bij het verlaten van de notitie en met de knop Terug. Bij 409 kiest de gebruiker tussen de versie van de ander en zijn eigen tekst als nieuwe notitie. In Command blijft niet-bewaarde tekst als herstelkopie op het toestel.
- **Stand in v1:** aan. Per scherm verschillend (`portaal/portaal.js:2212-2214`).
- **Wie:** wie de notitie mag wijzigen (zie [NOT-05](not-05-een-notitie-wijzigen.md)).
- **Schermen:**
  - Command (`toonNotitie`): bewaren na 1500 ms (`app.js:2207-2213`); bij het verlaten via `st.verlaatConcept` (`app.js:2215`); Terug bewaart eerst en gaat dan terug naar het vorige scherm of naar `#notities` (`app.js:2236-2246`). De herstelkopie staat in `localStorage` onder `dzt-notitie:<gebruiker>:<uuid>` (`app.js:2129`, `app.js:2209`, `app.js:4423`); op dezelfde versie zet het scherm hem stil terug, op een oudere versie toont het de keuze Weggooien of Over de huidige tekst zetten (`app.js:2216-2224`). Bij 409: "Hun versie laden (de mijne weggooien)" of "Mijn tekst als nieuwe notitie bewaren" met " (mijn versie)" achter de titel (`app.js:2195-2206`).
  - Portaal (`notitieScherm`): bewaren na 1500 ms (`portaal/portaal.js:2281`), bij het verlaten van de notitie of het verbergen van het tabblad (`portaal/portaal.js:2285-2289`), Terug (`portaal/portaal.js:2290`). Geen herstelkopie: lukt bewaren niet, dan blijft de tekst in beeld met een melding (`portaal/portaal.js:2212-2214`, `portaal/portaal.js:2276`). Bij 409 dezelfde twee keuzes (`portaal/portaal.js:2271-2275`).
  - Het venster op de klantkaart bewaart alleen met Opslaan, zonder herstelkopie (`app.js:495`, `app.js:506-515`).
- **Routes, functie of taak:** `POST /api/notities` en `PUT /api/notities/:id` (zie [NOT-03](not-03-een-notitie-maken.md) en [NOT-05](not-05-een-notitie-wijzigen.md)).
- **Regels:** een lege nieuwe notitie wordt niet bewaard; een titel zonder tekst wordt "Naamloos" (`app.js:2168`, `app.js:2174`). Na een conflict bewaart het scherm niets meer tot de gebruiker kiest (`app.js:2174`, `app.js:2208`). In Command verdwijnt de herstelkopie zodra de server dezelfde stand heeft (`app.js:2186`).
- **Gegevens:** geen eigen; op het toestel `localStorage` (alleen Command).
- **Toets:** geen toets van het scherm gevonden; de 409 zelf in `toets.mjs:2290`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bewaar`, `toonConflict`, `gewijzigd`, `opslag` | `app.js:2171`, `app.js:2195`, `app.js:2207`, `app.js:4423` |
| `bewaar` en `verlaat` in het portaal | `portaal/portaal.js:2260`, `portaal/portaal.js:2285` |
