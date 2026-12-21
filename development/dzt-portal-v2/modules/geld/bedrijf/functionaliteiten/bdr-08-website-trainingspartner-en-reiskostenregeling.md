# BDR-08 Website, trainingspartner en reiskostenregeling

**Module:** [Bedrijf](../bedrijf.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** onder Overig komen de website en een trainingspartnerschap uit een historische pagina met regels. Daarnaast staat de reiskostenregeling erin, als verwijzing naar haar archiefpagina.
- **Stand in v1:** aan (`bedrijf/bedrijf.mjs:46-48`).
- **Wie:** de import (BDR-04); lezen alleen de eigenaar.
- **Schermen:** het scherm Bedrijf in Sales, rubriek Overig.
- **Routes, functie of taak:** `uitArchief` (`bedrijf/bedrijf.mjs:46-48`).
- **Regels:**
  - `Website`: de regel `- Website:` uit de pagina `canon`, zonder `http(s)://`, zonder `www.` en zonder `/` aan het eind (`bedrijf/bedrijf.mjs:46`).
  - Trainingspartner: staat een vaste zin in de pagina `canon`, dan komt er een rij met een vaste waarde en de notitie `uit een historische pagina; nog bevestigen` (`bedrijf/bedrijf.mjs:47`).
  - `Reiskostenregeling`: waarde is de titel van de pagina; notitie is een gevonden `concept v<nummer>` uit de tekst (`bedrijf/bedrijf.mjs:48`). De inhoud van de regeling zelf wordt niet overgenomen.
- **Gegevens:** schrijft `bedrijf_gegeven` (rubriek `overig`).
- **Toets:** `bedrijf/toets.mjs:26-27` (website, trainingspartner); `bedrijf/toets.mjs:34` (een ontbrekende pagina geeft geen reiskostenregeling). De notitie met de conceptversie heeft geen toets.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| website | `bedrijf/bedrijf.mjs:46` |
| trainingspartner | `bedrijf/bedrijf.mjs:47` |
| reiskostenregeling | `bedrijf/bedrijf.mjs:48` |
