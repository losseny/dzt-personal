# PUI-43 Welke licentierij actueel is

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per SLC is één rij actueel; een nieuwe rij uit de mail wordt dat alleen volgens vaste voorrangsregels, de oude blijft als geschiedenis.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen; het overzicht en de projectpagina tonen alleen actuele rijen (`licentie/licentie.mjs:340`, `licentie/licentie.mjs:266`).
- **Routes, functie of taak:** `bewaar` (`licentie/licentie.mjs:138-157`), `wint` (`licentie/licentie.mjs:95-102`).
- **Regels:**
  - Idempotent op SLC, bericht en bestand: een tweede keer geeft `al` (`licentie/licentie.mjs:143`, `migraties/1331-project-auto.sql:50`).
  - Een slot per SLC voor de duur van de transactie (`licentie/licentie.mjs:142`).
  - Voorrang: een quote alleen boven niets of een oudere quote; boven een hand-rij alleen met een nieuwere maildatum; een agreement altijd boven een quote of melding; tussen agreements de latere einddatum, bij gelijk de nieuwste mail (`licentie/licentie.mjs:91-102`).
  - Wint een agreement zonder zekere klant van een hand-rij met klant, dan blijven klant en project van de hand staan (`licentie/licentie.mjs:147-148`).
  - Een quote krijgt nooit Care-datums (`licentie/licentie.mjs:149-152`).
  - De database staat één actuele rij per SLC toe (`migraties/1331-project-auto.sql:54`).
  - Audit `licentie.gelezen` zonder gebruiker (`licentie/licentie.mjs:153`).
- **Gegevens:** schrijft en leest `licentie`.
- **Toets:** `licentie/toets.mjs:66`, `licentie/toets.mjs:138`, `licentie/toets.mjs:153`, `licentie/toets.mjs:166`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bewaar`, `wint` | `licentie/licentie.mjs:138`, `licentie/licentie.mjs:95` |
