# HOM-13 Mijn todo's: een eigen lijst

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een eigen lijst die alleen de gebruiker ziet: toevoegen met een datum, tekst en datum aanpassen, afvinken, weghalen en een todo aan een project hangen zodat het een projecttaak op de eigen naam wordt.
- **Stand in v1:** aan (`portaal/portaal.js:970-1018`). `[gecontroleerd]`.
- **Wie:** Iedereen voor wie `GET /api/eigentodo` lukt; de knop Project alleen als de route `project: true` teruggeeft (`portaal/portaal.js:975`, `portaal/portaal.js:1000`).
- **Schermen:** Home, alle skins (`portaal/portaal.js:733`, `portaal/portaal.js:785`, `portaal/portaal.js:797`).
- **Routes, functie of taak:** Geen eigen route. `GET /api/eigentodo`, `POST /api/eigentodo`, `PUT /api/eigentodo/:id`, `DELETE /api/eigentodo/:id`, `POST /api/eigentodo/:id/project`, `GET /api/werkprojecten` (`portaal/portaal.js:975-1010`). Functie: `mijnTodos`.
- **Regels:** Tekst hooguit 300 tekens in het veld (`portaal/portaal.js:995`, `portaal/portaal.js:1005`). Een lege tekst wordt niet opgeslagen (`portaal/portaal.js:995`, `portaal/portaal.js:1009`). Opslaan gaat één keer, ook bij dubbel klikken (`portaal/portaal.js:1009`). De ingetypte tekst blijft staan als opslaan faalt (`portaal/portaal.js:974`). De lijst van projecten wordt bij elke keuze opnieuw gelezen (`portaal/portaal.js:980`). Een fout van de server staat als melding in het paneel (`portaal/portaal.js:976`).
- **Gegevens:** Leest en schrijft via de routes van de module Eigen todo.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`; de routes zelf zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `mijnTodos`, `aanProject` | `portaal/portaal.js:972`, `portaal/portaal.js:978` |
