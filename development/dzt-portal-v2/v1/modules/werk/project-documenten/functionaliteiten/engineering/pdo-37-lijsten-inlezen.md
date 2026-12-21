# PDO-37 Lijsten inlezen

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de kabellijst (xlsx), de productenlijst (xlsx) en de patchpoorten (csv of xlsx) uit het engineeringpakket inlezen; elk los te kiezen. De server leest de bestanden zelf.
- **Stand in v1:** aan (`werk/projectdoc.mjs:694-755`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken` (`werk/projectdoc.mjs:700`).
- **Schermen:** Werk `#doc/<project>/engineering`, het formulier "Lijsten inlezen" (`engineeringBlad`, `werk/scherm.js:2873-2889`).
- **Routes, functie of taak:** `POST /api/projectdocengineering/:id` (`werk/projectdoc.mjs:699`); `leesXlsx`, `kabelsUitRijen`, `productenUitRijen`, `poortenUitRijen` uit `werk/engineering.mjs`; `parseCsv` (`werk/projectdoc.mjs:837-846`).
- **Regels:** minstens één bestand (`werk/projectdoc.mjs:703`); elk bestand hooguit `MAX_XLSX` (1.500.000 bytes) maal 1,4 als base64 (`werk/engineering.mjs:17`, `werk/projectdoc.mjs:702`, `werk/projectdoc.mjs:712`); het verzoek hooguit 4.300.000 bytes (`server.mjs:1621`). Patchpoorten alleen als er een kabellijst is (`werk/projectdoc.mjs:705`). Een csv kiest de puntkomma als die vaker in de eerste regel staat dan de komma (`werk/projectdoc.mjs:714-717`). Samenvoegen per kabelnummer: nieuw erbij, een gevuld veld uit de lijst wint, een leeg veld laat staan wat er stond, een gekozen apparaat blijft als het eind hetzelfde is; een kabel die niet in de lijst staat, blijft (`werk/projectdoc.mjs:695-697`, `werk/projectdoc.mjs:720-729`). Een eind zonder apparaat dat op het label van precies één apparaat past, gaat ernaar wijzen (`werk/projectdoc.mjs:732-734`). 400 als geen kabelnummer van de patchpoorten in de lijst voorkomt, boven `MAX_KABELS`, of als een kabellijst geen rack heeft (`werk/projectdoc.mjs:735-737`). Productenlijst hooguit `MAX_PRODUCTEN` (5000) (`werk/engineering.mjs:17`, `werk/projectdoc.mjs:709`). Bron hooguit 120 tekens (`werk/projectdoc.mjs:738-739`). Nieuwe kabels krijgen bron `artura` (`werk/projectdoc.mjs:744`). Het antwoord telt nieuw, gewijzigd, gelijk en niet in de lijst (`werk/projectdoc.mjs:740-754`). Audit `projectdoc.engineering` (`werk/projectdoc.mjs:753`).
- **Gegevens:** schrijft `projectdoc_kabel`, `projectdoc_engineering`; leest `projectdoc`.
- **Toets:** `werk/toets-projectdoc.mjs:134`, `werk/toets-projectdoc.mjs:199`, `werk/toets-projectdoc.mjs:291`, `werk/toets-projectdoc.mjs:302`.
- **Zekerheid:** `[gecontroleerd]` voor de route; de lezers in `werk/engineering.mjs` zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/projectdocengineering/:id'`, `parseCsv`, `engineeringBlad` | `werk/projectdoc.mjs:699`, `werk/projectdoc.mjs:837`, `werk/scherm.js:2873` |
