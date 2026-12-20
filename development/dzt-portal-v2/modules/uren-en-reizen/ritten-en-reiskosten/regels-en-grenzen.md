# Ritten en reiskosten: regels en grenzen

**Module:** [Ritten en reiskosten](ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Sloten

- **Het weekslot.** Een rit in een ingediende of goedgekeurde week is niet te maken, te wijzigen of weg te halen (`ritten.mjs:174`, `ritten.mjs:215`, `uren.mjs:39-44`). Na goedkeuring alleen een correctie door een beoordelaar (`hulp.mjs:74-87`). Een concept uit een reis komt nooit in zo'n week (`reiskosten.mjs:146-148`).
- **Alleen de eigen rit.** Wijzigen en weghalen kan alleen de eigenaar van de rit; voor een ander bestaat de rit niet (404) (`ritten.mjs:173`). Lezen van een ander alleen met `rit.overzicht` (`ritten.mjs:170`).
- **Eén antwoord.** Eén rit per agendapunt en één per dag zonder agendapunt, afgedwongen met unieke indexen (`migraties/016-ritten.sql:24-25`, `ritten.mjs:177`).
- **Gelijktijdig wijzigen.** `row_version` bij het wijzigen van een rit en van het vertrekadres (`ritten.mjs:224`, `vertrekadres.mjs:60`); weghalen controleert het niet (`ritten.mjs:246-251`).
- **Eén keer exporteren.** Een rit of bon met een `export_id` komt nooit in een volgende batch; de tabel `rit_export` wordt vergrendeld tijdens een export (`ritten.mjs:149`, `ritten.mjs:330`, `ritten.mjs:337-338`).
- **Eén keer factureren.** Een rit staat op hooguit één factuurregel die niet vrij is (`migraties/017-ritten-export-factuur-amex.sql:36`, `ritten.mjs:66`).
- **Tarieven alleen toevoegen.** `rit_tarief` en `rit_doorbelasting` weigeren wijzigen en verwijderen (`migraties/016-ritten.sql:38`, `migraties/017-ritten-export-factuur-amex.sql:29`).
- **Amex één keer.** Een afschrijving hangt aan hooguit één rit (`migraties/017-ritten-export-factuur-amex.sql:60`) en wordt alleen gekoppeld als ze nergens aan hangt (`ritten.mjs:128`).
- **De eigenaar.** Amex inlezen, koppelen en zien: alleen het account met `cc.eigenaar` en het e-mailadres van de eigenaar, niet het agent-account (`ritten.mjs:169`). Hetzelfde voor reisbudget, tarief en opslag (`reiskosten.mjs:279`, `reiskosten.mjs:304`). Rechten die met `tarief.` beginnen houdt alleen de eigenaar (`server.mjs:321-322`, `server.mjs:524`).
- **Reiskosten per project.** Alleen de projectleider en de eigenaar; ieder ander 404 (`reiskosten.mjs:268-272`).
- **Module per persoon uit.** Staat de module Ritten en bonnen uit voor iemand, dan vallen alle rechten die met `rit.`, `decl.` of `amex.` beginnen weg (`hulp.mjs:47`, `hulp.mjs:59`, `server.mjs:524`).
- **Hosts.** Op het oude urenadres bestaan alleen de routes in `UREN_PAD`: wel `ritten`, `ritvergoeding`, `ritafstand`, `mijnvertrekadres`, `rittenoverzicht`, `ritnalopen`, de correctie en `ritexport`; niet `rittarieven`, `ritdoorbelasting`, `amexinvoer` en `amexkoppel` (`server.mjs:239`). Op de hosts van Werk alleen `projectreiskosten` van deze module (`server.mjs:250`). De rol stagiair op `app.` heeft alleen `ritten` en `ritvergoeding` (`server.mjs:330`). Op het portaal staan `amexinvoer` en `amexkoppel` in de lijst van de eigenaar (`server.mjs:303`).

## Audit

| Actie | Waar |
|---|---|
| `rit.aangemaakt` (datum, vervoer, betaald) | `ritten.mjs:219` |
| `rit.gewijzigd` (vervoer, betaald) | `ritten.mjs:231` |
| `rit.gecorrigeerd` (reden, voor en na) | `ritten.mjs:242-243` |
| `rit.verwijderd` | `ritten.mjs:249` |
| `rit.export` (tot, aantal, totaal) | `ritten.mjs:340` |
| `rit.export_verwerkt` | `ritten.mjs:364` |
| `rit.doorbelasting` (tarief, ingangsdatum) | `ritten.mjs:379` |
| `rit.tarief` (vervoer, tarief, ingangsdatum) | `ritten.mjs:447` |
| `amex.import` (regels, nieuw, gekoppeld) | `ritten.mjs:411` |
| `amex.gekoppeld` (amex_id) | `ritten.mjs:433` |
| `vertrekadres.gewijzigd`, `vertrekadres.gewist` (zonder adres) | `vertrekadres.mjs:67` |
| `project.reiskosten` (welke velden) | `reiskosten.mjs:315` |
| `reis_gepland.aangemaakt`, `reis_gepland.verwijderd` | `reiskosten.mjs:328`, `reiskosten.mjs:335` |

De reiskostenautomaat schrijft geen audit; in het log alleen tellingen en codes (`server.mjs:1933`).

## Idempotentie

- Een POST vraagt een Idempotency-Key; dezelfde sleutel geeft het eerste antwoord (`server.mjs:1133-1134`). De schermen sturen een sleutel mee (`app.js:1705`, `ritten/schermen.js:42`, `ritten/schermen.js:217`).
- Amex: dezelfde regel uit een CSV geeft dezelfde sleutel en wordt overgeslagen; een PDF-regel die er al staat ook (`ritten.mjs:117-119`, `ritten.mjs:394-404`).
- Reiskosten: een boeking per mailbericht, een concept per bron, één todo per reis (`reiskosten.mjs:87`, `reiskosten.mjs:150`, `reiskosten.mjs:157`).

## Privacy

- Het vertrekadres ziet alleen de medewerker zelf; het staat in een eigen tabel en nooit in een antwoord van de routeberekening of in de audit (`vertrekadres.mjs:6-7`, `vertrekadres.mjs:72`, `migraties/024-vertrekadres.sql:3-4`).
- De medewerker leest de tarieftabel niet; alleen het bedrag voor eigen auto (`ritten.mjs:186`, `ritten.mjs:201-210`).
- De omschrijving van een kaartregel in de reiskosten ziet alleen de eigenaar (`reiskosten.mjs:232`).
- Uit de mail alleen datum, plaats, naam, nummer en bedrag; geen mailinhoud (`migraties/1270-reiskosten-buitenland.sql:30`).
- De CSV-export bevat naam en e-mail van de medewerker (`ritten.mjs:345`).
- Geen GPS; de afstand is wat de medewerker invult (`ritten.mjs:5`, `migraties/016-ritten.sql:2`).

## Wat de module nooit doet

- Nooit een rit uit een voorstel opslaan zonder klik (`ritnalopen.mjs:4-5`, `ritten/schermen.js:95`).
- Nooit iets versturen of in Gmail wijzigen vanuit de reiskostenautomaat (`reiskosten.mjs:12`).
- Een concept telt niet als besteed, niet in de export en niet in het overzicht van bonnen (`ritten.mjs:159`, `ritten.mjs:273`, `reiskosten.mjs:250`).
