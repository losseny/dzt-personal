# BDR-02 Alleen de eigenaar, ook op het portaal

**Module:** [Bedrijf](../bedrijf.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het overzicht is alleen voor de eigenaar. Ieder ander krijgt hetzelfde antwoord als bij een route die niet bestaat. Op de host van het portaal is de route opengezet voor de eigenaar, net als de pagina `/sales`.
- **Stand in v1:** aan (`bedrijf/bedrijf.mjs:92`, `server.mjs:301`).
- **Wie:** het slot zelf geldt voor iedereen.
- **Schermen:** geen eigen scherm; geldt voor het scherm Bedrijf in Sales.
- **Routes, functie of taak:** de controle in `GET /api/bedrijf` (`bedrijf/bedrijf.mjs:92`); de lijst `PORTAAL_EIGENAAR_ROUTES` (`server.mjs:281`, regel voor `bedrijf` op `server.mjs:301`) en `PORTAAL_EIGENAAR_SCHIL` met `/sales`, `/sales.js` en `/sales.css` (`server.mjs:280`), getoetst door `portaalEigenaarMag` (`server.mjs:309`).
- **Regels:**
  - Drie voorwaarden samen: recht `cc.eigenaar`, e-mail gelijk aan de meegegeven `eigenaar` en geen agent-account (`bedrijf/bedrijf.mjs:92`). De server geeft `EIGENAAR` mee (`server.mjs:943`); dat adres staat hard in `server.mjs:316` (adres niet overgenomen).
  - Weigering is `404` met tekst `onbekend`, geen 403 (`bedrijf/bedrijf.mjs:92`, `hulp.mjs:5`).
  - Op het portaal staat `GET /api/bedrijf` in dezelfde regel als `geld`, `geldcategorieen` en `geldindelen` (`server.mjs:301`).
- **Gegevens:** geen.
- **Toets:** `bedrijf/toets.mjs:82-96`: de eigenaar 200 in Command en op het portaal; een ander account met de rol admin, een medewerker en een account met de rol finance krijgen 404 en geen gegevens; zonder account geen gegevens. `bedrijf/toets.mjs:97-98`: `/sales` op het portaal 200 voor de eigenaar, 404 voor een medewerker. `portaal/toets.mjs:14` en `portaal/toets.mjs:35` noemen de route.
- **Zekerheid:** `[gecontroleerd]`. Wat `/sales` in Command doet voor wie geen eigenaar is, is niet onderzocht `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| de controle | `bedrijf/bedrijf.mjs:92` |
| `PORTAAL_EIGENAAR_SCHIL` | `server.mjs:280` |
| `PORTAAL_EIGENAAR_ROUTES` | `server.mjs:281`, `server.mjs:301` |
| `portaalEigenaarMag` | `server.mjs:309` |
| `eis`, `mag` | `hulp.mjs:5`, `hulp.mjs:11` |
