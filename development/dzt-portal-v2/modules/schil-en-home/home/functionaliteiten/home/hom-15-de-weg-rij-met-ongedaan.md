# HOM-15 Weghalen in één beweging: de weg-rij met Ongedaan

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een klik op Al gedaan, Later, Klaar, Wacht op klant of Zet door haalt de regel meteen uit beeld. Vijf seconden na de laatste klik gaat alles in één keer naar de server. Ongedaan haalt de laatste terug zolang er nog niets geschreven is.
- **Stand in v1:** aan (`portaal/portaal.js:1049-1113`). `[gecontroleerd]`.
- **Wie:** Wie de knoppen van HOM-14 en HOM-16 heeft.
- **Schermen:** Home.
- **Routes, functie of taak:** Geen eigen route; na afloop `GET /api/open?vers=1` als er een zaak uit Open bij zat (`portaal/portaal.js:1103`). Functies: `wegzetten`, `wegTerug`, `wegVerwerk`.
- **Regels:** De wachttijd is 5000 ms na de laatste klik (`portaal/portaal.js:1085`). De melding toont Ongedaan gedurende 5000 ms (`portaal/portaal.js:1080`). Wat in de rij staat slaat Home over als hij zich tussendoor tekent (`portaal/portaal.js:1050`, `portaal/portaal.js:279`, `portaal/portaal.js:408`). De acties gaan na elkaar; wat de server weigert komt terug met de reden (`portaal/portaal.js:1102-1107`). Wordt het tabblad verborgen, dan wordt de rij meteen verwerkt (`portaal/portaal.js:1112`). De rij staat alleen in het geheugen van de pagina (`portaal/portaal.js:1050-1052`); het commentaar noemt dat een afgebroken verzoek niet aankomt (`portaal/portaal.js:1110-1111`).
- **Gegevens:** Schrijft niets zelf; voert de acties van HOM-14 en HOM-16 uit.
- **Toets:** `portaal/toets.mjs:574`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bezig`, `wegRij`, `wegKlok` | `portaal/portaal.js:1050-1052` |
| `wegzetten`, `wegTerug`, `wegVerwerk`, `weg` | `portaal/portaal.js:1082`, `portaal/portaal.js:1088`, `portaal/portaal.js:1095`, `portaal/portaal.js:1074` |
