# RGL-27 Een nieuwe stap maken

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een nieuwe stap op Open in een lopende zakelijke keten, direct na de volgende stap. Het Kantoor stelt de stap voor; de Ja van de eigenaar maakt hem.
- **Stand in v1:** aan; geen eigen route in deze module. `[gecontroleerd]`.
- **Wie:** via het Kantoor (`kantoor/motor.mjs:594`, module Kantoor-motor).
- **Schermen:** de voorstellen van het Kantoor (module Kantoor-motor).
- **Routes, functie of taak:** `maakStap` (`ketens/schrijf.mjs:230-256`), `planNieuweStap` (`ketens/schrijf.mjs:214-227`).
- **Regels:**
  - Naam 3 tot 120 tekens; Kind `do`, `draft` of `wait` (`ketens/schrijf.mjs:233`).
  - Keten zakelijk, niet Klaar of Gepauzeerd (`ketens/schrijf.mjs:216-218`).
  - Staat er al een open stap met dezelfde naam, dan geen tweede: die wordt teruggegeven met `bestond` (`ketens/schrijf.mjs:221-222`, `ketens/schrijf.mjs:236-240`).
  - Stapnr: midden tussen de volgende stap en de stap erna, anders achteraan (`ketens/schrijf.mjs:224-226`).
  - Velden: Status Open, Kind, bij `do` Laag `3 Doe`, Eigenaar vast in de code, Domein DZT, Hoort bij, Laatste beweging (`ketens/schrijf.mjs:244-248`, naam niet overgenomen). Teruglezen, anders 502 (`ketens/schrijf.mjs:253-254`).
- **Gegevens:** schrijft een pagina (Notion of `crm_pagina`).
- **Toets:** `ketens/toets.mjs:178`, `ketens/toets-db.mjs:46`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakStap`, `planNieuweStap` | `ketens/schrijf.mjs:230`, `ketens/schrijf.mjs:214` |
