# Module: Kansen

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De module Kansen is het verkoopwerk van DZT vóór de offerte: de saleskansen (tabel `deal`) met hun fase, waarde, kans, vervolgacties, contactmomenten, notities en historie; de schil DZT Sales met Pijplijn, Klanten, Vandaag, Klaar, Acquisitie, Bord, Kanban, Forecast en Stand; Opvolgen van stille kansen met een opvolgconcept in Gmail of een AI-voorstel; acquisitie van LinkedIn-leads met een weekwachtrij en een kennisbank; en de aanvragen van het formulier op neryx.io. DZT Sales draait als `/salesapp` op `sales.dztechnologies.dev` (eigen Access-app) en op `portal.dztechnologies.dev` (alleen de eigenaar), in het portaalmenu onder Sales als Vandaag en Deals (`dzt-schil.js:672`). Sinds 15 november 2026 staan de kansen in de database; Notion wordt alleen nog gelezen door een import die met de hand draait.

## Afbakening en bestanden

Erbij: de kansen en hun routes (`salesdb/`), de schil DZT Sales (`salesapp/`), Opvolgen (`opvolgen/`), Acquisitie (`acquisitie/`), de aanvragen van de website (`webaanvraag/`), het scherm Opvolgen in Command, de taak `webaanvraag`, de import van de Notion-Pipeline en de scripts die de schakelaars en het token zetten.

Niet erbij (zie [koppelingen](koppelingen.md)): offertes, offertedossiers en de koppeling offerte aan kans (Offertes), orders en Hapert (Orders en PO), de LinkedIn-leads zelf en het Kantoor (`kantoor/`), de klantprofielen en het laatste mailcontact (Klanten), de conceptstapel en Gmail (Mail), het kwartaaldoel en de aanname per fase (Financiën), Open en de todo's (Vandaag), de Werk-kaart Kansen en `GET /api/werkklant/:id` (Werk), het belletje (`inbox`), het portaal en zijn menu (Schil en Home), de MCP-tool `ticket_naar_sales` (Team-MCP).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `salesdb/kansen.mjs` | De enige lezer en schrijver van een kans; de acht routes van de kansen | 347 |
| `salesdb/kern.mjs` | Vertaling van een Notion-pagina naar een kans (puur) | 134 |
| `salesdb/import.mjs` | De import van de Notion-Pipeline | 149 |
| `salesapp/routes.mjs` | `GET /api/salesapp` en `POST /api/salesappdeal` | 136 |
| `salesapp/kern.mjs` | Stand, pijplijn, Klaar en Vandaag (puur) | 149 |
| `salesapp/bord.mjs` | Het bord, de forecast en de keuring van een veld (puur) | 94 |
| `salesapp/aivoorstel.mjs` | Prompt en keuring van het AI-voorstel (puur) | 30 |
| `salesapp/salesapp.js` | Het scherm DZT Sales | 795 |
| `salesapp/salesapp.html` | De pagina met eigen CSS | 173 |
| `salesapp/salesapp.webmanifest` | Manifest voor het beginscherm | 15 |
| `opvolgen/kern.mjs` | Stil, keuring van een stap, opvolgtekst en adreskeuring (puur) | 132 |
| `opvolgen/routes.mjs` | `GET` en `POST /api/opvolgen`, de lezer `pipeline()` | 116 |
| `acquisitie/kern.mjs` | Score, wachtrij, reis en keuringen (puur) | 145 |
| `acquisitie/routes.mjs` | `GET` en `POST /api/acquisitie` | 147 |
| `webaanvraag/aanvraag.mjs` | De ronde, de keuring en `POST /api/webaanvraag` | 119 |
| `server.mjs` | Imports, het Sales-adres, de sloten op het portaal, de aanroep van de routes, de statische paden, de taak `webaanvraag` | 2411 (deel) |
| `app.js` | Het scherm Opvolgen in Command, menu en teller, de doorverwijzing naar het portaal | 10624 (deel) |
| `dzt-schil.js` | De menu-items Vandaag, Deals en Kansen | 1428 (deel) |
| `portaal/portaal.js` | `/#kansen` alleen lezen | 2827 (deel) |
| `werk/scherm.js` | De kaart Kansen in Werk | 5067 (deel) |
| `achtergrond.mjs` | Soort van de taak; opruimen van afgekeurde sleutels | 509 (deel) |
| `scripts/salesapp.mjs`, `scripts/opvolgen.mjs`, `scripts/webaanvraag.mjs`, `scripts/sales-import.mjs` | Schakelaars, token, losse ronde, import | 17, 15, 48, 43 |
| `migraties/001-basis.sql` | Tabel `deal` | (deel) |
| `migraties/006-koppelingen-en-flags.sql` | Flag `sales.eigen_pipeline` | (deel) |
| `migraties/504-opvolgen.sql` | `deal_opvolging`, flag `cc.opvolgen` | 17 |
| `migraties/1030-salesapp.sql` | Flag `salesapp` | 10 |
| `migraties/1065-acquisitie.sql` | `acquisitie_feit`, `acquisitie_bewijs`, `acquisitie_lead`, instelling `acquisitie` | 60 |
| `migraties/1070-sales-db.sql` | Fases, kolommen op `deal`, `deal_opvolging.deal_ref` | 25 |
| `migraties/1166-saleskansen.sql` | Kolommen op `deal`, `deal_actie`, `deal_contact`, `deal_notitie`, `deal_historie` | 97 |
| `migraties/1167-saleskans-partner.sql` | Partner niet gelijk aan klant | 4 |
| `migraties/1225-webaanvraag.sql` | `web_aanvraag`, inbox-app `sales` | 30 |
| `migraties/1613-webaanvraag-afgekeurd.sql` | `web_aanvraag_afgekeurd` | 8 |
| `salesapp/toets.mjs`, `salesdb/toets.mjs`, `salesdb/toets-kansen.mjs`, `opvolgen/toets.mjs`, `acquisitie/toets.mjs`, `webaanvraag/toets.mjs` | Toetsen | 275, 159, 166, 219, 139, 110 |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:77`, `server.mjs:189-192` (imports), `server.mjs:252-258` (Sales-adres), `server.mjs:280`, `server.mjs:289-290`, `server.mjs:314-315` (portaal), `server.mjs:431` (Access op het Sales-adres), `server.mjs:592` (Opvolgen en `pipeline`), `server.mjs:657`, `server.mjs:666` (`/api/ik`), `server.mjs:999-1007`, `server.mjs:1038` (routes), `server.mjs:1243-1245` (statisch), `server.mjs:1340-1342`, `server.mjs:1550-1551`, `server.mjs:1585` (sloten), `server.mjs:2211-2218` (taak); `app.js:121`, `app.js:245`, `app.js:342`, `app.js:540-541`, `app.js:8555-8773`; `dzt-schil.js:672`, `dzt-schil.js:677`; `portaal/portaal.js:2578-2591`, `portaal/portaal.js:2797`; `werk/scherm.js:715-733`; `achtergrond.mjs:41`, `achtergrond.mjs:274`.

Gelezen, helemaal: alle niet-toetsbestanden in `salesapp/`, `salesdb/`, `opvolgen/`, `acquisitie/` en `webaanvraag/`; de vier scripts; de migraties 504, 1030, 1065, 1070, 1166, 1167, 1225, 1613 en 1280.

Gelezen, deels: `server.mjs` (77, 189-192, 250-316, 425-440, 585-610, 650-670, 995-1010, 1243-1245, 1336-1346, 1545-1556, 1580-1590, 2040-2050, 2205-2220 en de regels die zoeken op de namen van de module opleverde); `app.js` (108-145, 245, 342, 385-395, 524-541, 8555-8775); `dzt-schil.js` (668-680); `portaal/portaal.js` (2575-2600, 2797); `werk/scherm.js` (715-735); `urenmcp/mcp.mjs` (580-608, 1210); `achtergrond.mjs` (41, 268-276); `migraties/001-basis.sql` (88-104); `migraties/003-identiteit-en-rechten.sql`, `migraties/006-koppelingen-en-flags.sql`, `migraties/1560-techlead-rechten.sql` (de regels over `deal.` en `sales.`); van de toetsen de kopregels van de blokken; `CLAUDE.md` (43-46, 738-751, 1719-1840, 2623-2635, 3998-4003); `package.json` (de scripts).

Niet gelezen: `kantoor/` (leads, trechter, dossiers, stille klanten), `klanten/routes.mjs` behalve de import, `financien/`, `mail/concepten.mjs`, `mail/gmail-dienst.mjs`, `mail/weging.mjs`, `gmail.mjs`, `sales.mjs`, `koppeling.mjs`, `hulp.mjs` (alleen de namen gebruikt) en `docs/` (alleen gezocht, zie [open vragen](open-vragen.md)).

Een bestand `offline-en-toestellen.md` ontbreekt: DZT Sales bewaart niets op het toestel en heeft geen wachtrij of servicewerker (`salesapp/salesapp.js` en `salesapp/salesapp.html` doorzocht op `localStorage`, `sessionStorage`, `indexedDB` en `serviceWorker`: niets gevonden).

## Wie mag wat

Welke rechten een rol in productie heeft is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| De eigenaar (`cc.eigenaar` en het adres van de eigenaar) | Alles in deze module: kansen lezen en schrijven zonder flag, het bord wijzigen, AI-voorstel, Opvolgen, Acquisitie, de aanvragen van de website, Open, concepten en het kwartaaldoel in DZT Sales | `salesdb/kansen.mjs:257`, `salesapp/routes.mjs:38`, `salesapp/routes.mjs:82`, `opvolgen/routes.mjs:26`, `acquisitie/routes.mjs:27`, `webaanvraag/aanvraag.mjs:107`, `fit/routes.mjs:17` |
| `deal.lezen` (manager, finance, admin, techlead) met de flag `sales.eigen_pipeline` | Kansen lezen: lijst, detail, klantenlijst; op het portaal `/#kansen` | `salesdb/kansen.mjs:258-259`, `server.mjs:314`, `server.mjs:666`; rollen: `migraties/003-identiteit-en-rechten.sql:17-18`, `migraties/003-identiteit-en-rechten.sql:22`, `migraties/1560-techlead-rechten.sql:12` |
| `deal.schrijven` (admin) met de flag `sales.eigen_pipeline` | Kansen aanmaken en wijzigen, contact, actie, notitie | `salesdb/kansen.mjs:259`; rol: `migraties/003-identiteit-en-rechten.sql:22` |
| `sales.gebruiken` (geen rol in de migraties) | DZT Sales openen en lezen, zonder Open, concepten, kwartaal en aanvragen; niet schrijven in het bord; geen Acquisitie | `salesapp/routes.mjs:32`, `salesapp/routes.mjs:39`, `salesapp/routes.mjs:57-59`, `salesapp/routes.mjs:82`, `migraties/1030-salesapp.sql:9-10` |
| `offerte.lezen` | In Opvolgen de gekoppelde offerte en de offertedossiers | `opvolgen/routes.mjs:46`, `opvolgen/routes.mjs:62` |
| Het agent-account | Niets in deze module | `salesdb/kansen.mjs:256`, `salesapp/routes.mjs:39`, `acquisitie/routes.mjs:27`, `webaanvraag/aanvraag.mjs:107` |
| Het Sales-adres `sales.dztechnologies.dev` | Alleen de paden in `SALES_PAD` en `SALES_SCHIL`; zonder `sales_aud` niemand | `server.mjs:256-258`, `server.mjs:431`, `server.mjs:1342` |
| Het portaal | De schil en de routes van Sales alleen voor de eigenaar; met `deal.lezen` alleen `GET /api/kansen(/:id)` | `server.mjs:280`, `server.mjs:289-290`, `server.mjs:314-315`, `server.mjs:1550` |

## Functionaliteiten

Er zijn meer dan dertig functionaliteiten; ze staan in vijf groepen in `functionaliteiten/`: `sales-app/` (de schil DZT Sales), `kansen/` (de kans zelf), `opvolgen/`, `acquisitie/` en `webaanvraag/`.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| KNS-01 | De Sales-schil op een eigen adres en op het portaal | flag `salesapp` (false) | [kns-01](functionaliteiten/sales-app/kns-01-de-sales-schil-op-eigen-adres-en-op-het-portaal.md) |
| KNS-02 | De leesroute van DZT Sales | flag `salesapp` (false) | [kns-02](functionaliteiten/sales-app/kns-02-de-leesroute-van-sales.md) |
| KNS-03 | Pijplijn: tellers als filter en de volgende actie per kans | flag `salesapp` (false) | [kns-03](functionaliteiten/sales-app/kns-03-pijplijn-tellers-als-filter-en-volgende-actie.md) |
| KNS-04 | Het bord: kansen in groepen | flag `salesapp` (false) | [kns-04](functionaliteiten/sales-app/kns-04-het-bord.md) |
| KNS-05 | Een veld van een kans wijzigen in het bord | flag `salesapp` (false) | [kns-05](functionaliteiten/sales-app/kns-05-een-veld-wijzigen-in-het-bord.md) |
| KNS-06 | Kanban: de fase wijzigen door te slepen | flag `salesapp` (false) | [kns-06](functionaliteiten/sales-app/kns-06-kanban.md) |
| KNS-07 | Forecast per maand van verwachte sluiting | flag `salesapp` (false) | [kns-07](functionaliteiten/sales-app/kns-07-forecast.md) |
| KNS-08 | Stand: tegels met bron en de trechter | flag `salesapp` (false) | [kns-08](functionaliteiten/sales-app/kns-08-stand.md) |
| KNS-09 | Klaar: wat op een klik van de eigenaar wacht | flag `salesapp` (false) | [kns-09](functionaliteiten/sales-app/kns-09-klaar.md) |
| KNS-10 | Vandaag in Sales | flag `salesapp` (false) | [kns-10](functionaliteiten/sales-app/kns-10-vandaag-in-sales.md) |
| KNS-11 | AI-voorstel voor een opvolgmail | flag `salesapp` (false) | [kns-11](functionaliteiten/sales-app/kns-11-ai-voorstel-voor-een-opvolgmail.md) |
| KNS-12 | De schakelaars van Sales en Opvolgen zetten op de server | aan (script) | [kns-12](functionaliteiten/sales-app/kns-12-de-schakelaars-van-sales-en-opvolgen.md) |
| KNS-13 | Kansen zoeken en filteren | aan voor de eigenaar; anderen flag `sales.eigen_pipeline` (false) | [kns-13](functionaliteiten/kansen/kns-13-kansen-zoeken-en-filteren.md) |
| KNS-14 | Een kans openen | idem | [kns-14](functionaliteiten/kansen/kns-14-een-kans-openen.md) |
| KNS-15 | Een kans aanmaken | idem | [kns-15](functionaliteiten/kansen/kns-15-een-kans-aanmaken.md) |
| KNS-16 | Een kans wijzigen: kerngegevens en dossier | idem | [kns-16](functionaliteiten/kansen/kns-16-een-kans-wijzigen-kern-en-dossier.md) |
| KNS-17 | Een contactmoment vastleggen | idem | [kns-17](functionaliteiten/kansen/kns-17-een-contactmoment-vastleggen.md) |
| KNS-18 | Een vervolgactie plannen en afvinken | idem | [kns-18](functionaliteiten/kansen/kns-18-een-vervolgactie-plannen-en-afvinken.md) |
| KNS-19 | Een notitie bij een kans | idem | [kns-19](functionaliteiten/kansen/kns-19-een-notitie-bij-een-kans.md) |
| KNS-20 | Historie en brongegevens van een kans | idem | [kns-20](functionaliteiten/kansen/kns-20-historie-en-brongegevens.md) |
| KNS-21 | Compleetheid van een open kans | idem (alleen scherm) | [kns-21](functionaliteiten/kansen/kns-21-compleetheid-van-een-kans.md) |
| KNS-22 | De klantenlijst van Sales | idem | [kns-22](functionaliteiten/kansen/kns-22-de-klantenlijst-van-sales.md) |
| KNS-23 | Het klantdossier in Sales | idem | [kns-23](functionaliteiten/kansen/kns-23-het-klantdossier-in-sales.md) |
| KNS-24 | Kansen lezen buiten DZT Sales: het portaal en Werk | portaal: flag `sales.eigen_pipeline` (false); Werk: aan | [kns-24](functionaliteiten/kansen/kns-24-kansen-lezen-buiten-dzt-sales.md) |
| KNS-25 | De import van de Notion-Pipeline | aan (script, met de hand) | [kns-25](functionaliteiten/kansen/kns-25-de-import-van-de-notion-pipeline.md) |
| KNS-26 | Opvolgen: de lijst van stille kansen | flag `cc.opvolgen` (false); Command-scherm doorgestuurd | [kns-26](functionaliteiten/opvolgen/kns-26-opvolgen-de-lijst-van-stille-kansen.md) |
| KNS-27 | De fase van een kans wijzigen via Opvolgen | flag `cc.opvolgen` (false); scherm doorgestuurd | [kns-27](functionaliteiten/opvolgen/kns-27-de-fase-wijzigen-via-opvolgen.md) |
| KNS-28 | Een volgende stap zetten via Opvolgen | flag `cc.opvolgen` (false); scherm doorgestuurd | [kns-28](functionaliteiten/opvolgen/kns-28-een-volgende-stap-zetten-via-opvolgen.md) |
| KNS-29 | De vaste opvolgmail als concept in Gmail | flag `cc.opvolgen` (false) | [kns-29](functionaliteiten/opvolgen/kns-29-de-vaste-opvolgmail-als-concept-in-gmail.md) |
| KNS-30 | De lezer van de kansen voor andere modules | aan (geen route) | [kns-30](functionaliteiten/opvolgen/kns-30-de-pipeline-lezer-voor-andere-modules.md) |
| KNS-31 | De reis van lead tot klant | flag `salesapp` (false) | [kns-31](functionaliteiten/acquisitie/kns-31-de-reis-van-lead-tot-klant.md) |
| KNS-32 | De weekwachtrij met score en capaciteit | flag `salesapp` (false) | [kns-32](functionaliteiten/acquisitie/kns-32-de-weekwachtrij-met-score-en-capaciteit.md) |
| KNS-33 | Fit en signaal van een lead vastleggen, of afmelden | flag `salesapp` (false) | [kns-33](functionaliteiten/acquisitie/kns-33-fit-en-signaal-vastleggen-en-afmelden.md) |
| KNS-34 | Kennisbank: feiten met bron | flag `salesapp` (false) | [kns-34](functionaliteiten/acquisitie/kns-34-kennisbank-feiten.md) |
| KNS-35 | Kennisbank: bewijs (cases) | flag `salesapp` (false) | [kns-35](functionaliteiten/acquisitie/kns-35-kennisbank-cases.md) |
| KNS-36 | Aanvragen van de website ophalen | aan (taak); zonder token niets | [kns-36](functionaliteiten/webaanvraag/kns-36-aanvragen-van-de-website-ophalen.md) |
| KNS-37 | Een aanvraag oppakken of op niet relevant zetten | aan; de weergave flag `salesapp` (false) | [kns-37](functionaliteiten/webaanvraag/kns-37-een-aanvraag-oppakken-of-niet-relevant.md) |
| KNS-38 | Het token voor de website opslaan en een losse ronde draaien | aan (script) | [kns-38](functionaliteiten/webaanvraag/kns-38-het-token-en-een-losse-ronde.md) |

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Gegevens | [gegevens.md](gegevens.md) |
| Regels en harde grenzen | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Achtergrondtaken | [achtergrondtaken.md](achtergrondtaken.md) |
| Flags en instellingen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Koppelingen | [koppelingen.md](koppelingen.md) |
| Herkomst | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen en niet onderzocht | [open-vragen.md](open-vragen.md) |

De ingangen voor het vervolgonderzoek staan onderaan elk bestand van een functionaliteit.

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven is op 21 december 2026 bijgewerkt naar de nieuwe toewijzing. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `scripts/opvolgen.mjs` | `uitrol-en-bewaking` | 1 | 1 |
| `scripts/sales-import.mjs` | `uitrol-en-bewaking` | 1 | 1 |
| `scripts/salesapp.mjs` | `uitrol-en-bewaking` | 1 | 1 |
| `scripts/webaanvraag.mjs` | `uitrol-en-bewaking` | 1 | 1 |
