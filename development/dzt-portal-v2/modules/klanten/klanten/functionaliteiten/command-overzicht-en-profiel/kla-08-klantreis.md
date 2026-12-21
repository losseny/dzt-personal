# KLA-08 Klantreis

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een balk van tien vaste stappen (Klant, Kans, Gesprek, Offerte, Akkoord, Project, Taken, Oplevering, Factuur, Nazorg) met per stap klaar, bezig of open, de huidige stap en eronder de gaten: wat er is maar nergens aan hangt.
- **Stand in v1:** aan, zonder flag (`klanten/routes.mjs:303-304`). `[gecontroleerd]`.
- **Wie:** `offerte.lezen` en `deal.lezen`, nooit het agent-account (`klanten/routes.mjs:304`).
- **Schermen:** Command `#klant/<id>`, blok Klantreis (`app.js:9135-9137`).
- **Routes, functie of taak:** onderdeel van `GET /api/klanten/:id` (`klanten/routes.mjs:370`); `leesReisFeiten` en `klantreis` (`klanten/reis.mjs:51-79`, `klanten/reis.mjs:18-48`).
- **Regels:** de stappen (`klanten/reis.mjs:9-10`); de stand per stap uit tellingen (`klanten/reis.mjs:22-33`); de huidige stap is de eerste die bezig is, anders de eerste open stap na de laatste klare (`klanten/reis.mjs:35-36`); gaten: offerte zonder kans, kans op Proposal of Negotiation zonder offerte, akkoord zonder project, open ticket zonder project, open stappen uit notities die geen projecttaak zijn (`klanten/reis.mjs:38-46`); geen project vóór het akkoord is geen gat (`klanten/reis.mjs:44`). Geen opgeslagen stand en geen bedragen (`klanten/reis.mjs:4`); privé-notities en geannuleerde facturen tellen niet (`klanten/reis.mjs:50`). Een fout laat het profiel staan, met alleen een code in het log (`klanten/routes.mjs:304`).
- **Gegevens:** leest `offerte`, `deal`, `notitie`, `klant_document`, `project`, `projectstap`, `oplevering`, `oplevering_punt`, `factuur`, `care_contract`, `werkitem`, `dossier_item` (`klanten/reis.mjs:53-72`).
- **Toets:** `klanten/toets-documenten.mjs:17-40` (puur), `klanten/toets-documenten.mjs:69` (de leesronde tegen het schema).
- **Zekerheid:** `[gecontroleerd]`. De tellingen gaan alleen over de klant zelf, niet over zijn eindklanten (`klanten/reis.mjs:53-72`).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `klantreis`, `leesReisFeiten`, `STAPPEN` | `klanten/reis.mjs:18`, `klanten/reis.mjs:51`, `klanten/reis.mjs:9` |
