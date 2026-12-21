# Module: Harvest en overstap

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 20 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De module haalt gegevens uit Harvest naar het portaal: gebruikers met hun rol, klanten, taken, projecten, taken per project,
verkooptarieven, urenregels en facturen. Harvest wordt alleen gelezen; de import zelf is een opdracht op de opdrachtregel
(`npm run import`) die als eigenaar van de database draait. De facturen komen in een eigen archief (`harvest_factuur`) waar de
nummerreeks van het portaal op doorloopt en waaruit Financiën, Facturen en Orders lezen; een achtergrondtaak houdt dat archief bij
zolang de Harvest-sleutel er is. De overstapcheck (`GET /api/overstap`) zegt of het portaal klaar is om Harvest per 1 januari 2027
uit te zetten; hij staat als blok bovenaan Instellingen › Accounts & bedrijf in Command (`app.js:2900`, `app.js:3127`).

## Afbakening en bestanden

Erbij: de import uit Harvest (`importeer`), de Harvest-client (`maakHaal`, `alles`), de rol uit Harvest (`rolUitHarvest`), het
factuurarchief (`importeerFacturen`, `factuurRij`, `hoogsteNummer`, `harvestUitArchief`), de ronde `harvest-facturen`, de
overstapcheck en zijn blok in Instellingen, het afkoppelen van Harvest en de eenmalige rolherstel-migratie 008.

Niet erbij (zie [koppelingen](koppelingen.md)): de Harvest-sleutel bewaren (`sleutel-harvest.mjs`, module
`geheimen-en-koppelingen`); de uitgifte van een factuurnummer, `GET /api/facturenharvest` en `POST /api/harvestbetaling`
(module `facturen`); de PO-regel en de estimate-import die dezelfde client gebruiken (modules `orders-en-po` en `offertes`);
de uren zelf, de weekroute en `POST /api/tarieven` (module `uren`); `PUT /api/klanten/:id` (module `klanten`); Financiën (module
`prive`).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `harvest.mjs` | Harvest-client, import van stamdata, tarieven en uren, factuurarchief, lezen van het archief, de opdrachtregel | 219 |
| `overstap.mjs` | De overstapcheck `GET /api/overstap` | 69 |
| `server.mjs` | Import van beide bestanden, registratie van de route, de sleutel en `harvestHaal`, de functie `harvest()` voor andere modules, de ronde `harvest-facturen` | 2411 (deel) |
| `app.js` | Het blok Overstap in Instellingen (`overstapSectie`, `OVERSTAP_INVUL`, `overstapInvullen`) | 10624 (deel) |
| `scripts/harvest-afkoppelen.mjs` | De laatste import en het afkoppelen van de sleutel op 28 november 2026 | 54 |
| `package.json` | De opdrachten `import`, `sleutel:harvest` en `eerste-keer` | (deel) |
| `migraties/001-basis.sql` | Kolommen `harvest_id` en `harvest` op de stamdata en `uur`; de trigger `uur_slot` | (deel) |
| `migraties/007-rechten-runtime-rol.sql` | `uur_slot`: de uitzondering `app.import` alleen voor de eigenaar van de tabellen | 27 |
| `migraties/008-rollen-uit-harvest.sql` | Rollen opnieuw uit de bewaarde Harvest-gegevens | 12 |
| `migraties/1317-harvest-facturen.sql` | `harvest_factuur` | 29 |
| `migraties/1318-harvest-factuur-ruw.sql` | Kolom `ruw` | 3 |
| `migraties/1375-harvest-betaald-portaal.sql` | Kolommen `portaal_betaald_*` op `harvest_factuur`; `harvest_exact` (module `facturen` en `inkoop`) | 40 (deel) |
| `toets.mjs` | De toetsblokken voor import, archief en overstapcheck | 3108 (deel) |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:61`, `server.mjs:202`, `server.mjs:964` (route),
`server.mjs:1753-1757` (sleutel, client en `harvest()`), `server.mjs:1984-1990` (ronde); `app.js:2530-2567` en `app.js:2900` (scherm).

Gelezen, helemaal: `harvest.mjs`, `overstap.mjs`, `scripts/harvest-afkoppelen.mjs`, `sleutel-harvest.mjs`,
`scripts/harvest-betaald.mjs`, `docs/overstap-2027.md`, de migraties 007, 008, 1317, 1318 en 1375.

Gelezen, deels: `server.mjs` (61, 202, 270-300, 316-324, 923-1002, 1745-1770, 1950-1990 en de regels die `harvest` oplevert);
`app.js` (368, 383-390, 2525-2568, 2850-2905, 3125-3150); `facturen.mjs` (37, 50, 63-80, 277-288, 515-524); `achtergrond.mjs`
(47, 186-200); `migraties/001-basis.sql` (1-95); `toets.mjs` (23, 80-160, 530-545, 655-722, 2670-2697); `portaal/toets.mjs`
(35-45); `package.json` (6-18); `CLAUDE.md` (30-72, 138-170, 194-222, 280-300, 446-452, 620-628, 666-678, 905-912).

Niet gelezen: `po/po.mjs`, `sales.mjs` (`uitEstimate`), `orders/orders.mjs`, `financien/` en `inkoop/exact.mjs` (alleen als
gebruiker van deze module genoemd); de inhoud van Financiën (privé).

Geen bestand `offline-en-toestellen.md`: de module bewaart niets op het toestel en heeft geen wachtrij.

## Wie mag wat

Welke rechten een rol in productie heeft, is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| Wie de server kan bedienen en de Harvest-sleutel in de kluis heeft | De import draaien; die werkt als eigenaar van de database (`openDb({ rol: 'eigenaar' })`), niet als de runtime | `harvest.mjs:191-200`, `scripts/harvest-afkoppelen.mjs:24-25` |
| `beheer.accounts` of `factuur.schrijven` | De overstapcheck lezen; anders 403 | `overstap.mjs:13` |
| `beheer.accounts` | Het blok Overstap zien in Instellingen › Accounts & bedrijf | `app.js:2900`, `app.js:3127` |
| `beheer.stamdata` | In het blok een factuuradres of btw-nummer bij een klant invullen | `app.js:2546-2549`, `app.js:2556` |
| `tarief.schrijven` | In het blok een verkooptarief per project invullen | `app.js:2550-2552`, `app.js:2556` |
| Het account van de eigenaar | Rechten die met `factuur.` of `tarief.` beginnen houdt alleen dit account; een andere admin of finance verliest ze | `server.mjs:320-322`, `server.mjs:524` |
| De runtime-rol `dzt_uren` | Kan de uitzondering `app.import` op vergrendelde uren niet gebruiken; kan niets uit `harvest_factuur` wissen | `migraties/007-rechten-runtime-rol.sql:19-26`, `migraties/1317-harvest-facturen.sql:27-29` |
| De host van het portaal | `GET /api/overstap` bestaat daar niet, ook niet voor de eigenaar | `server.mjs:278-279`, `portaal/toets.mjs:39-43` |

## Functionaliteiten

Eén bestand per functionaliteit, in `functionaliteiten/`.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| HAR-01 | De import vanaf de opdrachtregel starten | aan; afhankelijk van de sleutel | [har-01-de-import-vanaf-de-opdrachtregel-starten.md](functionaliteiten/har-01-de-import-vanaf-de-opdrachtregel-starten.md) |
| HAR-02 | Harvest lezen: pagina's, wachten bij 429 en een tijdgrens | aan | [har-02-harvest-lezen-paginas-429-en-tijdgrens.md](functionaliteiten/har-02-harvest-lezen-paginas-429-en-tijdgrens.md) |
| HAR-03 | Gebruikers overnemen met hun rol | aan | [har-03-gebruikers-overnemen-met-hun-rol.md](functionaliteiten/har-03-gebruikers-overnemen-met-hun-rol.md) |
| HAR-04 | Klanten, taken en projecten overnemen | aan | [har-04-klanten-taken-en-projecten-overnemen.md](functionaliteiten/har-04-klanten-taken-en-projecten-overnemen.md) |
| HAR-05 | Taken per project overnemen | aan | [har-05-taken-per-project-overnemen.md](functionaliteiten/har-05-taken-per-project-overnemen.md) |
| HAR-06 | Verkooptarieven uit Harvest overnemen | aan | [har-06-verkooptarieven-uit-harvest-overnemen.md](functionaliteiten/har-06-verkooptarieven-uit-harvest-overnemen.md) |
| HAR-07 | Urenregels overnemen | aan | [har-07-urenregels-overnemen.md](functionaliteiten/har-07-urenregels-overnemen.md) |
| HAR-08 | Een vaste week blijft buiten de import | aan | [har-08-een-vaste-week-blijft-buiten-de-import.md](functionaliteiten/har-08-een-vaste-week-blijft-buiten-de-import.md) |
| HAR-09 | Alleen de uren van gekozen projecten | aan | [har-09-alleen-de-uren-van-gekozen-projecten.md](functionaliteiten/har-09-alleen-de-uren-van-gekozen-projecten.md) |
| HAR-10 | Harvest-facturen in het archief zetten | aan; afhankelijk van de sleutel | [har-10-harvest-facturen-in-het-archief-zetten.md](functionaliteiten/har-10-harvest-facturen-in-het-archief-zetten.md) |
| HAR-11 | De ronde `harvest-facturen` | alleen met sleutel bij de start | [har-11-de-ronde-harvest-facturen.md](functionaliteiten/har-11-de-ronde-harvest-facturen.md) |
| HAR-12 | Het archief lezen als Harvest-facturen | aan | [har-12-het-archief-lezen-als-harvest-facturen.md](functionaliteiten/har-12-het-archief-lezen-als-harvest-facturen.md) |
| HAR-13 | De nummerreeks loopt door op Harvest | aan | [har-13-de-nummerreeks-loopt-door-op-harvest.md](functionaliteiten/har-13-de-nummerreeks-loopt-door-op-harvest.md) |
| HAR-14 | Rollen herstellen uit de bewaarde Harvest-gegevens | eenmalig (migratie 008) | [har-14-rollen-herstellen-uit-de-bewaarde-harvest-gegevens.md](functionaliteiten/har-14-rollen-herstellen-uit-de-bewaarde-harvest-gegevens.md) |
| HAR-15 | Harvest afkoppelen | eenmalig (geplande taak 28 november 2026) | [har-15-harvest-afkoppelen.md](functionaliteiten/har-15-harvest-afkoppelen.md) |
| HAR-16 | De overstapcheck: route en uitkomst | aan | [har-16-de-overstapcheck-route-en-uitkomst.md](functionaliteiten/har-16-de-overstapcheck-route-en-uitkomst.md) |
| HAR-17 | De punten voor factureren | aan | [har-17-de-punten-voor-factureren.md](functionaliteiten/har-17-de-punten-voor-factureren.md) |
| HAR-18 | De punten voor de overgang | aan | [har-18-de-punten-voor-de-overgang.md](functionaliteiten/har-18-de-punten-voor-de-overgang.md) |
| HAR-19 | Het blok Overstap in Instellingen met meteen invullen | aan | [har-19-het-blok-overstap-in-instellingen-met-meteen-invullen.md](functionaliteiten/har-19-het-blok-overstap-in-instellingen-met-meteen-invullen.md) |

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Tabellen en eenheden | [gegevens.md](gegevens.md) |
| Wat de module altijd afdwingt of nooit doet | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Achtergrondtaken | [achtergrondtaken.md](achtergrondtaken.md) |
| Flags, instellingen en vaste grenzen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Andere modules, extern en Claude | [koppelingen.md](koppelingen.md) |
| Besluiten en herkomst | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen | [open-vragen.md](open-vragen.md) |

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven is op 21 december 2026 bijgewerkt naar de nieuwe toewijzing. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `scripts/harvest-afkoppelen.mjs` | `uitrol-en-bewaking` | 2 | 1 |
