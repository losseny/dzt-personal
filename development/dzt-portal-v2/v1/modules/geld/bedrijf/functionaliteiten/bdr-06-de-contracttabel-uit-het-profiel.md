# BDR-06 De contracttabel uit het bedrijfsprofiel

**Module:** [Bedrijf](../bedrijf.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de tabel met leveranciers en contractnummers in het bedrijfsprofiel wordt per regel een gegeven onder Contracten.
- **Stand in v1:** aan (`bedrijf/bedrijf.mjs:40-45`).
- **Wie:** de import (BDR-04); lezen alleen de eigenaar.
- **Schermen:** het scherm Bedrijf in Sales, rubriek Contracten.
- **Routes, functie of taak:** `uitArchief` (`bedrijf/bedrijf.mjs:42-45`).
- **Regels:**
  - De kopregel is de eerste regel die begint met `Leverancier` en een `|` (`bedrijf/bedrijf.mjs:42`).
  - Alleen de regels direct daaronder tellen, tot de eerste regel die niet uit precies vier vakken bestaat (`bedrijf/bedrijf.mjs:41`, `bedrijf/bedrijf.mjs:44`).
  - Per regel: label is de leverancier, waarde is type en nummer met ` · ` ertussen, notitie is het vierde vak (`bedrijf/bedrijf.mjs:45`).
- **Gegevens:** schrijft `bedrijf_gegeven` (rubriek `contract`).
- **Toets:** `bedrijf/toets.mjs:25`; `bedrijf/toets.mjs:36-37` (een regel met streepjes boven de kopregel telt niet).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| kopregel en rijen | `bedrijf/bedrijf.mjs:42-45` |
