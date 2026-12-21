# PUI-09 De mastersheet importeren op de opdrachtregel

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een commando op de pc leest een mastersheet (xlsx) van een project, toont een verslag en schrijft met `--echt` de producten, wijzigingen en levering in de database.
- **Stand in v1:** aan, als commando `node scope/scope.mjs <project-id> <mastersheet.xlsx> [--echt]`; zonder `--echt` schrijft het niets (`scope/scope.mjs:179-201`). `[gecontroleerd]`.
- **Wie:** wie het commando draait op een machine met de database; het opent de database met de rol `eigenaar` (`scope/scope.mjs:189`). De audit staat op de eerste actieve admin (`scope/scope.mjs:194-196`).
- **Schermen:** geen scherm; de pagina Scope en levering noemt de laatste import (PUI-08).
- **Routes, functie of taak:** `leesMastersheet` (`scope/scope.mjs:28-63`), `verslag` (`scope/scope.mjs:83-110`), `importeer` (`scope/scope.mjs:113-141`), het commando (`scope/scope.mjs:180-201`).
- **Regels:**
  - Vijf tabbladen op naam: `Product Master`, `Baseline (V1)`, `Current Committed`, `Change Register` en `Delivery & Logistics`; een product-id volgt een vast patroon (`scope/scope.mjs:16`, `scope/scope.mjs:30-52`). `Current Committed` dient alleen voor de spares van de baseline en de vergelijking (`scope/scope.mjs:37-43`).
  - Getallen met een komma als decimaalteken, prijzen in centen met twee decimalen, Excel-datums naar JJJJ-MM-DD (`scope/scope.mjs:19-24`).
  - Het verslag toont per product waar de eigen som afwijkt van Current Committed, de levering die afwijkt, wijzigingen zonder datum of product en de waarde van portaal en sheet (`scope/scope.mjs:83-110`). De uitvoer bevat ook de eerste twaalf tekens van de sha256 van het bestand (`scope/scope.mjs:186`).
  - Schrijven in één transactie, bijwerken op de sleutel (`project_id`, `product_id` of `wijziging_id`); niets wordt weggehaald (`scope/scope.mjs:112-141`). Een wijziging of levering van een onbekend product wordt overgeslagen (`scope/scope.mjs:124`, `scope/scope.mjs:132`).
  - Elke import is een rij in `scope_import`; audit `scope.import` (`scope/scope.mjs:138-139`, `scope/scope.mjs:196`).
  - Het xlsx-blad wordt gelezen met een maximum van 20000000 (`scope/scope.mjs:25`).
- **Gegevens:** schrijft `scope_product` (met prijzen), `scope_wijziging`, `scope_levering`, `scope_import`; leest `project`, `gebruiker`.
- **Toets:** `scope/toets.mjs` (import tegen de toetsdatabase; kopregel `scope/toets.mjs:1`).
- **Zekerheid:** `[gecontroleerd]`; `leesXlsx` niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesMastersheet`, `verslag`, `importeer`, het commando | `scope/scope.mjs:28`, `scope/scope.mjs:83`, `scope/scope.mjs:113`, `scope/scope.mjs:180` |
| `getal`, `datum` | `scope/scope.mjs:19`, `scope/scope.mjs:24` |
