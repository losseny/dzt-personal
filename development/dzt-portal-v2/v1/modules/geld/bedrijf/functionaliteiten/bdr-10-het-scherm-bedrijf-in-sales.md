# BDR-10 Het scherm Bedrijf in Sales

**Module:** [Bedrijf](../bedrijf.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een pagina om op te zoeken: een kaart per rubriek met per regel het label links en de waarde rechts, een notitie eronder en de bron als hint bij aanwijzen. Onderaan de kaart met wat nog niet is vastgelegd. Er is niets te wijzigen.
- **Stand in v1:** aan (`sales/sales.js:90-101`, `sales/sales.js:148`, `sales/sales.js:155`).
- **Wie:** de eigenaar; voor ieder ander geeft de route 404 (BDR-02). Wat het scherm dan toont, is niet onderzocht `[onbekend]`.
- **Schermen:** `/sales#bedrijf`, de tab Bedrijf (`sales/sales.js:155`), in Command en op het portaal (`server.mjs:280`, `server.mjs:1241`).
- **Routes, functie of taak:** `toonBedrijf` (`sales/sales.js:90`), roept `GET /api/bedrijf` aan (`sales/sales.js:91`); opgenomen in `SCHERMEN` (`sales/sales.js:148`).
- **Regels:**
  - De kop is een vaste naam van het eigen bedrijf (`sales/sales.js:96`).
  - Een vaste uitleg: registratie, adres, contact en bank wijzig je in Beheer, de rest komt uit het archief (`sales/sales.js:97`).
  - De bron staat als `title` op de rij: `Bron: <titel>`, met `(archief, <datum>)` als er een bron-datum is (`sales/sales.js:92-94`). Sinds de schermreview van 25 november 2026 niet meer als regel onder elk gegeven (`sales/sales.js:92`).
  - Een notitie staat als hint onder de waarde (`sales/sales.js:95`).
  - Opmaak: label en waarde naast elkaar, onder de 600 pixels onder elkaar; de waarde behoudt regeleinden (`sales/sales.css:168-172`).
- **Gegevens:** geen eigen; via `GET /api/bedrijf`.
- **Toets:** `sales/toets.mjs:88` (`bedrijf` staat in `SCHERMEN`), `sales/toets.mjs:103-104` (de hash `#bedrijf`). De weergave zelf heeft geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toonBedrijf` | `sales/sales.js:90-101` |
| `SCHERMEN`, `TABS` | `sales/sales.js:148`, `sales/sales.js:155` |
| opmaak | `sales/sales.css:168-172` |
