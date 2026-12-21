# Declaraties: open vragen

**Module:** [Declaraties](declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens (Dennie, Losseny)

1. Staat de schakelaar `declaratie_bundel.aan` in productie aan en zijn de adressen gezet? De migratie zet hem aan (`migraties/1321-declaratie-akkoord.sql:30`); de stand in productie is `[onbekend]`.
2. Is de grens per dag in productie nog 7500 cent? `[onbekend]`
3. Welke bundelrijen staan in productie op `bezig` of `onbekend` en wie zet die terug? (knelpunt 5)
4. Hoort Kosten toevoegen ook op de hosts van Werk te werken? (knelpunt 3)
5. Moet een afgewezen bon na een aanpassing door de medewerker opnieuw op de eigenaar wachten, zoals de code nu doet? (knelpunt 8)
6. Wie heeft in productie `rit.overzicht` en ziet dus alle bonbestanden? (knelpunt 10)

## Buiten de code

- De stand van `rol_permissie` en `gebruiker_uit` in productie `[onbekend]`.
- Of de relay in productie een geldig geheim `smtp-relay` heeft (`server.mjs:1761-1763`) `[onbekend]`.
- Hoeveel bonnen en hoeveel bytes aan bestanden `declaratie` in productie bevat `[onbekend]`.

## Niet onderzocht

- `docs/`: de treffers op "declarat" (onder meer `docs/DZT-Command-Center-Bouwplan-Claude-Code.md`, `docs/inventarisatie.md`) zijn niet geopend.
- De afhandeling van `idempotency-key` en van een bestand als antwoord in `server.mjs`.
- Wat de wachtrij van Command doet bij een 409 op een wachtende bon (module Command).
- Hoe `elke` de taak plant, bewaakt en de stand bewaart (`achtergrond.mjs`).
- De concept-bonnen maken (`reiskosten.mjs:149`) en de reiskosten per project (module Ritten en reiskosten).
- Het factuurvoorstel met bonnen in `facturen.mjs` buiten de gezochte regels (module Facturen).
- Het overzicht per medewerker in `payroll/payroll.mjs` (module Payroll).

## Verkeerd ingedeeld

Geen bestand uit de bronnen van deze module hoort volgens deze lezing bij een andere module. Wel staan delen van deze module in bestanden van andere modules: het blok Bonnen: akkoord en de correctie van een bon in `ritten/schermen.js` (module Ritten en reiskosten) en Kosten toevoegen in `werk/scherm.js`.
