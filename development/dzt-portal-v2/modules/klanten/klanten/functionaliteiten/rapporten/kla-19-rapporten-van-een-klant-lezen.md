# KLA-19 Rapporten van een klant lezen

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de lijst van rapporten (PDF's zoals Health Check-rapporten) van één klant, nieuwste eerst, zonder de bytes, met de soorten en zichten.
- **Stand in v1:** aan, zonder flag (`klanten/documenten.mjs:55-59`). `[gecontroleerd]`.
- **Wie:** elk account behalve het agent-account (`klanten/documenten.mjs:48`, `klanten/documenten.mjs:56`); vertrouwelijke rapporten alleen voor de eigenaar en de projectleider (KLA-23).
- **Schermen:** geen aanroep van deze route gevonden in `app.js`, `werk/scherm.js` of de koppelingen. De klantkaarten krijgen de rapporten mee in hun eigen antwoord: Command in `GET /api/klanten/:id` (`klanten/routes.mjs:299-302`), het portaal in `GET /api/werkklant/:id` (`klanten/team.mjs:119-120`).
- **Routes, functie of taak:** `GET /api/klanten/:id/documenten` (`klanten/documenten.mjs:55`).
- **Regels:** per klant, op datum en id aflopend (`klanten/documenten.mjs:57`); met de projectnaam (`klanten/documenten.mjs:51-52`); het zicht via `magZichtSql` (`klanten/documenten.mjs:57`). Alleen de klant zelf, niet zijn eindklanten (`klanten/documenten.mjs:57`).
- **Gegevens:** leest `klant_document`, `project`.
- **Toets:** `klanten/toets-documenten.mjs:90`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/klanten/:id/documenten'`, `LIJST` | `klanten/documenten.mjs:55`, `klanten/documenten.mjs:51` |
