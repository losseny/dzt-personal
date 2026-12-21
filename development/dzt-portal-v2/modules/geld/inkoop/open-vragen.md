# Inkoop: open vragen en niet onderzocht

**Module:** [Inkoop](inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens

1. Staat de sleutel `inkoopfactuur` in productie op `aan`, `schaduw` of `uit`? De migratie begint op `schaduw`
   (`migraties/1059-inkoopfactuur.sql:35`); het scherm zegt dat facturen pas komen bij `aan` (`sales/schermen.js:1824`).
2. Staan `inkoop_exact`.`aan` en `verkoop_exact`.`aan` in productie aan en zijn de adressen gezet? De adressen zet alleen het commando
   (`inkoop/exact.mjs:229-256`).
3. Is de tweede entiteit nog nodig, nu elke batch van de eerste gaat (`inkoop/inkoop.mjs:341-345`)?
4. Is "label weg = betaald" in alle gevallen bedoeld, ook als het label om een andere reden verdwijnt (zie knelpunt 4)?
5. Wat moet er gebeuren met een Exact-mail op `onbekend` (zie knelpunt 13)?
6. Hoort `verkoopRonde` bij Inkoop of bij Facturen (zie knelpunt 14)?

## Buiten de code

- De stand in productie: aantallen rijen, standen in `inkoop_exact`, of de relay en beide Gmail-koppelingen werken. Niet onderzocht.
- De root-`CLAUDE.md` (secties "Zoeken en inkoopfacturen" en "Inkoopfactuur naar Exact") en het plan "inkoopfacturen en
  betaaloverzicht": buiten de repo, niet gelezen.
- Of de bank het pain.001-bestand met `NOTPROVIDED` als BIC accepteert bij een andere bank dan die met code `ABNA`
  (`inkoop/batch.mjs:84`) `[onbekend]`.

## Niet onderzocht in de code

- `mail/gmail/index.mjs` (`factuurLabel`, `draadInkomend`, `bijlage`), `klantportaal/smtp.mjs` (`stuurViaRelay`), `po/po.mjs`
  (`pdfTekst`), `dag/routes.mjs` (`bestandSoort`): gebruikt, niet gelezen.
- Hoe de mailweging de soort `factuur` bepaalt (`mail/acties.mjs`, `mail/weging.mjs`): module `mail-weging-en-concepten`.
- `inkoop/toets.mjs`: alleen de koppen van de blokken en de regels die op routes zoeken; niet elke bewering.
- `amex/amex.mjs` na de import van `pain001` en `betaalInstelling`.
