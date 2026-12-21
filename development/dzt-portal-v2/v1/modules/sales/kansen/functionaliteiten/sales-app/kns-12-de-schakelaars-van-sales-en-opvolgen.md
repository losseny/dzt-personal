# KNS-12 De schakelaars van Sales en Opvolgen zetten op de server

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** twee scripts zetten of lezen de flags `salesapp` en `cc.opvolgen` en tonen een stand.
- **Stand in v1:** aan (scripts in `package.json`: `salesapp` en `opvolgen`, `package.json:98`, `package.json:165`). `[gecontroleerd]`.
- **Wie:** wie op de server `npm run` kan draaien; de scripts openen de database als eigenaar (`scripts/salesapp.mjs:9`, `scripts/opvolgen.mjs:9`).
- **Schermen:** geen scherm (PowerShell op de server).
- **Routes, functie of taak:** `npm run salesapp -- stand | aan | uit` (`scripts/salesapp.mjs:1-17`); `npm run opvolgen -- stand | aan | uit` (`scripts/opvolgen.mjs:1-15`).
- **Regels:** `salesapp` toont ook of `sales_aud` in `config.json` staat en welke rollen `sales.gebruiken` hebben (`scripts/salesapp.mjs:13-16`). `opvolgen` meldt als de flag niet bestaat en toont of de Notion-sleutel `notion-cc` aanwezig is en de tellingen per soort in `deal_opvolging` (`scripts/opvolgen.mjs:11-14`).
- **Gegevens:** schrijft `feature_flag`; leest `rol_permissie`, `deal_opvolging`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`. De scripts staan in `scripts/`, dat volgens de indeling bij Uitrol en bewaking hoort.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `scripts/salesapp.mjs`, `scripts/opvolgen.mjs` | `scripts/salesapp.mjs:7`, `scripts/opvolgen.mjs:7` |
