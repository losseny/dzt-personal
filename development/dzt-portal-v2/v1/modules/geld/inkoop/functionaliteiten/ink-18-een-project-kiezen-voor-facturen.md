# INK-18 Een project kiezen voor facturen

**Module:** [Inkoop](../inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar zet één of meer facturen in één keer op een project, of haalt het project eraf. De klant volgt het project. Het
  project gaat mee in de Exact-mail en staat op de projectpagina.
- **Stand in v1:** aan.
- **Wie:** `factuur.lezen` en `factuur.betaling` (`inkoop/inkoop.mjs:265`).
- **Schermen:** Geld › Inkoop: bij een selectie een keuzelijst met "Zet <n> op dit project" (`sales/schermen.js:1811-1812`); het veld
  Project in het venster Aanvullen (`sales/schermen.js:1655`, `sales/schermen.js:1663`).
- **Routes, functie of taak:** `POST /api/inkoopproject` (`inkoop/inkoop.mjs:264-275`). Daarnaast een automatische keuze bij het
  vastleggen uit de weging (INK-01, `inkoop/inkoop.mjs:77-79`).
- **Regels:**
  - 1 tot 200 gehele ids; `project_id` een geheel getal of leeg (`inkoop/inkoop.mjs:267-268`).
  - Een onbekend project geeft 404 (`inkoop/inkoop.mjs:269-270`).
  - Schaduwrijen worden overgeslagen; de route geeft het aantal bijgewerkte rijen (`inkoop/inkoop.mjs:271-274`).
  - Geen `row_version` in het verzoek; de route verhoogt hem wel (`inkoop/inkoop.mjs:271`).
  - Ook een betaalde factuur kan op een ander project `[gecontroleerd]` (`inkoop/inkoop.mjs:271`).
  - De keuzelijst toont actieve projecten en projecten die al op een factuur staan (`inkoop/inkoop.mjs:250-251`).
  - Audit `inkoop.project` met de ids en het project (`inkoop/inkoop.mjs:273`).
- **Gegevens:** leest `project`; schrijft `inkoopfactuur` (`project_id`, `klant_id`).
- **Toets:** `inkoop/toets.mjs:418-424`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/inkoopproject'` | `inkoop/inkoop.mjs:264` |
| `inkoopZetProject`, `inkoopProjectKeuze` | `sales/schermen.js:1637-1642` |
