# HOM-64 De sectie Communicatie: de werklijst en de concepten

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Twee tegels: wat er in de werklijst van de mail te doen is; het aantal voorstellen en concepten. Geen grafiek.
- **Stand in v1:** aan (`sectie/sectie.mjs:161-173`). `[gecontroleerd]`.
- **Wie:** Alleen de eigenaar (`sectie/sectie.mjs:47`).
- **Schermen:** `/#sectie/communicatie`.
- **Routes, functie of taak:** `GET /api/sectie?naam=communicatie`; leest via de mailmodule `/api/v1/werklijst` en `/api/v1/concepten` (`sectie/sectie.mjs:162-163`, `server.mjs:1057`).
- **Regels:** Zonder mailmodule zijn beide tegels zonder getal (`sectie/sectie.mjs:162`). Te doen telt beantwoorden, doen en documenteren; rood als er een urgent is (`sectie/sectie.mjs:164`, `sectie/sectie.mjs:168`). Concepten telt de niet verborgen voorstellen plus de concepten; `let` als er voorstellen zijn (`sectie/sectie.mjs:165`, `sectie/sectie.mjs:169`). De lijst van grafieken is altijd leeg; het commentaar zegt dat binnen en afgehandeld per week niet eenduidig te halen is (`sectie/sectie.mjs:171`).
- **Gegevens:** Leest via de mailmodule; schrijft niets.
- **Toets:** `sectie/toets.mjs:93`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `communicatie()` | `sectie/sectie.mjs:161` |
| De aansluiting op de mailmodule | `server.mjs:1057` |
