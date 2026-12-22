# Opbouw: datum en tijd met Luxon

> **Status:** gebouwd; staat in `main` van `~/Projects/dzt-portal-v2` (commit `bdafe86`) en van `~/Projects/templates/nestjs-api` (commit `4f1d627`), samengevoegd op 22 december 2026 na akkoord van Losseny: *"merge maar"*
> **Bijgewerkt tot:** 22 december 2026

**Hoort bij:** [opbouw.md](opbouw.md); vult regel 9 en 10 in van [regels-voor-de-template.md](regels-voor-de-template.md).

**Waarom dit bestand bestaat:** Losseny, 22 december 2026: *"waarom gebruik je niet luxon voor klok dingen??"*

## Besloten door Losseny (22 december 2026)

Luxon in beide projecten, in plaats van een eigen klok: *"ik ben het eens met de gebruik van luxon"*.

## Hoe het is ingevuld (Claude)

- De linter verbiedt `Date` in `src`. Een test zet de tijd met `Settings.now` van Luxon.
- De instelling `TIME_ZONE` bepaalt wanneer een dag of week begint, standaard `Europe/Amsterdam`. Dit was een keuze van Claude, gemeld voor
  het samenvoegen.
- In het portaal heet `Duration` nu `Minutes`, omdat Luxon zelf ook een `Duration` heeft.
