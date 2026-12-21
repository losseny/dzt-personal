# Tweede lezer: team-en-leren

**Hoort bij:** [tweede-lezer.md](tweede-lezer.md). **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Steekproef:** 13 van de 398 beweringen in dit domein, getrokken met `scripts/steekproef.py` (startwaarde 20261221).

**Oordeel:** `klopt`, `klopt deels` of `klopt niet`, met in de toelichting wat er in de code staat.

| # | Functionaliteit | Soort | Bewering | Oordeel | Toelichting |
|---|---|---|---|---|---|
| 1 | [HRO-21 Offboarding in het menu en de toegang](../../modules/team-en-leren/hr-en-offboarding/functionaliteiten/hro-21-offboarding-in-het-menu-en-de-toegang.md) | Routes, functie of taak | de poort in beide routes (`offboarding/routes.mjs:75`). | klopt | `poort` staat op offboarding/routes.mjs:75 (`isFitEigenaar` en geen agent, anders 404) en wordt in GET (82) en POST (94) aangeroepen. |
| 2 | [HRO-11 Claude leest en schrijft in HR](../../modules/team-en-leren/hr-en-offboarding/functionaliteiten/hro-11-claude-leest-en-schrijft-in-hr.md) | Routes, functie of taak | `hr_lezen` (`mcp-tools.mjs:653`) roept `GET /api/hr` of `GET /api/hr/:id` aan; `hr_schrijven` (`mcp-tools.mjs:670`) roept `POST /api/hr`, `PUT /api/hr/:id`, `POST /api/hr/:id/item` of `PUT /api/hritem/:id` aan. | klopt | mcp-tools.mjs:653 en 670; de aanroepen staan op 663 en 666 (GET), 696 (PUT hritem), 701 (POST item) en 704 (PUT of POST `/api/hr`). |
| 3 | [LRN-20 De huisregels: Gelezen en akkoord](../../modules/team-en-leren/learning/functionaliteiten/week0-en-onboarding/lrn-20-huisregels-akkoord.md) | Regels | Het onboardingpunt `huisregels` leest de server uit `akkoord_op`, niet uit een klik (`learning/welkom.mjs:87`, `learning/routes.mjs:182`) | klopt | welkom.mjs:87 zet `vanzelf: true`; routes.mjs:182 geeft dan `klaar: !!akkoord`, met `akkoord` uit `week0.akkoord_op` (148, 153). De vink-route weigert dit punt (545). |
| 4 | [LRN-20 De huisregels: Gelezen en akkoord](../../modules/team-en-leren/learning/functionaliteiten/week0-en-onboarding/lrn-20-huisregels-akkoord.md) | Regels | Zonder akkoord na drie werkdagen staat "Huisregels nog niet bevestigd" bij waar het vastloopt (`learning/routes.mjs:164`). | klopt | learning/routes.mjs:164: zonder `akkoord` en na 3 of meer werkdagen sinds de start komt de tekst in `vastloopt`. |
| 5 | [LRN-36 Wie de uren van een stagiair keurt](../../modules/team-en-leren/learning/functionaliteiten/begeleider-en-eigenaar/lrn-36-wie-de-uren-keurt.md) | Wie | alleen de eigenaar, niet de agent (`learning/routes.mjs:553`; RLS `zetten` op `learning.profiel`, `migraties/961-learning.sql:144`). | klopt | routes.mjs:553 `eis(w.eigenaar && !ik.agent)` bij `keurder`; 961-learning.sql:144 policy `zetten` op `learning.profiel` alleen voor `learning.eigenaar()`. |
| 6 | [LRN-46 Een script of bestand toevoegen of een nieuwe versie zetten](../../modules/team-en-leren/learning/functionaliteiten/kennisbank/lrn-46-een-bijlage-toevoegen.md) | Wie | het team: niet het agent-account, met recht `werk.gebruiken` en niet de rollen stagiair, partner, klant, finance, marketing of agent (`learning/kennis.mjs:252`, `learning/kennis.mjs:476`) | klopt | kennis.mjs:252 definieert `bijlageSchrijver` precies zo; 476 eist hem in `POST /api/learningkennisbijlage`. |
| 7 | [LRN-50 De laatste import uit Notion](../../modules/team-en-leren/learning/functionaliteiten/kennisbank/lrn-50-de-laatste-import-uit-notion.md) | Routes, functie of taak | `syncPagina` (`learning/kennis.mjs:110-131`) | klopt | `syncPagina` staat op learning/kennis.mjs:110-131. |
| 8 | [LRN-31 De stageopdrachten van school invullen en afvinken](../../modules/team-en-leren/learning/functionaliteiten/losse-opdrachten-en-stage/lrn-31-stageopdrachten-invullen.md) | Stand in v1 | aan. Eén stage staat vast in de code, voor één deelnemer op e-mail (`learning/stage.mjs:80-85`; naam en e-mail niet overgenomen) `[gecontroleerd]`. | klopt | learning/stage.mjs:80-85: `STAGE` heeft één item met een vast e-mailadres als deelnemer (de lijst sluit op 319 zonder tweede item). |
| 9 | [LRN-34 Een inlevering beoordelen](../../modules/team-en-leren/learning/functionaliteiten/begeleider-en-eigenaar/lrn-34-een-inlevering-beoordelen.md) | Routes, functie of taak | `POST /api/learning` met `beoordeel` (`learning/routes.mjs:517-528`). | klopt | learning/routes.mjs:517-528: `case 'beoordeel'` in de POST op `/api/learning`. |
| 10 | [HRO-09 Plus- en minpunten](../../modules/team-en-leren/hr-en-offboarding/functionaliteiten/hro-09-plus-en-minpunten.md) | Schermen | portaal `/#hr/<id>`, de knoppen Pluspunten en Minpunten en het veld Categorie in het venster (`portaal/portaal.js:2686`, `portaal/portaal.js:2692`). | klopt deels | portaal.js:2686 en 2692 zijn alleen het veld Categorie in het venster. De knoppen Pluspunten en Minpunten zijn tabbladen die uit `HR_MAP` (2523) worden gemaakt op portaal.js:2729. |
| 11 | [LRN-32 Het stageverslag als PDF](../../modules/team-en-leren/learning/functionaliteiten/losse-opdrachten-en-stage/lrn-32-het-stageverslag-als-pdf.md) | Schermen | `#stage`, knop Maak de PDF (`learning.js:755-756`). | klopt | learning.js:755-756: de link Maak de PDF naar `/api/learningstagepdf` met de uitleg ernaast. |
| 12 | [LRN-26 Herinneringen op deze telefoon aan- en uitzetten](../../modules/team-en-leren/learning/functionaliteiten/dagplan-en-herinnering/lrn-26-herinneringen-op-deze-telefoon.md) | Stand in v1 | de kaart staat alleen op `learning.dztechnologies.dev`, niet op het portaal of `app.` (`learning.js:368-371`) | klopt | learning.js:368-371: `herinnerKaart` geeft een verborgen kaart terug als de host niet `learning.dztechnologies.dev` is. |
| 13 | [LRN-21 De onboarding-checklist afvinken](../../modules/team-en-leren/learning/functionaliteiten/week0-en-onboarding/lrn-21-onboarding-checklist.md) | Regels | Afvinken legt vast wie en wanneer; terugzetten wist de datum (`learning/routes.mjs:547-548`, `migraties/961-learning.sql:139`) | klopt | routes.mjs:547-548 zet `afgevinkt_door` en `afgevinkt_op` (alleen bij klaar, anders NULL); 961-learning.sql:139 eist `klaar = (afgevinkt_op IS NOT NULL)`. Bij terugzetten blijft `afgevinkt_door` wel gevuld. |

## Uitkomst

**Gelezen door:** tweede lezer (AI-agent, model Opus), 21 december 2026.

| Oordeel | Aantal |
|---|---|
| klopt | 12 |
| klopt deels | 1 |
| klopt niet | 0 |

De beweringen in dit domein zijn nauwkeurig. De ene afwijking is een vindplaats die maar een deel van de bewering dekt: de knoppen staan elders dan het veld (10).
