# Bank en AMEX: koppelingen

**Module:** [Bank en AMEX](bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

| Module | Wat | Vindplaats |
|---|---|---|
| Facturen | `OPEN_CENT` wordt gebruikt in `facturen.mjs`; koppelen zet `factuur.betaald_op`; terug naar niet betaald bij de factuur wist de koppeling in `bank_transactie` | `facturen.mjs:18`, `bank.mjs:194`, `facturen.mjs:605` |
| Facturen | Het scherm Geld leest `GET /api/facturen`, `GET /api/facturenharvest`, `GET /api/factureerbaar`, `GET /api/povoorstellen`; de tabs Verkoop staan in dezelfde `geldTabs` | `sales/schermen.js:1047-1050`, `sales/schermen.js:995-998` |
| Ritten en reiskosten | `POST /api/amexinvoer` en `POST /api/amexkoppel` staan in `ritten.mjs` en gebruiken `pasRegelsToe`, `deelIn`, `agendaProjecten`, `voorstelRonde`, `leesAfschrift` en `pdfWoorden` van deze module; `koppelAmex` koppelt een rit of bon met AMEX op bedrag en datum; `REISACHTIG` wordt geïmporteerd | `ritten.mjs:12-14`, `ritten.mjs:128-141`, `ritten.mjs:384-434` |
| Ritten en reiskosten | Het scherm Ritten heeft ook een invoerveld voor AMEX en de knop om te koppelen | `ritten/schermen.js:238`, `ritten/schermen.js:246` |
| Ritten en reiskosten | `reiskosten.mjs` leest `amex_transactie`; `deelIn` leest `reis_boeking` en `reis` | `reiskosten.mjs:229`, `amex/amex.mjs:162`, `amex/amex.mjs:202` |
| Ritten en reiskosten | De module Ritten en bonnen per persoon uit haalt ook rechten die met `amex.` beginnen weg | `hulp.mjs:47` |
| Declaraties | `declaratie.amex_id` en bonnen met `betaald = 'amex'`; het adres van de boekhouder uit `bundelInstelling`; het scherm Geld telt bonnen zonder bon | `amex/amex.mjs:116`, `amex/amex.mjs:164`, `amex/fleurmail.mjs:17`, `amex/fleurmail.mjs:41`, `bank.mjs:285` |
| Inkoop | `ibanGeldig`, `normIban`, `pain001` en `betaalInstelling` voor de vergoeding; het scherm Geld leest `GET /api/inkoop` | `amex/amex.mjs:12-13`, `sales/schermen.js:1048` |
| Uren | `agendaSuggesties` en `projectVoorstellen` voor het project uit de agenda; uren van de eigenaar per dag; `GET /api/geld` telt ingediende weken | `amex/amex.mjs:214-217`, `amex/amex.mjs:131-132`, `bank.mjs:284` |
| Kantoor | `zakelijkVoorChief` filtert de agenda | `amex/amex.mjs:175` |
| Mail | `feestdag` voor het verzendmoment | `amex/fleurmail.mjs:18` |
| Care | Het scherm Geld leest `GET /api/care` | `sales/schermen.js:1048` |
| Privé (Financiën) | `financien/routes.mjs` leest `bank_transactie`, `bank_import`, `amex_transactie`, `geld_categorie` en gebruikt `OPEN_CENT` en `tegenpartij` | `financien/routes.mjs:16`, `financien/routes.mjs:46-52` |
| Orders, Klantportaal | Gebruiken `OPEN_CENT` | `orders/orders.mjs:24`, `klantportaal/routes.mjs:18` |
| Geheimen en koppelingen | `sleutel-drive-amex.mjs` zet de toestemming voor Drive met `DRIVE_GEHEIM`; `drive.mjs` geeft het token | `sleutel-drive-amex.mjs:7`, `amex/amex.mjs:470` |
| Offertes | De schermen van deze module staan in `sales/schermen.js` en worden gestart vanuit `sales/sales.js` | `sales/schermen.js:989-1249`, `sales/sales.js:148` |
| Command | Doorsturen van `#geld` naar `/sales` op het portaal; offline klaarzetten van `GET /api/geld` | `app.js:114-118`, `app.js:5289` |
| Menu | Geld onder Bedrijf | `dzt-schil.js:673` |
| Werk | `werk/dubbel.mjs` verplaatst ook verwijzingen in `geld_regel.amex_project_id` en `amex_transactie.voorstel_project_id` | `werk/dubbel.mjs:58` (alleen het commentaar gelezen) |

## Extern

| Wat | Wat gaat erheen en wat komt terug | Vindplaats |
|---|---|---|
| ABN AMRO | Geen verbinding: de eigenaar downloadt een bestand en leest het in | `bank.mjs:2`, `sales/schermen.js:1040` |
| American Express | Geen verbinding: CSV of PDF van het afschrift | `ritten.mjs:384-390` |
| PyMuPDF (Python op de server) | De PDF gaat via stdin naar een Python-proces; terug komen de woorden met hun plek | `amex/pdf.mjs:12-36` |
| Taalmodel via `vraagClaudeCli` (`haiku`) | De opdracht met open regels, eerdere zakelijke keuzes, zakelijke agenda en projecten; terug een JSON-lijst met voorstellen | `amex/amex.mjs:273-287`, `server.mjs:1768`, `server.mjs:2024` |
| Google Agenda (`leesAgendaKort`) | Afspraken van de eigenaar per periode van hooguit 31 dagen | `amex/amex.mjs:173-186`, `server.mjs:2023` |
| Google Drive (`www.googleapis.com/drive/v3`, `upload/drive/v3`) | Zoeken in de map, uploaden of vervangen, teruglezen | `amex/amex.mjs:341-356` |
| Workspace-relay (`klantRelay`) | Een mail met onderwerp, tekst en Excel-bijlage aan het vaste adres; terug een stand | `amex/fleurmail.mjs:64-66`, `server.mjs:2029` |
| De bank van DZT | Een pain.001-bestand dat de eigenaar zelf uploadt | `amex/amex.mjs:480-491` |

## Claude (MCP)

Geen MCP-tool van deze module gevonden ([inventaris/mcp-tools.md](../../../inventaris/mcp-tools.md) noemt niets over AMEX, bank of geld). In `mcp.mjs` en `urenmcp/` staat niets over `amex`, `bank_transactie` of de routes van deze module (zoeken op die namen).
