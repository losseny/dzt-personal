# Tweede lezer: klanten

**Hoort bij:** [tweede-lezer.md](tweede-lezer.md). **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Steekproef:** 13 van de 1507 beweringen in dit domein, getrokken met `scripts/steekproef.py` (startwaarde 20261221).

**Oordeel:** `klopt`, `klopt deels` of `klopt niet`, met in de toelichting wat er in de code staat.

| # | Functionaliteit | Soort | Bewering | Oordeel | Toelichting |
|---|---|---|---|---|---|
| 1 | [KPO-14 Zendingen bijhouden door de eigenaar](../../modules/klanten/klantportaal/functionaliteiten/portaal/kpo-14-zendingen-bijhouden.md) | Regels | Vervoerder uit een vaste lijst (`klantportaal/routes.mjs:112`, `klantportaal/routes.mjs:117`) | klopt | Regel 112 is de lijst `VERVOERDERS`, regel 117 keurt `vervoerder` tegen die lijst (of null), anders 400. |
| 2 | [KLA-26 Klantenlijst van het team](../../modules/klanten/klanten/functionaliteiten/klantkaart-team/kla-26-klantenlijst-van-het-team.md) | Regels | De teamkoppeling geeft hooguit 50 klanten (`urenmcp/mcp.mjs:435`). | klopt | Regel 435 geeft `hit.slice(0, 50)` met `meer` als er meer zijn. |
| 3 | [KPO-44 De klantmail: drie vaste mails, plafond en schaduw](../../modules/klanten/klantportaal/functionaliteiten/login/kpo-44-de-klantmail.md) | Routes, functie of taak | `maakKlantMail` met `reserveer` en `verstuur` (`klantportaal/klantmail.mjs:81-116`) | klopt | `maakKlantMail` loopt van regel 81 tot 116, met `reserveer` op 87 en `verstuur` op 99. |
| 4 | [KLA-29 Klantfeiten als databasekaart](../../modules/klanten/klanten/functionaliteiten/klantkaart-team/kla-29-klantfeiten-als-databasekaart.md) | Regels | toegang alleen soort en ID, nooit login of wachtwoord (`klanten/team.mjs:233`) | klopt | Regel 233 geeft per toegangsrij alleen `soort` (uit `naam`) en `id` (uit `ip`), met het commentaar "nooit login of wachtwoord". |
| 5 | [KLA-32 Maak klant of Hoort bij](../../modules/klanten/klanten/functionaliteiten/nieuwe-klant/kla-32-maak-klant-of-hoort-bij.md) | Stand in v1 | In de schaduw komen er geen signalen in beeld, dus geen knop (`klanten/nieuw.mjs:131`) | klopt | Regel 131 geeft bij een stand anders dan `aan` alleen stand en telling met een lege lijst `signalen`; de knop zelf staat niet op deze plek, maar zonder signaal is er niets om op te klikken. |
| 6 | [CAR-23 Een rapport lezen en bewerken](../../modules/klanten/care/functionaliteiten/rapport/car-23-een-rapport-lezen-en-bewerken.md) | Routes, functie of taak | `GET /api/carerapporten/:id` (`care/rapport.mjs:517`), `PUT /api/carerapporten/:id` (`care/rapport.mjs:571`). | klopt | Beide routes staan op regel 517 en 571. |
| 7 | [KPO-21 De kabellijst van een project importeren](../../modules/klanten/klantportaal/functionaliteiten/portaal/kpo-21-kabellijst-importeren.md) | Wie | `werk.gebruiken`, niet de agent (`klantportaal/routes.mjs:634`). | klopt | Regel 634 eist geen agent, de vlag `werk` en `werk.gebruiken`, anders 404. |
| 8 | [KLA-19 Rapporten van een klant lezen](../../modules/klanten/klanten/functionaliteiten/rapporten/kla-19-rapporten-van-een-klant-lezen.md) | Regels | Alleen de klant zelf, niet zijn eindklanten (`klanten/documenten.mjs:57`). | klopt | Regel 57 zoekt alleen op `d.klant_id = $1`, zonder de eindklanten via `via_klant_id`. |
| 9 | [KPO-49 Wie de webofferte ziet](../../modules/klanten/klantportaal/functionaliteiten/webofferte/kpo-49-wie-ziet-de-webofferte.md) | Regels | Anders bestaat een concept niet (`webofferte/webofferte.mjs:333`) | klopt | Regel 333 eist `w.versiestatus`, anders 404, met het commentaar dat een concept voor de klant niet bestaat. |
| 10 | [CAR-10 De kalender van de Care-reis](../../modules/klanten/care/functionaliteiten/reis/car-10-de-kalender-van-de-care-reis.md) | Regels | acties per soort: `welkom`, `achterschermen` en `proef` zijn een mail; `onboarding` (prioriteit 2), `onderhoud` (3) en `certificaat` (2) een ticket; `neryx`, `factuur`, `health`, `kerst` en `jubileum` een rij op Open (`care/reis.mjs:19-31`) | klopt | `SOORTEN` op regel 19 tot 31 geeft precies deze acties en prioriteiten. |
| 11 | [CAR-01 Care-contracten lezen met verbruik en te factureren](../../modules/klanten/care/functionaliteiten/contracten/car-01-care-contracten-lezen-met-verbruik-en-te-factureren.md) | Wie | `factuur.lezen` (`care.mjs:71`, `care.mjs:123`) | klopt | Regel 71 definieert `lees` met `factuur.lezen`; regel 123 roept `lees(ik)` aan in `GET /api/care`. |
| 12 | [KPO-56 Een persoonlijke link maken en intrekken](../../modules/klanten/klantportaal/functionaliteiten/webofferte/kpo-56-persoonlijke-link-maken-en-intrekken.md) | Routes, functie of taak | `POST /api/offertelinks/:id/intrek` (`webofferte/link.mjs:101-107`) | klopt | De route loopt van regel 101 tot 107, alleen voor de eigenaar. |
| 13 | [KPO-02 Welke klant: het klantaccount en de integrator met eindklanten](../../modules/klanten/klantportaal/functionaliteiten/portaal/kpo-02-welke-klant-klantaccount-en-integrator.md) | Routes, functie of taak | de tellingen in `GET /api/mijn` (`klantportaal/routes.mjs:373-378`). | klopt | Regel 373 tot 378 tellen per klant open tickets en storingen en voegen ze samen in `klanten`. |

## Uitkomst

**Gelezen door:** tweede lezer (AI-agent, model Opus), 21 december 2026.

| Oordeel | Aantal |
|---|---|
| klopt | 13 |
| klopt deels | 0 |
| klopt niet | 0 |

Alle dertien vindplaatsen wijzen precies naar de genoemde code en de regelnummers kloppen. Alleen bij bewering 5 trekt de schrijver een gevolg voor het scherm ("geen knop") dat niet op de vindplaats zelf staat, maar wel volgt uit wat de server teruggeeft.
