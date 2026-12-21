# ZOE-33 Een todo wijzigen, afvinken en terugzetten

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker past de tekst of de datum van een todo aan, vinkt hem af of zet een afgevinkte todo terug.
- **Stand in v1:** aan.
- **Wie:** de eigen kring; alleen de eigen todo (`eigentodo/routes.mjs:23`, `eigentodo/routes.mjs:41`).
- **Schermen:** het paneel Mijn todo's op Home: het vinkje, het tekstveld in de regel en de datumkiezer (`portaal/portaal.js:992-999`).
- **Routes, functie of taak:** `PUT /api/eigentodo/:id` (`eigentodo/routes.mjs:40-45`); `eigen(c, ik, id)` leest de todo met een rijslot (`eigentodo/routes.mjs:23`).
- **Regels:**
  - Een todo die niet bestaat of van een ander is: 404 (`eigentodo/routes.mjs:23`).
  - Alleen wat is meegegeven, verandert: `tekst`, `deadline` en `af` (`eigentodo/routes.mjs:13-18`, `eigentodo/routes.mjs:44`).
  - `af` moet waar of onwaar zijn, anders 400 (`eigentodo/routes.mjs:17`).
  - `af: true` zet `af_op` op nu, tenzij er al een tijdstip staat; `af: false` maakt `af_op` leeg; zonder `af` blijft `af_op` zoals het was (`eigentodo/routes.mjs:43`).
  - Een lege deadline (`null` of lege tekst) haalt de datum weg (`eigentodo/routes.mjs:16`, `eigentodo/routes.mjs:44`).
  - Er komt geen regel in de audit (`eigentodo/routes.mjs:40-45`).
  - Het scherm slaat de tekst op bij het verlaten van het veld; een leeg veld wordt teruggezet met de melding "Een todo kan niet leeg zijn; weghalen kan met ×." (`portaal/portaal.js:993-996`).
  - Een afgevinkte todo toont zijn tekst zonder veld en zonder datumkiezer (`portaal/portaal.js:994`).
- **Gegevens:** schrijft `eigen_todo`.
- **Toets:** `eigentodo/toets.mjs` (regels 30-31, 41-45).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `PUT /api/eigentodo/:id` | `eigentodo/routes.mjs:40` |
| `eigen` | `eigentodo/routes.mjs:23` |
| De update met `af_op` | `eigentodo/routes.mjs:43-44` |
