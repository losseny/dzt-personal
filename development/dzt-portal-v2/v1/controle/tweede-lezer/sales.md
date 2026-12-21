# Tweede lezer: sales

**Hoort bij:** [tweede-lezer.md](tweede-lezer.md). **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Steekproef:** 13 van de 756 beweringen in dit domein, getrokken met `scripts/steekproef.py` (startwaarde 20261221).

**Oordeel:** `klopt`, `klopt deels` of `klopt niet`, met in de toelichting wat er in de code staat.

| # | Functionaliteit | Soort | Bewering | Oordeel | Toelichting |
|---|---|---|---|---|---|
| 1 | [OFF-20 Klaarzetten in Gmail](../../modules/sales/offertes/functionaliteiten/status-en-versturen/off-20-klaarzetten-in-gmail.md) | Stand in v1 | aan (`sales.mjs:1210-1230`) | klopt | `'POST /api/offertes/:id/mailconcept'` van `sales.mjs:1210` tot 1230 zonder flag; alleen `schrijf(ik)` en een gekoppelde Gmail. |
| 2 | [OFF-23 Termijnfacturen bij akkoord](../../modules/sales/offertes/functionaliteiten/status-en-versturen/off-23-termijnfacturen-bij-akkoord.md) | Schermen | knoppen per factuur en Factuur maken in het detail (`sales/schermen.js:915-919`) | klopt | Per factuur een link met de opmaak van een knop naar `#factuur/<id>` (`sales/schermen.js:915`) en de knop Factuur maken met `POST /api/facturen` (916-919), alleen bij akkoord zonder factuur, met `factuur.schrijven` en een nettobedrag. |
| 3 | [KNS-17 Een contactmoment vastleggen](../../modules/sales/kansen/functionaliteiten/kansen/kns-17-een-contactmoment-vastleggen.md) | Regels | `op` is een dag vanaf 2000-01-01 en niet na vandaag in Amsterdam (`salesdb/kansen.mjs:217`, `salesdb/kansen.mjs:31`) | klopt | `b.op <= vandaag && b.op >= '2000-01-01'` op `salesdb/kansen.mjs:217`; `vandaag` is `dagNL(nu())` met tijdzone Europe/Amsterdam (`salesdb/kansen.mjs:31`, aanroep op 318). |
| 4 | [OFF-13 Hoofdstukken en optietabel](../../modules/sales/offertes/functionaliteiten/bewerken-en-pdf/off-13-hoofdstukken-en-optietabel.md) | Routes, functie of taak | `PUT /api/offertes/:id` met `hoofdstukken` (`sales.mjs:1022`) | klopt | `if (b.hoofdstukken !== undefined) v.hoofdstukken = ...keurHoofdstukken(...)` op `sales.mjs:1022`, binnen `PUT /api/offertes/:id` (begint op 979). |
| 5 | [OFF-01 De offertelijst: zoeken en filteren](../../modules/sales/offertes/functionaliteiten/lijst-en-detail/off-01-de-offertelijst-zoeken-en-filteren.md) | Regels | sorteren op datum aflopend, dan id (`sales.mjs:682`) | klopt | `ORDER BY o.datum DESC, o.id DESC` op `sales.mjs:682` in `GET /api/offertes`. |
| 6 | [OFF-05 Een lege offerte aanmaken](../../modules/sales/offertes/functionaliteiten/opstellen/off-05-een-lege-offerte-aanmaken.md) | Regels | een klant is nodig en moet actief zijn (`sales.mjs:416`, `sales.mjs:420-421`) | klopt | `eis(isId(b.klant_id), 400, 'kies een klant')` op `sales.mjs:416`; `WHERE id = $1 AND actief` en de weigering op 420-421. |
| 7 | [KNS-38 Het token voor de website opslaan en een losse ronde draaien](../../modules/sales/kansen/functionaliteiten/webaanvraag/kns-38-het-token-en-een-losse-ronde.md) | Regels | `ronde` zoekt de eigenaar op een vast e-mailadres in de code (`scripts/webaanvraag.mjs:44`, adres niet overgenomen) en draait `webRonde` (`scripts/webaanvraag.mjs:45-46`). | klopt | Op `scripts/webaanvraag.mjs:44` de zoekvraag op een vast e-mailadres; op 45 de aanroep van `webRonde` en op 46 de melding van de uitkomst. |
| 8 | [KNS-26 Opvolgen: de lijst van stille kansen](../../modules/sales/kansen/functionaliteiten/opvolgen/kns-26-opvolgen-de-lijst-van-stille-kansen.md) | Regels | alleen Proposal en Negotiation (`opvolgen/kern.mjs:59`) | klopt | `if (d.status !== 'Proposal' && d.status !== 'Negotiation') continue;` op `opvolgen/kern.mjs:59`. |
| 9 | [OFF-31 Producten en prijzen beheren](../../modules/sales/offertes/functionaliteiten/producten/off-31-producten-en-prijzen-beheren.md) | Routes, functie of taak | `POST /api/producten` (`producten.mjs:294`), `PUT /api/producten/:id` (`producten.mjs:306`), | klopt | `'POST /api/producten'` op `producten.mjs:294` en `'PUT /api/producten/:id'` op 306. |
| 10 | [KNS-32 De weekwachtrij met score en capaciteit](../../modules/sales/kansen/functionaliteiten/acquisitie/kns-32-de-weekwachtrij-met-score-en-capaciteit.md) | Routes, functie of taak | `POST /api/acquisitie` met `wachtrij { ids }` (`acquisitie/routes.mjs:84-97`) of `capaciteit n` (`acquisitie/routes.mjs:98-103`) | klopt | Binnen `POST /api/acquisitie` (`acquisitie/routes.mjs:58`) staat het blok `b.wachtrij` op 84-97 en het blok `b.capaciteit` (1 tot 50) op 98-103. |
| 11 | [KNS-34 Kennisbank: feiten met bron](../../modules/sales/kansen/functionaliteiten/acquisitie/kns-34-kennisbank-feiten.md) | Regels | Een bestaande sleutel wordt bijgewerkt; is de tekst of de bron anders, dan gaat het feit terug naar voorstel (`acquisitie/routes.mjs:108-115`) | klopt | `ON CONFLICT (sleutel) DO UPDATE` op `acquisitie/routes.mjs:110`; status wordt `'voorstel'` als tekst, `bron_url`, `bron_titel` of `bron_datum` verschilt (111-114). Een andere categorie alleen verandert de status niet. |
| 12 | [KNS-14 Een kans openen](../../modules/sales/kansen/functionaliteiten/kansen/kns-14-een-kans-openen.md) | Routes, functie of taak | `GET /api/kansen/:id` (`salesdb/kansen.mjs:296-306`) | klopt | `'GET /api/kansen/:id'` van `salesdb/kansen.mjs:296` tot 306. |
| 13 | [KNS-22 De klantenlijst van Sales](../../modules/sales/kansen/functionaliteiten/kansen/kns-22-de-klantenlijst-van-sales.md) | Wie | de eigenaar altijd; een ander met `sales.eigen_pipeline` en `deal.lezen`; nooit het agent-account (`salesdb/kansen.mjs:333`, `salesdb/kansen.mjs:255-260`). | klopt | `GET /api/kansklanten` roept op 333 `poort(c, ik)` aan zonder schrijven, dus `deal.lezen`; de poort op 255-260 weigert de agent, laat de eigenaar (e-mailadres en `cc.eigenaar`) altijd door en eist voor een ander de flag `sales.eigen_pipeline`. |

## Uitkomst

**Gelezen door:** tweede lezer (AI-agent, model Opus), 21 december 2026.

| Oordeel | Aantal |
|---|---|
| klopt | 13 |
| klopt deels | 0 |
| klopt niet | 0 |

Alle dertien vindplaatsen wijzen precies naar de regel of het bereik dat de bewering noemt. Kleine nuances zijn alleen in de toelichting genoemd: de knoppen per factuur zijn links met de opmaak van een knop, en de eigenaar komt alleen door de poort met zowel het juiste e-mailadres als `cc.eigenaar`.
