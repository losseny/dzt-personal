# Tweede lezer: geld

**Hoort bij:** [tweede-lezer.md](tweede-lezer.md). **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Steekproef:** 13 van de 445 beweringen in dit domein, getrokken met `scripts/steekproef.py` (startwaarde 20261221).

**Oordeel:** `klopt`, `klopt deels` of `klopt niet`, met in de toelichting wat er in de code staat.

| # | Functionaliteit | Soort | Bewering | Oordeel | Toelichting |
|---|---|---|---|---|---|
| 1 | [FAC-03 Concept uit goedgekeurde uren van een project](../../modules/geld/facturen/functionaliteiten/fac-03-concept-uit-goedgekeurde-uren.md) | Routes, functie of taak | `POST /api/facturen` met `project_id` en eventueel `uur_ids` (`facturen.mjs:327`, `facturen.mjs:341-349`) | klopt | De route op 327; `project_id` en het filter op `uur_ids` op 341-349. |
| 2 | [FAC-11 Een concept bewerken](../../modules/geld/facturen/functionaliteiten/fac-11-een-concept-bewerken.md) | Wie | `factuur.schrijven` (`facturen.mjs:401`). | klopt | Regel 401 roept `kanSchrijven` aan; die eist `factuur.schrijven` (`facturen.mjs:200`). |
| 3 | [FAC-29 Geld als eenheid: hele centen](../../modules/geld/facturen/functionaliteiten/fac-29-geld-als-eenheid.md) | Routes, functie of taak | de zelftoets met `--toets` (`geld.mjs:65-92`). | klopt | De zelftoets achter `--toets` op 65-92. |
| 4 | [BNK-23 De automaat AMEX-voorstel](../../modules/geld/bank-en-amex/functionaliteiten/bnk-23-de-automaat-amex-voorstel.md) | Regels | eerst `deelIn` met `agendaProjecten` en de agendalezer `leesAgendaKort`; een fout bij de agenda laat de ronde doorgaan zonder agenda (`server.mjs:2021-2023`) | klopt | Regel 2023: `amexDeelIn` met `agendaProjecten` (geïmporteerd als `amexAgenda`, regel 57) en `leesAgendaKort`; `.catch(() => null)` geeft dan geen agenda. |
| 5 | [FAC-20 Een factuur op betaald zetten](../../modules/geld/facturen/functionaliteiten/fac-20-een-factuur-op-betaald-zetten.md) | Schermen | knop Betaald per rij in het overzicht, met datum standaard vandaag en Ongedaan in de melding (`sales/schermen.js:1393-1406`, `sales/schermen.js:1433-1434`). | klopt | `fxBetaald` op 1393-1406 met datum standaard vandaag en Ongedaan via `meldWerk`; de knop Betaald op 1433-1434 bij uitgegeven, verstuurd of te laat met `factuur.betaling`. |
| 6 | [FAC-12 Klantgegevens vanaf de factuur](../../modules/geld/facturen/functionaliteiten/fac-12-klantgegevens-vanaf-de-factuur.md) | Stand in v1 | aan (`facturen.mjs:379-397`) | klopt | `PUT /api/facturen/:id/klant` op 379-397 zonder vlag of schakelaar. |
| 7 | [BDR-06 De contracttabel uit het bedrijfsprofiel](../../modules/geld/bedrijf/functionaliteiten/bdr-06-de-contracttabel-uit-het-profiel.md) | Routes, functie of taak | `uitArchief` (`bedrijf/bedrijf.mjs:42-45`). | klopt | Het deel van `uitArchief` (begint op regel 29) dat de contracttabel leest, staat op 40-45. |
| 8 | [INK-15 De Exact-mail aan- of uitzetten](../../modules/geld/inkoop/functionaliteiten/ink-15-de-exact-mail-aan-of-uitzetten.md) | Routes, functie of taak | `exactInstelling` (`inkoop/exact.mjs:28-31`). | klopt | `exactInstelling` op 28-31 leest `inkoop_exact` met `aan` en `adres`. |
| 9 | [BNK-15 Het AMEX-afschrift als PDF lezen](../../modules/geld/bank-en-amex/functionaliteiten/bnk-15-het-amex-afschrift-als-pdf-lezen.md) | Schermen | geen eigen scherm; het invoerveld van AMEX neemt `.pdf` aan (`sales/schermen.js:1179-1182`). | klopt | Het invoerveld op 1179 neemt `.csv` en `.pdf` aan; een PDF gaat als base64 naar `/api/amexinvoer` (1181-1182). |
| 10 | [BNK-08 Categorieën lezen](../../modules/geld/bank-en-amex/functionaliteiten/bnk-08-categorieen-lezen.md) | Schermen | Het scherm AMEX krijgt de categorieën via `GET /api/amexmaand` (`amex/amex.mjs:377`). | klopt | Regel 377 geeft `categorieen` in het antwoord van `GET /api/amexmaand` (368). |
| 11 | [FAC-20 Een factuur op betaald zetten](../../modules/geld/facturen/functionaliteiten/fac-20-een-factuur-op-betaald-zetten.md) | Wie | `factuur.betaling` (`facturen.mjs:595`). | klopt | `eis(mag(ik, 'factuur.betaling'), 403, ...)` op 595. |
| 12 | [BNK-21 Een voorstel van het model voor open AMEX-regels](../../modules/geld/bank-en-amex/functionaliteiten/bnk-21-een-voorstel-van-het-model.md) | Routes, functie of taak | `voorstelRonde` (`amex/amex.mjs:235-312`) | klopt | `voorstelRonde` loopt van 235 tot 312. |
| 13 | [BNK-09 Uitgaven indelen per tegenpartij](../../modules/geld/bank-en-amex/functionaliteiten/bnk-09-uitgaven-indelen-per-tegenpartij.md) | Routes, functie of taak | `tegenpartij` (`bank.mjs:133`). | klopt | `export const tegenpartij` op 133: IBAN als die er is, anders de naam. |

## Uitkomst

**Gelezen door:** tweede lezer (AI-agent, model Opus), 21 december 2026.

| Oordeel | Aantal |
|---|---|
| klopt | 13 |
| klopt deels | 0 |
| klopt niet | 0 |

Alle dertien beweringen staan op de genoemde plek. Bij de rechten (FAC-11) en de AMEX-ronde (BNK-23) loopt het via een hulpfunctie of een andere importnaam; ook die klopt.
