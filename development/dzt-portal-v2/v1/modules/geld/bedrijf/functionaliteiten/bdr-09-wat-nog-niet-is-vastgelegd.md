# BDR-09 Wat nog niet is vastgelegd

**Module:** [Bedrijf](../bedrijf.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het overzicht noemt vier onderwerpen die niet in het archief stonden: verzekeringen, huur van het kantoor, abonnementen en licenties, certificeringen.
- **Stand in v1:** aan (`bedrijf/bedrijf.mjs:18-19`, `bedrijf/bedrijf.mjs:96`, `sales/sales.js:99-100`).
- **Wie:** alleen de eigenaar.
- **Schermen:** het scherm Bedrijf in Sales, de kaart `Nog niet vastgelegd` met de tekst `Niet gevonden in het archief (20 november 2026).` (`sales/sales.js:99-100`).
- **Routes, functie of taak:** de constante `LEEG` (`bedrijf/bedrijf.mjs:19`), meegegeven als `leeg` in `GET /api/bedrijf` (`bedrijf/bedrijf.mjs:96`).
- **Regels:** de lijst staat vast in de code. Hij hangt niet af van de import of van wat er in `bedrijf_gegeven` staat (`bedrijf/bedrijf.mjs:19`, `bedrijf/bedrijf.mjs:96`). De datum op het scherm staat vast in de tekst (`sales/sales.js:99`).
- **Gegevens:** geen.
- **Toets:** `bedrijf/toets.mjs:90`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `LEEG` | `bedrijf/bedrijf.mjs:18-19` |
| de kaart op het scherm | `sales/sales.js:99-100` |
