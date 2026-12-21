# PUI-32 De getekende pakbon uploaden en openen

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na levering upload het team een foto of PDF van de getekende pakbon; die komt als eigen document in Reports, zodat Mijn DZT de getekende toont.
- **Stand in v1:** achter de flag `werk` (false). `[gecontroleerd]`.
- **Wie:** het team één keer; daarna vervangt alleen de eigenaar hem (`pakbon/pakbon.mjs:150`, `pakbon/pakbon.mjs:161`).
- **Schermen:** Getekende uploaden of Vervang getekende per pakbon op `/pakbon` en `/pakbon#<project>`, met de camera of een bestand; het label getekend opent hem (`pakbon/scherm.js:8-24`, `pakbon/scherm.js:27`).
- **Routes, functie of taak:** `POST /api/pakbon/:id/getekend` (`pakbon/pakbon.mjs:146-166`), `GET /api/pakbon/:id/getekend` (`pakbon/pakbon.mjs:168-173`).
- **Regels:**
  - Alleen PDF, JPEG of PNG, herkend aan de eerste bytes van de base64; hooguit 10 MB (`pakbon/pakbon.mjs:26-28`, `pakbon/pakbon.mjs:151-154`). Het verzoek mag hooguit 14500000 bytes zijn (`server.mjs:1621`).
  - Een foto wordt een PDF van één A4-blad (`pakbon/pakbon.mjs:155`).
  - Het document krijgt de titel van de pakbon plus ` v2` en een datum die nooit voor de ongetekende ligt (`pakbon/pakbon.mjs:157-159`).
  - De update is voorwaardelijk: twee tegelijk geeft er één, de ander 409 (`pakbon/pakbon.mjs:160-162`).
  - Audit `document.opgeslagen` en `pakbon.getekend` met of hij vervangen is (`pakbon/pakbon.mjs:163-164`).
  - DZT Regels zet na een getekende pakbon een rij Factureren op Open (regel `pakbon_getekend`, `regels/kern.mjs:87-92`; module Regels).
- **Gegevens:** schrijft `klant_document`, `pakbon` (`getekend_document_id`, `getekend_op`, `getekend_door`).
- **Toets:** `pakbon/toets.mjs:98`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/pakbon/:id/getekend'`, `'GET /api/pakbon/:id/getekend'`, `SOORT` | `pakbon/pakbon.mjs:146`, `pakbon/pakbon.mjs:168`, `pakbon/pakbon.mjs:28` |
| `tekenKnop` | `pakbon/scherm.js:8` |
