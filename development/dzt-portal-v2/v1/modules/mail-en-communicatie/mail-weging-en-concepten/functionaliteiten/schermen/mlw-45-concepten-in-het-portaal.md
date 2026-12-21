# MLW-45 Concepten in het portaal

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het scherm Concepten in het portaal (`/#concepten` of `/#voorstellen`) toont de voorstellen uit de mail met Zet in Gmail, Aanpassen en Weg, de Kantoor-voorstellen, de concepten in Gmail met Verstuur, Verwijder, Pas aan en Herstel en de oude systeemconcepten.
- **Stand in v1:** aan voor wie `ik.command` heeft (`portaal/portaal.js:2791`). Het commentaar noemt de regel "alleen voor hem" (`portaal/portaal.js:1957`). `[gecontroleerd]` voor de gelezen regels; het scherm hoort bij de module home (`portaal/`).
- **Wie:** `ik.command` (`portaal/portaal.js:2791`); Verstuur en Verwijder volgen de sloten van de server (MLW-35, MLW-36).
- **Schermen:** `voorstellenScherm` (`portaal/portaal.js:2061-2140`), `conceptKaart` (`portaal/portaal.js:1982`), `oudeSysteemConcepten` (`portaal/portaal.js:2141-2210`); het menu Communicatie › Concepten (`dzt-schil.js:680`).
- **Routes, functie of taak:** `GET /api/v1/concepten` (`portaal/portaal.js:2067`), `GET /api/v1/concepten/oud` (`portaal/portaal.js:2148`), `POST /api/v1/concepten/:id/verstuur|verwijder` (`portaal/portaal.js:2007`, `portaal/portaal.js:2192`), `POST /api/v1/concepten/:id/herstel` (`portaal/portaal.js:2120`), `POST /api/v1/concepten/herschrijf|bewaar` (`portaal/portaal.js:2042`, `portaal/portaal.js:2047`, `portaal/portaal.js:2101`).
- **Regels:** de weigertekst van Verstuur en Verwijder staat vast in het scherm, met "Het maximum van 40 per dag" als tekst (`portaal/portaal.js:1962-1966`). Hier staan de eerste 60 Gmail-concepten; de rest in Gmail (`portaal/portaal.js:2116`). Oude systeemconcepten: verwijderen per gekozen stuk via Verwijder, hooguit het plafond (`portaal/portaal.js:2154`, `portaal/portaal.js:2192`).
- **Gegevens:** via de routes.
- **Toets:** niet gezocht in `portaal/`.
- **Zekerheid:** `[gecontroleerd]` voor de genoemde regels; de rest van `portaal/portaal.js` is niet gelezen (module home).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `voorstellenScherm`, `conceptKaart`, `oudeSysteemConcepten`, `STUUR_NEE` | `portaal/portaal.js:2061`, `portaal/portaal.js:1982`, `portaal/portaal.js:2144`, `portaal/portaal.js:1962` |
