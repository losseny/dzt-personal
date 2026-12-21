# VND-03 Ruis en herhaalmails uit Open

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Open laat mail weg die geen werk is. Dezelfde mail die steeds terugkomt, wordt één rij met een teller. Monitoringmail wordt één signaal met een aantal. Wat al beantwoord is, valt weg. Mail waarin de eigenaar alleen in Cc staat, gaat naar de ingeklapte groep Ter info.
- **Stand in v1:** aan, regel zonder AI (`vandaag/open.mjs:158-186`, `vandaag/open.mjs:590-603`). In DZT Mail verandert niets (`vandaag/open.mjs:160-161`).
- **Wie:** de eigenaar, via [VND-01](vnd-01-de-lijst-open-opbouwen-op-de-server.md).
- **Schermen:** de groepen van Open; de rij "storingsmail van de monitoring" verwijst naar Service (`vandaag/open.mjs:602-603`).
- **Routes, functie of taak:** `herhaal` (`vandaag/open.mjs:168`), aangeroepen in `teDoen` (`vandaag/open.mjs:131`); de filters in `bouwOpen` (`vandaag/open.mjs:595-603`).
- **Regels:**
  - Een eenmalige code (`isAutomaat`) staat nooit op Open (`vandaag/open.mjs:173`).
  - Een mail van buiten, zonder keten of todo, geen antwoord of doorgestuurd, geen geld: zelfde afzender en zelfde onderwerp zonder cijfers en maanden, met minstens vier woorden, is één rij, de nieuwste, met `+N eerdere van deze afzender` (`vandaag/open.mjs:174-183`, `vandaag/open.mjs:149`).
  - Monitoringmail wordt herkend met `meldingUit` uit `werk/storing.mjs` en twee vaste onderwerpen (`vandaag/open.mjs:598`).
  - Een vraag uit een citaat telt niet als vraag; alleen in Cc bij een vraag aan een ander is ook geen vraag aan hem (`vandaag/open.mjs:564-572`).
  - Ter info alleen als niet beantwoord (`vandaag/open.mjs:600`).
- **Gegevens:** geen eigen tabel.
- **Toets:** `vandaag/toets.mjs:192`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `herhaal`, `MAAND`, `GELD` | `vandaag/open.mjs:167-186`, `vandaag/open.mjs:196` |
| `monitoring`, `storing`, `terInfo`, `houd` | `vandaag/open.mjs:598-601` |
