# LRN-03 Uitleg bij de eerste keer en Hulp en uitleg

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een kaart "Zo werkt DZT Learning" op het startscherm tot de gebruiker op Begrepen tikt; de link "Hoe werkt het?" zet hem terug. Onder in het menu de knop Hulp en uitleg met de uitleg van de route en van de kennisbank en een link naar de handleidingen.
- **Stand in v1:** aan, geen flag `[gecontroleerd]`.
- **Wie:** wie een eigen route heeft (de kaart); iedereen in de schil (Hulp en uitleg).
- **Schermen:** startscherm (`learning.js:277`, `learning.js:283`); venster Hulp en uitleg (`learning.js:325-334`, knop in `learning.js:362`).
- **Routes, functie of taak:** geen route. `uitlegKaart`, `uitlegLijst`, `uitlegOpnieuw`, `hulp`.
- **Regels:** de uitleg verschilt met of zonder dagplan (`learning.js:309-315`). Of de kaart gezien is, staat alleen op het toestel (`localStorage`, sleutel `learning-uitleg`, `learning.js:299-300`). Tijdens meekijken geen uitlegkaart (`learning.js:277`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `uitlegKaart`, `uitlegLijst`, `uitlegOpnieuw` | `learning.js:301`, `learning.js:306`, `learning.js:321` |
| `hulp` | `learning.js:325` |
