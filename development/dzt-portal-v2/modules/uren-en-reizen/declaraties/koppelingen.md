# Declaraties: koppelingen

**Module:** [Declaraties](declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wat deze module van andere modules gebruikt

| Module | Wat | Vindplaats |
|---|---|---|
| Uren | `weekOpen` (het weekslot); de stand van de week in `uur_week` | `declaraties.mjs:9`, `declaraties.mjs:61`, `declaraties.mjs:85`; `uren.mjs:39-44` |
| Uren (of de gedeelde hulp) | `audit`, `corrigeerbaar`, `eis`, `isDatum`, `isId`, `isEmail`, `mag` uit `hulp.mjs`; `MODULES` zet `decl.` uit met de module Ritten en bonnen | `declaraties.mjs:8`, `declaraties/bundel.mjs:19`, `hulp.mjs:47`, `hulp.mjs:74-87` |
| Ritten en reiskosten | `MET_AUTO` en `koppelAmex` | `declaraties.mjs:10`, `ritten.mjs:46`, `ritten.mjs:129` |
| Payroll | `teMaken`, `periodeVan`, `periodeNaam`, `maandNaam`, `kop`, `tabel`, `esc` voor de periode en de PDF van de bundel | `declaraties/bundel.mjs:22` |
| Facturen | `eurTekst` uit `geld.mjs`; `maakPdf` uit `factuur_pdf.mjs` (via de server) | `declaraties/bundel.mjs:20`, `server.mjs:199`, `server.mjs:2011` |
| Meldingen (push) | `werkStil` (stille uren en rust) | `declaraties/bundel.mjs:21`, `push.mjs:107` |
| Klantportaal | De Workspace-relay `klantRelay` met het geheim `smtp-relay` | `server.mjs:1760-1764` |
| Sales | `bonLezen` uit `sales/schermen.js` voor het bonvenster van Command | `sales/schermen.js:43`, `app.js:1934` |
| Ritten en reiskosten | Het scherm Ritten en bonnen (`ritten/schermen.js`) toont het blok Bonnen: akkoord van deze module en de correctie van een bon | `ritten/schermen.js:106-108`, `ritten/schermen.js:143`, `ritten/schermen.js:176-199` |
| Ritten en reiskosten | De tab Reiskosten (`werk/scherm.js`) biedt Kosten toevoegen | `werk/scherm.js:3879`, `werk/scherm.js:3908` |

## Wat andere modules van deze module gebruiken

| Module | Wat | Vindplaats |
|---|---|---|
| Facturen | `openBonnen`, `bonOpslag`, `doorbelastBedrag` voor het factuurvoorstel; schrijft `factuur_regel.declaratie_id` | `facturen.mjs:17`, `facturen.mjs:244-248`, `facturen.mjs:348`, `facturen.mjs:369-372` |
| Ritten en reiskosten | `SOORT` voor de reiskosten; concept-bonnen maken; bonnen per project lezen (zonder afgewezen) | `reiskosten.mjs:19`, `reiskosten.mjs:149`, `reiskosten.mjs:200-201` |
| Ritten en reiskosten | Het maandoverzicht Ritten en bonnen leest de bonnen met hun stand; de salarisexport neemt privébonnen van voor 17 november 2026 mee en zet `export_id`; Amex met de hand koppelen aan een bon | `ritten.mjs:158-161`, `ritten.mjs:338`, `ritten/schermen.js:135-142` |
| Ritten en reiskosten | Het ritvenster in Command koppelt parkeerbonnen en opent het bonvenster | `app.js:1814-1870` |
| Payroll | Toont de bonnen met hun stand in het overzicht per medewerker; telt ze niet mee | `payroll/payroll.mjs:15`, `payroll/payroll.mjs:178-179` |
| Bank en AMEX | Leest het adres van `fleur` uit `declaratie_bundel` voor de AMEX-mail; leest `declaratie.amex_id` en open Amex-bonnen | `amex/fleurmail.mjs:17`, `amex/fleurmail.mjs:77`, `amex/amex.mjs:116`, `amex/amex.mjs:164` |
| Command | Het menu-item Uren ook voor wie alleen `decl.eigen` heeft; Instellingen › Tarieven toont de opslagkaart | `app.js:240`, `app.js:3172-3176` |
| Schil | Het menu-item Ritten en bonnen in het portaal (met `rit.overzicht`) leidt naar het scherm waar Bonnen: akkoord in staat | `dzt-schil.js:683` |
| Kern (SQL-poort) | `IN_BUNDEL()` staat in de lijst van toegestane bouwstenen | `sql-poort.mjs:105` |

## Extern

| Wat | Waarheen | Wat gaat erheen | Vindplaats |
|---|---|---|---|
| De dagmail | Het vaste adres van de eigenaar, via de Workspace-relay | wie, datum, soort, bedrag van wachtende bonnen; de link; de reden dat de bundel wacht | `declaraties/bundel.mjs:125-143`, `server.mjs:1760-1764` |
| De bundel aan `vcsw` | Het adres uit de instelling, via de relay | per medewerker naam, aantal en totaal, als tekst en PDF | `declaraties/bundel.mjs:190-195` |
| De bundel aan `fleur` | Het adres uit de instelling, via de relay | per bon medewerker, datum, soort, omschrijving, bedrag en btw; de bonbestanden als bijlage | `declaraties/bundel.mjs:196-198` |

Wat terugkomt: alleen de stand van de relay (`geaccepteerd`, `mislukt`, `onbekend`) en een korte reden (`declaraties/bundel.mjs:200-202`). Geen antwoord van de ontvanger wordt gelezen; een antwoord op de dagmail telt niet als akkoord (`declaraties/bundel.mjs:140`).

## Claude (MCP)

Geen MCP-tool van deze module gevonden: geen treffer op `declarat` in `urenmcp/` en geen treffer in [inventaris/mcp-tools.md](../../../inventaris/mcp-tools.md) `[gecontroleerd]`. Volgens het commentaar stuurt een sessie of de geplande ronde van Claude de bundel niet zelf (`declaraties/bundel.mjs:17`); het commando op de pc mag Claude op het woord van de eigenaar draaien (`declaraties/bundel.mjs:239`).
