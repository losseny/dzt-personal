# Inkoop: achtergrondtaken

**Module:** [Inkoop](inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Taken van deze module

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `inkoop-label` | regel (`achtergrond.mjs:47`) | `60 * 60e3`; de ronde zelf loopt eens per `3 * 864e5` ms, gemeten vanaf `instelling` `inkoop_label` | De labelronde: nieuwe facturen uit het Gmail-label (INK-02), betaald als het label weg is (INK-03), daarna hooguit 30 PDF's lezen (INK-05) | `server.mjs:1963-1969`; `inkoop/inkoop.mjs:101`, `inkoop/inkoop.mjs:112-179` |
| `inkoop-exact` | regel (`achtergrond.mjs:47`) | `60e3` | Drie rondes na elkaar: de Exact-mail voor inkoop (INK-16, `exactRonde`), de labels verplaatsen (INK-17, `labelVerplaatsRonde`) en verkoop naar Exact (INK-22, `verkoopRonde`) | `server.mjs:1970-1983`; `inkoop/exact.mjs:67`, `inkoop/exact.mjs:116`, `inkoop/exact.mjs:193` |

Beide taken draaien zonder voorwaarde in `server.mjs` (geen `if` rond `server.mjs:1965` en `server.mjs:1972`); wat ze doen, hangt af
van de sleutel `inkoopfactuur` en de instellingen (zie [flags-en-instellingen](flags-en-instellingen.md)). Het raamwerk `elke`
(`achtergrond.mjs:191`) hoort bij de module `achtergrond-en-ai`.

De taak `inkoop-label` geeft `leeg_verdacht` terug als aparte stand, zodat het register het ziet (`server.mjs:1968`).

## Haak in een taak van een andere module

| Taak of ronde | Module | Wat hij voor Inkoop doet | Vindplaats |
|---|---|---|---|
| De mailactieronde | `mail-weging-en-concepten` | Legt een gewogen factuurmail in de schaduw vast (INK-01) | `mail/acties.mjs:330-335` |

## Geen taak

- De Exact-mail heeft geen eigen timer: hij wordt gepland in de transactie van de knop of de labelronde en de minuutronde verstuurt hem
  (`inkoop/exact.mjs:33-34`, `inkoop/exact.mjs:63-64`).
- Terugvullen is een commando, geen taak (INK-21).

Er is geen AI in de taken van deze module.
