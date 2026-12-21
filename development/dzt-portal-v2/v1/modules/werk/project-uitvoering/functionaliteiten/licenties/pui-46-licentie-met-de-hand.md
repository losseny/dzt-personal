# PUI-46 Een licentie met de hand vastleggen

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar legt een licentie zelf vast of past hem aan: SLC, product, aantal, Care Plus tot, klant en project.
- **Stand in v1:** alleen de eigenaar. `[gecontroleerd]`.
- **Wie:** de eigenaar; ieder ander 404 (`licentie/licentie.mjs:359`).
- **Schermen:** knop Licentie en Aanpassen op `/sales#licenties`, met een venster; de SLC is bij aanpassen niet te wijzigen (`sales/sales.js:109-130`, `sales/sales.js:135`, `sales/sales.js:146`).
- **Routes, functie of taak:** `POST /api/licenties` (`licentie/licentie.mjs:358-388`).
- **Regels:**
  - SLC in de vaste vorm, ook add-ons; product 1 tot 200 tekens; aantal een heel getal van 0 tot 100000 of leeg; Care Plus tot JJJJ-MM-DD of leeg; klant en project een id of leeg (`licentie/licentie.mjs:360-367`, `licentie/licentie.mjs:32`).
  - Een project moet bij de gekozen klant horen; zonder klant komt de klant van het project (`licentie/licentie.mjs:369-374`).
  - Een slot per SLC; de vorige actuele rij wordt geschiedenis; per SLC één hand-rij (bron, bericht en bestand `hand`) die wordt bijgewerkt en meteen actueel is (`licentie/licentie.mjs:376-384`).
  - Bij dezelfde einddatum blijft de begindatum staan (`licentie/licentie.mjs:379`).
  - Teruglezen en audit `licentie.hand` met alleen ids (`licentie/licentie.mjs:385-386`).
  - Een agreement gaat er later alleen overheen met een nieuwere maildatum (PUI-43; `sales/sales.js:128`).
- **Gegevens:** schrijft `licentie`; leest `project`, `klant`.
- **Toets:** `licentie/toets.mjs:166`, `licentie/toets.mjs:249`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/licenties'`, `SLC_HEEL` | `licentie/licentie.mjs:358`, `licentie/licentie.mjs:32` |
| `bewerk` | `sales/sales.js:109` |
