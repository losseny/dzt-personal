# Module: Verlof

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 20 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de hoofdmap.
Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering bij die bewering.

## Wat het is

De module Verlof laat een medewerker vakantie (hele dagen of een halve dag), vrije uren op één dag en overwerk per week aanvragen. Alleen de eigenaar keurt goed of wijst af; de medewerker kan intrekken zolang er nog niet beslist is. Goedgekeurd overwerk wordt een saldo tijd-voor-tijd dat als vrije uren op te nemen is. Per jaar ziet de medewerker zijn verlofrecht, wat opgenomen, ingepland en aangevraagd is, wat er over is en zijn saldo. Het scherm staat in de Uren-app als Verlof (`#verlof`, `urenapp/urenapp.js:1512-1604`) op de hosts `uren.` en het portaal; het verlof verschijnt ook op Mijn week en in Wie is waar. Het is een regel zonder AI; er gaat niets naar buiten (`verlof/routes.mjs:2-3`).

## Afbakening en bestanden

Erbij: de aanvraag, de keuring, het beslissen, het jaaroverzicht, het saldo, het overwerk per week, het teamoverzicht van de eigenaar, de belletjes, het verlof op de dagkaart van Mijn week (de route `?week=`), de functie `metVerlof` voor Wie is waar en het beheerscript.

Niet erbij (zie [koppelingen](koppelingen.md)): de contracturen en het eigen verlofrecht per medewerker (module HR, `hr/kern.mjs`, `hr/routes.mjs`, `portaal/portaal.js`), het scherm Mijn week en de herinnering bij een lege dag (module Uren), de kaart van Wie is waar (module Wie is waar), het belletje zelf (module Inbox), de feestdagen (`mail/planblok.mjs`, module Mail) en de proefgegevens in `scripts/proef.mjs`.

| Bestand | Rol | Aantal regels |
|---|---|---|
| `verlof/routes.mjs` | Pure regels (dagen, recht, saldo, overzicht, overwerk, keuring, omschrijving), de drie routes en `metVerlof` | 250 |
| `verlof/beheer.mjs` | De schakelaars `verlof` en `verlof.team` zetten en lezen; wie nog geen contracturen heeft | 18 |
| `verlof/toets.mjs` | Moduletoets (pure regels en routes tegen het toetscluster) | 182 |
| `migraties/1550-verlof.sql` | Tabel `verlof`, kolommen `contract_min` en `verlofrecht_min` op `hr_medewerker`, inbox-soort `verlof`, twee vlaggen, rechten van `dzt_uren` | 62 |
| `urenapp/urenapp.js` | Het scherm Verlof, het menu-item, `#verlof`, het icoon en het verlof op Mijn week | 1717 (deel) |
| `server.mjs` | Import, registratie van de routes, `UREN_PAD` | 2411 (deel) |
| `package.json` | `toets:verlof`, het script `verlof` en de plek in `toets:keten` | (deel) |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:55` (import), `server.mjs:962` (`maakVerlofRoutes` met `EIGENAAR`), `server.mjs:239` (`verlof` in `UREN_PAD`), `server.mjs:276` (`portaalMag` laat `UREN_PAD` toe); `urenapp/urenapp.js:117` (icoon), `urenapp/urenapp.js:287-299` en `urenapp/urenapp.js:324-327` (Mijn week), `urenapp/urenapp.js:1512-1604` (scherm), `urenapp/urenapp.js:1623`, `urenapp/urenapp.js:1654`, `urenapp/urenapp.js:1682-1684`, `urenapp/urenapp.js:1711-1714` (navigatie); `package.json:18`, `package.json:24`, `package.json:106`.

Geen achtergrondtaken: de module heeft geen taak met `elke(...)`; `metVerlof` draait op aanvraag van `GET /api/wieiswaar` (`wieiswaar/routes.mjs:112`). Daarom geen bestand `achtergrondtaken.md`.
Geen offline: `/api/verlof` staat niet in de kopie of de wachtrij van de Uren-app (`urenapp/offline.js:25-30`); Mijn week toont zonder antwoord geen verlof (`urenapp/urenapp.js:295-296`). Daarom geen bestand `offline-en-toestellen.md`.
Geen MCP-tool: in de gelezen code roept geen tool `/api/verlof` aan; het agent-account valt buiten de kring (`hulp.mjs:13-14`, `verlof/routes.mjs:142-143`).

Gelezen, helemaal: `verlof/routes.mjs`, `verlof/beheer.mjs`, `migraties/1550-verlof.sql`, `docs/overdracht/2026-12-19-verlof.md`.
Gelezen, deels: `verlof/toets.mjs` (kopregels en de commentaren van de blokken, de beweringen 1-177); `urenapp/urenapp.js` (97-118, 278-330, 498-560, 583, 596, 606-622, 1505-1716); `server.mjs` (1-10, 55, 230-246, 265-276, 310-320, 955-966, 1126-1141, 1318-1360, 1404, 1550); `hulp.mjs` (1-35); `fit/routes.mjs:17`; `mail/planblok.mjs` (57-73); `urenapp/herinnering.mjs` (15-35); `urenapp/offline.js` (20-45); `wieiswaar/routes.mjs` (27, 70-80, 100-118); `hr/kern.mjs` (31, 40-47); `hr/routes.mjs` (op `verlofrecht_min`); `portaal/portaal.js` (2660-2678); `scripts/proef.mjs` (139-150); `inbox/inbox.js:19`; `package.json` (18, 24, 106); `bouwpoort.json:95`; `CLAUDE.md` (3847-3869); `docs/FRONTEND_BACKEND_CONTRACT.md` (178-195).
Niet gelezen: de root-`CLAUDE.md` buiten de repo waar `verlof/routes.mjs:2` naar verwijst; de rest van `hr/`, `wieiswaar/` en `inbox/` (andere modules).

## Wie mag wat

Er is geen eigen recht voor verlof; de toegang volgt uit de kring, twee vlaggen en het eigenaarschap.

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| Iedereen in de kring (niet `agent`, `finance`, `partner`, `marketing`, `klant`, `kantoorscherm`) met de vlag `verlof` aan en `verlof.team` aan | Eigen overzicht lezen, aanvragen, eigen aanvraag intrekken | `hulp.mjs:13-14`, `verlof/routes.mjs:143`, `verlof/routes.mjs:226-229` |
| Een medewerker zonder actieve HR-map | Geen aanvraag (400) | `verlof/routes.mjs:145`, `verlof/routes.mjs:200` |
| Een medewerker zonder contracturen in HR | Alleen vrije uren; geen vakantie en geen overwerk (400) | `verlof/routes.mjs:101`, `verlof/routes.mjs:115` |
| De eigenaar (`cc.eigenaar` en e-mail gelijk aan `EIGENAAR`, niet als agent) | Verlof gebruiken met alleen de vlag `verlof`; open aanvragen, het team en één medewerker lezen; goedkeuren en afwijzen; zonder HR-map toch aanvragen | `fit/routes.mjs:17`, `verlof/routes.mjs:142-143`, `verlof/routes.mjs:179`, `verlof/routes.mjs:184-193`, `verlof/routes.mjs:200`, `verlof/routes.mjs:230`, `server.mjs:316` (e-mailadres niet overgenomen) |
| Iedereen buiten de vlaggen | `GET` geeft `{ aan: false }`; `POST` geeft 404 | `verlof/routes.mjs:173`, `verlof/routes.mjs:198`, `verlof/routes.mjs:221` |
| De databaserol `dzt_uren` | Lezen, toevoegen en wijzigen; nooit wissen | `migraties/1550-verlof.sql:58-62` |
| De host `uren.` en het portaal | `/api/verlof` staat in `UREN_PAD`; het portaal laat `UREN_PAD` toe | `server.mjs:239`, `server.mjs:276`, `server.mjs:1336`, `server.mjs:1404` |

## Functionaliteiten

Eén bestand per functionaliteit, in `functionaliteiten/`.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| VRL-01 | Verlof aan voor wie: de twee schakelaars en het menu-item | flag `verlof` (true), team achter flag `verlof.team` (false) | [vrl-01-verlof-aan-voor-wie.md](functionaliteiten/vrl-01-verlof-aan-voor-wie.md) |
| VRL-02 | Mijn verlof: het jaaroverzicht | flag `verlof` (true); team achter `verlof.team` (false) | [vrl-02-mijn-verlof-het-jaaroverzicht.md](functionaliteiten/vrl-02-mijn-verlof-het-jaaroverzicht.md) |
| VRL-03 | De geschiedenis van de eigen aanvragen | flag `verlof` (true); team achter `verlof.team` (false) | [vrl-03-geschiedenis-van-de-eigen-aanvragen.md](functionaliteiten/vrl-03-geschiedenis-van-de-eigen-aanvragen.md) |
| VRL-04 | Vakantie aanvragen | flag `verlof` (true); team achter `verlof.team` (false) | [vrl-04-vakantie-aanvragen.md](functionaliteiten/vrl-04-vakantie-aanvragen.md) |
| VRL-05 | Vrije uren aanvragen | flag `verlof` (true); team achter `verlof.team` (false) | [vrl-05-vrije-uren-aanvragen.md](functionaliteiten/vrl-05-vrije-uren-aanvragen.md) |
| VRL-06 | Overwerk zien en opgeven | flag `verlof` (true); team achter `verlof.team` (false) | [vrl-06-overwerk-zien-en-opgeven.md](functionaliteiten/vrl-06-overwerk-zien-en-opgeven.md) |
| VRL-07 | Een aanvraag intrekken | flag `verlof` (true); team achter `verlof.team` (false) | [vrl-07-een-aanvraag-intrekken.md](functionaliteiten/vrl-07-een-aanvraag-intrekken.md) |
| VRL-08 | Aanvragen goedkeuren of afwijzen | flag `verlof` (true) | [vrl-08-aanvragen-goedkeuren-of-afwijzen.md](functionaliteiten/vrl-08-aanvragen-goedkeuren-of-afwijzen.md) |
| VRL-09 | Het teamoverzicht van de eigenaar | flag `verlof` (true) | [vrl-09-het-teamoverzicht-van-de-eigenaar.md](functionaliteiten/vrl-09-het-teamoverzicht-van-de-eigenaar.md) |
| VRL-10 | Het overzicht van één medewerker | flag `verlof` (true) | [vrl-10-het-overzicht-van-een-medewerker.md](functionaliteiten/vrl-10-het-overzicht-van-een-medewerker.md) |
| VRL-11 | Belletje bij een aanvraag en bij de uitkomst | flag `verlof` (true) | [vrl-11-belletje-bij-aanvraag-en-uitkomst.md](functionaliteiten/vrl-11-belletje-bij-aanvraag-en-uitkomst.md) |
| VRL-12 | Het verlofrecht per jaar | aan (rekenregel) | [vrl-12-het-verlofrecht-per-jaar.md](functionaliteiten/vrl-12-het-verlofrecht-per-jaar.md) |
| VRL-13 | Het saldo tijd-voor-tijd | aan (rekenregel) | [vrl-13-het-saldo-tijd-voor-tijd.md](functionaliteiten/vrl-13-het-saldo-tijd-voor-tijd.md) |
| VRL-14 | Verlof op Mijn week | flag `verlof` (true); team achter `verlof.team` (false) | [vrl-14-verlof-op-mijn-week.md](functionaliteiten/vrl-14-verlof-op-mijn-week.md) |
| VRL-15 | Met verlof in Wie is waar | flag `verlof` (true) | [vrl-15-met-verlof-in-wie-is-waar.md](functionaliteiten/vrl-15-met-verlof-in-wie-is-waar.md) |
| VRL-16 | De schakelaars zetten op de server | aan | [vrl-16-de-schakelaars-zetten-op-de-server.md](functionaliteiten/vrl-16-de-schakelaars-zetten-op-de-server.md) |

Routes: `GET /api/verlof` (VRL-01, VRL-02, VRL-03, VRL-06, VRL-09, VRL-10, VRL-14), `POST /api/verlof` (VRL-04, VRL-05, VRL-06, VRL-11), `POST /api/verlof/:id` (VRL-07, VRL-08, VRL-11).

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Gegevens | [gegevens.md](gegevens.md) |
| Regels en harde grenzen | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Flags en instellingen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Koppelingen | [koppelingen.md](koppelingen.md) |
| Herkomst | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen en niet onderzocht | [open-vragen.md](open-vragen.md) |

De ingangen voor het vervolgonderzoek staan onderaan elk bestand van een functionaliteit.
