# Tweede lezer: werk

**Hoort bij:** [tweede-lezer.md](tweede-lezer.md). **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Steekproef:** 13 van de 2040 beweringen in dit domein, getrokken met `scripts/steekproef.py` (startwaarde 20261221).

**Oordeel:** `klopt`, `klopt deels` of `klopt niet`, met in de toelichting wat er in de code staat.

| # | Functionaliteit | Soort | Bewering | Oordeel | Toelichting |
|---|---|---|---|---|---|
| 1 | [PDO-19 De foto van een model](../../modules/werk/project-documenten/functionaliteiten/apparaten/pdo-19-de-foto-van-een-model.md) | Routes, functie of taak | `modelFoto` (`werk/projectdoc.mjs:37-44`), `modelSleutel` (`werk/projectdoc.mjs:28-31`). | klopt | `modelFoto` op `werk/projectdoc.mjs:37-44` (eigen modelfoto, anders de catalogusfoto); `modelSleutel` op 28-31. |
| 2 | [PRJ-30 Uren op een taak lezen](../../modules/werk/projecten/functionaliteiten/taken/prj-30-uren-op-een-taak.md) | Regels | de uren komen uit `projectstap_uur`; de koppeling legt de module Uren (zie [koppelingen](../../koppelingen.md)). Nieuwste eerst (`werk/projecten.mjs:974-975`). | klopt | `werk/projecten.mjs:974-975`: SELECT uit `projectstap_uur` met `ORDER BY u.datum DESC, u.id DESC`. Wie de koppeling legt, staat niet op deze regels; dat is een verwijzing. |
| 3 | [SVC-02 Mijn werk](../../modules/werk/service/functionaliteiten/tickets/svc-02-mijn-werk.md) | Regels | Projecttaken: niet klaar, van een project dat niet afgerond is (`werk/routes.mjs:79-83`) | klopt | `werk/routes.mjs:79-83`: eigen projectstappen met `s.status <> 'klaar' AND p.afgerond_op IS NULL`. |
| 4 | [PUI-49 De afloopmail aan de eigenaar](../../modules/werk/project-uitvoering/functionaliteiten/licenties/pui-49-de-afloopmail.md) | Wie | alleen het adres `EIGENAAR`, geen invoer (`server.mjs:2379`, `licentie/licentie.mjs:326`). | klopt | `server.mjs:2379` geeft `eigenaar: EIGENAAR` mee; `licentie/licentie.mjs:326` stuurt `mail({ aan: eigenaar, ... })` zonder invoer van buiten. |
| 5 | [SVC-02 Mijn werk](../../modules/werk/service/functionaliteiten/tickets/svc-02-mijn-werk.md) | Regels | Het scherm kleurt rood bij urgent of meer dan 7 dagen te laat en amber bij hoog of tot 7 dagen te laat (`werk/scherm.js:368`) | klopt | `werk/scherm.js:368`: `ernst` geeft 2 bij prioriteit 1 of meer dan 7 dagen te laat en 1 bij prioriteit 2 of te laat; het commentaar op 367 noemt rood en amber. |
| 6 | [SVC-52 Het Dev-bord](../../modules/werk/service/functionaliteiten/dev/svc-52-het-dev-bord.md) | Regels | De labellijst is de vaste dev-labels plus wat erop staat; een kaart met het label security krijgt een rode rand (`werk/kern.mjs:65`, `werk/routes.mjs:305`, `werk/scherm.js:3249`) | klopt | `DEV_LABELS` met security op `werk/kern.mjs:65`; de labellijst op `werk/routes.mjs:305` is DEV_LABELS plus de labels van alle dev-items; klasse `rood` bij security op `werk/scherm.js:3249`. |
| 7 | [WSC-26 Gedeeld uit WhatsApp](../../modules/werk/werk-scherm/functionaliteiten/andere-schermen/wsc-26-gedeeld-uit-whatsapp.md) | Routes, functie of taak | daarnaast `GET /api/lijsten` en `GET /api/werk?filter=mijn` (`werk/scherm.js:939`). | klopt | `werk/scherm.js:939` haalt `/api/gedeeld`, `laadLijsten()` (dat is `/api/lijsten`, regel 277) en `/api/werk?filter=mijn`. |
| 8 | [SVC-21 Mail met mijn Claude](../../modules/werk/service/functionaliteiten/tickets/svc-21-mail-met-mijn-claude.md) | Regels | de vraag bevat alleen de sleutel en de tekst "Doel van de mail:" (`werk/scherm.js:1234`). | klopt deels | Er gaat geen tekst van het ticket mee, maar de vraag op `werk/scherm.js:1234` bevat meer dan de sleutel en "Doel van de mail:": een vaste zin "Zet met de DZT-koppeling (ticket_mail_voorbereiden) een mailconcept klaar in mijn Gmail voor ticket <sleutel>." gaat ervoor. |
| 9 | [SVC-27 Troubleshoot](../../modules/werk/service/functionaliteiten/hulp-bij-een-ticket/svc-27-troubleshoot.md) | Regels | Audit `werkitem.troubleshoot` (`werk/troubleshoot.mjs:258`) | klopt | `audit(c, ik, 'werkitem.troubleshoot', 'werkitem', id, { vraag_id: rij })` op `werk/troubleshoot.mjs:258`. |
| 10 | [PRJ-42 De schakelaar en de droogloop op de opdrachtregel](../../modules/werk/projecten/functionaliteiten/uitvoering-uit-de-agenda/prj-42-de-schakelaar-en-de-droogloop-op-de-opdrachtregel.md) | Regels | `droog` schrijft niets; titels van agenda-items alleen met `--titels` en alleen op het scherm (`werk/projectauto.mjs:427`, `werk/projectauto.mjs:439`, `werk/projectauto.mjs:447`) | klopt | Commentaar "er wordt niets geschreven" op `werk/projectauto.mjs:427`; `--titels` op 439; op 447 de titel alleen met `titels`, anders een stuk van het id, via `console.log`. |
| 11 | [PRJ-55 De stand van projecten voor de klantkaart en het overzicht](../../modules/werk/projecten/functionaliteiten/lezers-en-rekenkern/prj-55-de-stand-van-projecten-voor-klantkaart-en-overzicht.md) | Stand in v1 | `projectStanden` heeft zelf geen vlag; `voorOverzicht` geeft lege lijsten als de vlag `werk` uit staat (`werk/projecten.mjs:91`). | klopt | `voorOverzicht` geeft `{ fases: [], taken: [] }` als `vlag(db, WERK_VLAG)` uit is (`werk/projecten.mjs:91`, WERK_VLAG = 'werk'); `projectStanden` (75-84) kijkt naar geen vlag. |
| 12 | [SVC-23 Terugkerende tickets beheren](../../modules/werk/service/functionaliteiten/tickets/svc-23-terugkerende-tickets-beheren.md) | Wie | `werk.beheren`, anders 404 (`werk/routes.mjs:738`). | klopt deels | `werk/routes.mjs:738` eist `(await toegang(ik)) && mag(ik, 'werk.beheren')`, anders 404. De bewering laat `toegang` weg: vlag `werk` aan, geen agent en `werk.gebruiken` (`werk/routes.mjs:116-119`). Schrijven (749, 757) eist daarnaast `schrijven(ik)`. |
| 13 | [PRJ-17 De projectsoort kiezen of wijzigen](../../modules/werk/projecten/functionaliteiten/fases-en-soort/prj-17-de-projectsoort-kiezen-of-wijzigen.md) | Routes, functie of taak | `POST /api/werkprojecten/:id/soort` (`werk/projecten.mjs:732-742`), met `zetSoort` (`werk/projecten.mjs:111-138`). | klopt | Route op `werk/projecten.mjs:732-742` roept op 739 `zetSoort` aan; `zetSoort` staat op 111-138. |

## Uitkomst

**Gelezen door:** tweede lezer (AI-agent, model Opus), 21 december 2026.

| Oordeel | Aantal |
|---|---|
| klopt | 11 |
| klopt deels | 2 |
| klopt niet | 0 |

De regelnummers kloppen overal. Beide afwijkingen zijn een bewering die minder zegt dan de code: een voorwaarde die ontbreekt (`toegang` bij SVC-23) en een vaste tekst die als "alleen" wordt samengevat (SVC-21).
