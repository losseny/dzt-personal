# PDO-45 Gevonden op het netwerk: toevoegen of negeren

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de apparaten die Neryx zag maar die niet in de documentatie staan, met één tik toevoegen als nieuwe regel of negeren.
- **Stand in v1:** de lijst achter de vlag `neryx.doc` (begint uit) (`werk/projectdoc.mjs:268-269`); de route zelf kijkt niet naar die vlag (`werk/projectdoc.mjs:301-319`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken` (`werk/projectdoc.mjs:302`, `werk/projectdoc.mjs:306`); de lijst alleen voor het team (`werk/projectdoc.mjs:268`).
- **Schermen:** Werk `#doc/<project>` met tegels, blok "Gevonden op het netwerk" met een keuze van de soort, Toevoegen en Negeer (`werk/scherm.js:2450-2464`, `werk/scherm.js:2444`). Op het oude scherm zonder tegels staat dit blok niet (`werk/scherm.js:2378-2386`).
- **Routes, functie of taak:** `POST /api/projectdocgevonden/:id` (id = waarneming) met `actie` `toevoegen` of `negeren` (`werk/projectdoc.mjs:301`).
- **Regels:** alleen waarnemingen met soort `nieuw` (`werk/projectdoc.mjs:303-304`); 409 als hij al is afgehandeld (`werk/projectdoc.mjs:307`). Toevoegen: soort uit de tik, anders wat Neryx dacht, anders `netwerk`; naam uit naam, IP, MAC of serie, anders "Onbekend"; `gezien` nu (`werk/projectdoc.mjs:310-315`). De waarneming krijgt status `toegevoegd` of `genegeerd` met wie (`werk/projectdoc.mjs:316`). Audit `projectdoc.gevonden.toevoegen` of `projectdoc.gevonden.negeren` (`werk/projectdoc.mjs:317`).
- **Gegevens:** schrijft `neryx_waarneming`, `projectdoc`; leest `neryx_box`.
- **Toets:** `werk/toets-projectdoc.mjs:655-661`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/projectdocgevonden/:id'`, `gevondenBlok` | `werk/projectdoc.mjs:301`, `werk/scherm.js:2452` |
