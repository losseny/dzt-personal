# RIT-28 Het vak Reiskosten bij een project

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de projectpagina staat een vak Reiskosten: de bonnen op het project met totaal en wat al doorbelast is; bij een reisbudget ook een regel met budget, besteed en rest, uitgesplitst in reisuren, auto en bonnen. Een knop opent de tab (RIT-29).
- **Stand in v1:** aan; geen flag (`reiskosten.mjs:282-296`).
- **Wie:** de projectleider van dat project en de eigenaar; alleen met `werk.gebruiken` en niet de rol stagiair of partner. Ieder ander krijgt 404 (`reiskosten.mjs:268-272`). De eigenaar is het account met `cc.eigenaar` en het e-mailadres van de eigenaar, niet het agent-account (`reiskosten.mjs:277-279`).
- **Schermen:** Werk, de projectpagina (`werk/scherm.js:2247`, `werk/scherm.js:3793-3801`, `werk/scherm.js:3804-3822`; module Projecten). Bij 404 verdwijnt het vak (`werk/scherm.js:3800`).
- **Routes, functie of taak:** `GET /api/projectreiskosten/:id` (`reiskosten.mjs:282`); de rekening `reisOverzicht` (RIT-29). Op de hosts van Werk toegestaan via `WERK_PAD` (`server.mjs:250`).
- **Regels:**
  - De posten in het vak zijn alleen de bonnen; het totaal telt alleen bevestigde bonnen met btw (`reiskosten.mjs:285`, `reiskosten.mjs:288-289`).
  - Het deel `reis` geeft reisuren (minuten, bedrag, het aantal zonder tarief), auto (km, bedrag), bonnen zonder btw met opslag, overig (rit zonder auto en kaart), de opslag en het besteed bedrag (`reiskosten.mjs:291-294`).
  - `mag_budget` is waar voor de eigenaar (`reiskosten.mjs:290`).
  - Het scherm toont een waarschuwing vanaf 80 procent van het budget (`werk/scherm.js:3819`).
- **Gegevens:** leest wat `reisOverzicht` leest (RIT-29).
- **Toets:** `reiskosten-toets.mjs:99-133` (alleen bevestigde posten; de stagiair, een collega en een andere admin zien niets; budget; wat van het budget afgaat).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/projectreiskosten/:id'`, `magReiskosten`, `baas`, `reiskostenBlok`, `budgetRegel` | `reiskosten.mjs:282`, `reiskosten.mjs:269`, `reiskosten.mjs:279`, `werk/scherm.js:3793`, `werk/scherm.js:3804` |
