# GEH-18 De nieuwste back-up van Drive halen

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het systeem haalt de nieuwste eigen back-up uit de map op, in het geheugen of als bestand in een opgegeven map.
- **Stand in v1:** aan.
- **Wie:** geen recht; `herstelproef.mjs:133` roept haar aan (module uitrol-en-bewaking).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `haalNieuwste(token, mapId, { haal, naar })` (`drive.mjs:199-210`).
- **Regels:** Het nieuwste bestand volgens `eigenBestanden` telt; is er geen, dan `null` (`drive.mjs:200-201`). Het ophalen heeft een timeout van 1.800.000 ms met `naar` en anders 300.000 ms (`drive.mjs:202`). Een antwoord dat niet goed is geeft `Drive <status>` (`drive.mjs:203`). Met `naar` gaat de inhoud als stream naar `<naar>/<naam>` en komen naam, pad en grootte terug (`drive.mjs:204-208`). Zonder `naar` komen naam en inhoud terug (`drive.mjs:209`).
- **Gegevens:** geen tabel.
- **Toets:** `toets.mjs:1537` (zonder `naar`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `haalNieuwste` | `drive.mjs:199` |
