# Opbouw: de structuur van de tests

> **Status:** gebouwd; staat in `main` van `~/Projects/dzt-portal-v2` (commit `647047c`) en van `~/Projects/templates/nestjs-api` (commit `f50232d`), samengevoegd op 22 december 2026 na akkoord van Losseny: *"merge hem maar"*
> **Bijgewerkt tot:** 22 december 2026

**Hoort bij:** [opbouw.md](opbouw.md).

**Waarom dit bestand bestaat:** Losseny, 22 december 2026: *"Ook wil ik een structuur in de tests."*

## Besloten door Losseny (22 december 2026)

| Onderwerp | Besluit |
|---|---|
| Indeling | dezelfde mappen als de code: `unit`, `architecture`, `e2e` en `support` (voorstel Claude, akkoord) |
| Containers | één keer starten, met per testbestand een eigen lege database: *"dit is sowieso een must"* |
| Template | krijgt dezelfde structuur, ~~zonder groepen~~: *"ja"*. Sinds later op 22 december 2026 met groepen, zie [groepen-in-de-template.md](groepen-in-de-template.md) |

## Hoe het is ingevuld (Claude)

- In Valkey krijgt elk testbestand een eigen nummer. Daarvoor is er de instelling `VALKEY_DB`, standaard 0. Die is ook nodig als twee omgevingen één Valkey delen.
- `new:module` maakt ook een eerste test.
- Nieuw is een test die alle migraties terugdraait en opnieuw uitvoert.
