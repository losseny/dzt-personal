# KNS-22 De klantenlijst van Sales

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke actieve klant (en elke klant met een kans) met het aantal open kansen, de open waarde, het aantal open kansen zonder waarde, het laatste contact en de eerstvolgende open actie. Zoeken op naam; filter met open kansen of alle klanten.
- **Stand in v1:** aan; zie KNS-13 voor de flag. `[gecontroleerd]`.
- **Wie:** de eigenaar altijd; een ander met `sales.eigen_pipeline` en `deal.lezen`; nooit het agent-account (`salesdb/kansen.mjs:333`, `salesdb/kansen.mjs:255-260`).
- **Schermen:** DZT Sales › Klanten, adres `#klanten` (`salesapp/salesapp.js:678-702`).
- **Routes, functie of taak:** `GET /api/kansklanten` (`salesdb/kansen.mjs:332-345`).
- **Regels:** een kans telt bij de klant en bij de partner (`salesdb/kansen.mjs:341`). Open = niet Closed of Lost (`salesdb/kansen.mjs:335-337`). De eerstvolgende actie over de kansen van de klant als klant of partner (`salesdb/kansen.mjs:339-340`). Zoeken en filteren gebeurt in het scherm; sortering op open kansen, dan waarde, dan naam (`salesapp/salesapp.js:687-688`). Na terugkomen uit een kans wordt de lijst opnieuw gelezen (`salesapp/salesapp.js:787`).
- **Gegevens:** leest `klant`, `deal`, `deal_actie`.
- **Toets:** `salesdb/toets-kansen.mjs:119` (in elk totaal één keer).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/kansklanten'`, `klantenBlok`, `laadKlanten` | `salesdb/kansen.mjs:332`, `salesapp/salesapp.js:678`, `salesapp/salesapp.js:674` |
