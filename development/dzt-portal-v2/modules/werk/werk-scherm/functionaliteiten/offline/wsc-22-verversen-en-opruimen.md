# WSC-22 Verversen en opruimen van wat op het toestel staat

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij elke start met verbinding en als de verbinding terugkomt, haalt de app eerst de wachtrij leeg en ververst dan de projecten op het toestel en wat nodig is om te starten, zodat een kopie niet verloopt zolang het toestel af en toe verbinding heeft. Wat daarna nog te oud is, gaat weg.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** het aangemelde account.
- **Schermen:** geen.
- **Routes, functie of taak:** `ververs` (`werk/offline.js:212-265`), na `speel` via `bijOnline` (`werk/offline.js:197`); haalt de vijf paden per project, `/api/ik`, `/api/lijsten` en bij twijfel `/api/werkprojecten` (`werk/offline.js:239-252`).
- **Regels:**
  - Alleen online en niet twee keer tegelijk; een kopie hooguit eens per twaalf uur (`werk/offline.js:215-218`).
  - Alleen als de server nu zelf zegt dat dit account is aangemeld (`werk/offline.js:224`).
  - Een project waar nog iets van wacht, slaat over, behalve in de laatste drie dagen (`werk/offline.js:219-220`).
  - Zegt de server met JSON 403 of 404 op een project terwijl de projectenlijst antwoordt, dan gaat het project van het toestel; een 404 zonder JSON of een lijst die ook faalt, haalt niets weg (`werk/offline.js:252`).
  - Geen verbinding of een verlopen aanmelding stopt; een serverfout of time-out op één project houdt de rest niet op (`werk/offline.js:225`, `werk/offline.js:250-254`).
  - Per project één transactie, alleen als het project er nog staat; per pad alleen als er geen nieuwere kopie staat (`werk/offline.js:226-237`). De modelfoto's worden niet ververst (`werk/offline.js:199`, `werk/toets-offline.mjs:223`).
  - Aan het eind gaat elke kopie weg die niet meer telt, behalve van een project waar iets wacht of dat niet ververst kon worden (`werk/offline.js:259-263`).
- **Gegevens:** IndexedDB `kopie`, `project`, `uit`.
- **Toets:** `werk/toets-offline.mjs:207-228`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ververs`, `bijOnline`, `projectVanPad`, `haal` | `werk/offline.js:214`, `werk/offline.js:197`, `werk/offline.js:213`, `werk/offline.js:317` |
