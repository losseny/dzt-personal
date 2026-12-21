# BEV-17 De regel Beveiliging op Home van het portaal

**Module:** [Beveiliging](../beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ziet op Home van het portaal één regel met het aantal open meldingen bij klanten, hoeveel daarvan misbruikt worden en hoeveel zonder contract zijn. De regel opent de pagina Beveiliging.
- **Stand in v1:** aan; ook in de schaduw, dan met "(schaduw)" erbij (`portaal/portaal.js:106`).
- **Wie:** de regel staat in de blokken van de eigenaar (`portaal/portaal.js:98`, `portaal/portaal.js:468`); de gegevens komen uit `GET /api/beveiliging`, dat zijn eigen toegang regelt (BEV-07).
- **Schermen:** Home van het portaal (`portaal/portaal.js:100-107`).
- **Routes, functie of taak:** `GET /api/beveiliging` (`beveiliging/bot.mjs:256`), alleen lezen.
- **Regels:**
  - Open is hier: de stand `schaduw` of `nieuw` (`portaal/portaal.js:103`). Treffers met een ticket of een offerte tellen niet mee.
  - Zonder open treffers of bij een fout van de route staat er geen regel (`portaal/portaal.js:102-104`).
  - Met minstens één misbruikte melding is de regel rood (`portaal/portaal.js:106`).
  - De regel linkt naar `/werk#beveiliging` (`portaal/portaal.js:106`).
- **Gegevens:** dezelfde als BEV-07, alleen lezen.
- **Toets:** geen toets gevonden voor deze regel; `portaal/toets.mjs` noemt `beveiliging` één keer en is niet gelezen.
- **Zekerheid:** `[gecontroleerd]` voor de genoemde regels; wanneer `eigenaarBlokken` precies wordt getoond (`portaal/portaal.js:468`) is niet verder gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De regel in `eigenaarBlokken` | `portaal/portaal.js:100` |
| `GET /api/beveiliging` | `beveiliging/bot.mjs:256` |
