# Module: server

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent, in twee pogingen; de tweede vulde het hoofdbestand en vijf onderwerpbestanden aan en liep de eerste na), 20 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De module server is het ene Node-proces dat alle schermen en routes van het portaal bedient. Het luistert op `127.0.0.1` poort 8096 (`server.mjs:223`, `server.mjs:1792`) en bedient meerdere adressen: de host van een verzoek bepaalt welke paden bestaan en welke pagina op `/` staat. De server stelt per verzoek de identiteit vast, zoekt het account met zijn rechten, past de sloten per host en per rol toe, levert de statische bestanden uit één vaste tabel en stuurt een verzoek op `/api/...` naar één functie uit de routetabel. Elk wijzigend verzoek via die tabel loopt in één transactie met een idempotentiebon. Bij het starten migreert de server de database en meldt hij bijna alle achtergrondtaken van het portaal aan. De gebruiker ziet de module niet als scherm; drie routes hebben een plek in Instellingen van Command (schakelaars, achtergrond, accounts).

## Afbakening en bestanden

Erbij: het opstarten en afsluiten van het proces; de hosts en hun lijsten van paden; de identiteit per verzoek en het object `ik`; de sloten per rol; het aansluiten van het tweede slot van de eigenaar; de ingangen voor de identiteit; de statische bestanden; de router, de mutatielaag, de CSRF-controle, de koppen en de foutafhandeling; de routes in `server.mjs` die bij geen andere module horen (wie ben ik, schakelaars, stand van de achtergrond, lijsten, audit lezen, accounts, stamdata); de hulpfuncties in `hulp.mjs`; de databaseverbinding en het mechanisme van de migraties in `db.mjs`; het pakket (`package.json`, `.nvmrc`, `.gitignore`).

Niet erbij (zie [koppelingen](koppelingen.md)): de controle van de Access-JWT, de Google-login en het tweede slot zelf (module identiteit); het register van achtergrondtaken, de AI-route, het privacyfilter en push (module achtergrond-en-ai); de geheimenstore (module geheimen-en-koppelingen); starten, uitrollen, back-up, de wachter en de voordeur (module uitrol-en-bewaking); de inhoud van de migraties (module datamodel); de toetsketen (module toetsen-en-poorten); de vijf urenroutes die in `server.mjs` staan (module uren, hier alleen de plek: SRV-30); de routes die elke module aanlevert met een `maakXRoutes`-functie; wat elke achtergrondronde doet.

| Bestand | Rol | Aantal regels |
|---|---|---|
| `server.mjs` | Het proces: hosts, identiteit, sloten, statische bestanden, router, mutatielaag, eigen routes, het opstartblok met de achtergrondtaken | 2411 |
| `hulp.mjs` | Gedeelde keuringen, `Fout`, `audit`, `vlag`, de eigen kring, modules per persoon, kleine hulpfuncties | 87 |
| `db.mjs` | De pool, de migraties toepassen en terugdraaien, een oude database overnemen | 128 |
| `package.json` | Naam, scripts, Node-versie, afhankelijkheden | 200 |
| `package-lock.json` | De vastgelegde versies van de afhankelijkheden | 1464 |
| `.nvmrc` | De Node-versie | 1 |
| `.gitignore` | Wat buiten git blijft | 9 |

`server.mjs` is een gedeeld bestand en staat tegelijk als geheel in de bronnen van deze module. De routes en taken van andere modules in dit bestand zijn hier alleen als aansluiting beschreven: de routetabel `server.mjs:653-1081` (eigen routes `server.mjs:654-919` en `server.mjs:1032-1036`, de rest zijn de `maakXRoutes` van andere modules), de 85 aanmeldingen van achtergrondtaken `server.mjs:1746-2409` (lijst in [achtergrondtaken](achtergrondtaken.md)) en de tabel `STATISCH` `server.mjs:1187-1246`.

Gelezen, helemaal: `hulp.mjs`, `db.mjs`, `.nvmrc`, `.gitignore`, `package.json`. Gelezen, deels: `server.mjs` regels 1-1830 regel voor regel tot ruim 230 tekens per regel, met de lange regels 1116, 1137, 1185, 1595 en 1621 helemaal; van `server.mjs:1831-2411` (de achtergrondtaken) de aanmeldingen met `elke(` en de regels waar de onderwerpbestanden naar wijzen, niet de volledige inhoud van elk blok; van `package-lock.json` de eerste dertig regels (eerste poging); van `toets.mjs` de koppen van de blokken en de regels waar naar gewezen wordt; `CLAUDE.md` de secties Opbouw, Wie is wie, Vaste regels en Naam, adres en app; verder gericht op zoekwoorden; `docs/ARCHITECTURE.md` en `docs/FRONTEND_BACKEND_CONTRACT.md` de delen over de server. Niet gelezen: de modules die de server aansluit (alleen namen en aanroepen), de lijsten van paden per host route voor route tegen de modules en de plannen buiten de repo waar het commentaar naar wijst.

Een bestand offline-en-toestellen ontbreekt: de server bewaart zelf niets op een toestel. De twee koppen uit de wachtrij van een toestel (`x-dzt-als` en `x-dzt-geschreven`) staan bij [SRV-19](functionaliteiten/verzoek/srv-19-de-mutatielaag.md); de wachtrij zelf hoort bij de modules schil, uren en werk-scherm.

## Wie mag wat

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| Iedereen die de server bereikt, zonder aanmelding | `GET /api/health`, de lettertypen, `/logo-icon.png`, `/dzt-app.css`, `/dzt-schil.js`, `/logo-wit.png`, `/opslot.js`, de link `/kennis/<id>` (alleen een doorverwijzing) | `server.mjs:1305-1330` |
| Een toestel, bron of bezoeker met een eigen sleutel of login | de ingangen voor de identiteit (SRV-15); de module keurt de sleutel | `server.mjs:1311-1481` |
| Een lokaal verzoek zonder Cloudflare-koppen | geldt als de eigenaar | `server.mjs:426` |
| Elk actief account | `GET /api/ik`, `GET /api/lijsten` (de inhoud hangt af van rol en recht) | `server.mjs:654`, `server.mjs:527-555` |
| De eigenaar (`isFitEigenaar`: het recht `cc.eigenaar` en zijn e-mailadres) | `GET /api/schakelaars`, `GET /api/achtergrond`; op het portaal alles wat niet in de lijst voor iedereen staat; de rollen `admin` en `techlead` toekennen; zijn eigen account en het agent-account wijzigen; als enige de geldrechten | `server.mjs:681`, `server.mjs:687`, `server.mjs:1550`, `server.mjs:398`, `server.mjs:404-405`, `server.mjs:524` |
| `beheer.accounts` | accounts maken, wijzigen, modules per persoon uitzetten, ontkoppelen, verwijderen; de lijst van gebruikers met hun modules | `server.mjs:751-829`, `server.mjs:533-544` |
| `beheer.stamdata` | klant, project en taak aanmaken; klant en project wijzigen | `server.mjs:831-919` |
| `audit.lezen` | de audit van één object lezen | `server.mjs:745` |
| `offerte.lezen`, `deal.lezen` (niet de koppeling) | op het portaal de offertelijst met de PDF en de kansen lezen | `server.mjs:314-315`, `server.mjs:1550-1552` |
| De rollen `stagiair`, `partner`, `marketing`, `klant`, `kantoorscherm` | alleen de vaste lijst van routes en bestanden van die rol, op elk adres | `server.mjs:324-366`, `server.mjs:1554-1589` |
| De koppeling (agent) | alleen `AGENT_ROUTES`, nooit de paden in `AGENT_NOOIT`; vaste rechten `cc.eigenaar` en `mail.gebruiken` | `server.mjs:375-393`, `server.mjs:1542` |
| Het proces zelf (de rol `eigenaar` op de database) | migreren bij de start | `server.mjs:1701-1706`, `db.mjs:13-20` |

De rechten per rol staan in `rol_permissie` (module datamodel); een overzicht van alle rechten staat in `inventaris/rechten.md`.

## Functionaliteiten

De module heeft 47 functionaliteiten, in vijf groepen (submappen van `functionaliteiten/`): `proces/` (starten, afsluiten, luisteraars, taken aanmelden), `toegang/` (hosts, identiteit, sloten), `verzoek/` (statisch, router, mutatielaag, koppen, fouten), `routes/` (de eigen routes van `server.mjs`) en `gedeeld/` (`hulp.mjs`, `db.mjs` en het pakket).

### Proces

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| SRV-01 | Het proces starten | aan | [srv-01](functionaliteiten/proces/srv-01-het-proces-starten.md) |
| SRV-02 | Netjes afsluiten | aan; of dit pad in productie loopt is `[onbekend]` | [srv-02](functionaliteiten/proces/srv-02-netjes-afsluiten.md) |
| SRV-03 | De tweede luisteraar voor de voordeur | alleen met `voordeur` in `config.json` | [srv-03](functionaliteiten/proces/srv-03-tweede-luisteraar-voor-de-voordeur.md) |
| SRV-04 | Gezondheidscontrole | aan | [srv-04](functionaliteiten/proces/srv-04-gezondheidscontrole.md) |
| SRV-05 | Achtergrondtaken registreren | aan; een deel alleen zonder `UREN_PG` | [srv-05](functionaliteiten/proces/srv-05-achtergrondtaken-registreren.md) |
| SRV-06 | De teller per adres aansluiten | aan | [srv-06](functionaliteiten/proces/srv-06-teller-per-adres-aansluiten.md) |

### Toegang

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| SRV-07 | Hosts: welk adres welke paden doorlaat | aan | [srv-07](functionaliteiten/toegang/srv-07-hosts-het-eerste-slot.md) |
| SRV-08 | De host van de team-MCP | aan; zonder `urenmcp_aud` 503 | [srv-08](functionaliteiten/toegang/srv-08-de-host-van-de-team-mcp.md) |
| SRV-09 | De identiteit van een verzoek bepalen | aan | [srv-09](functionaliteiten/toegang/srv-09-identiteit-per-verzoek.md) |
| SRV-10 | De actieve gebruiker en zijn rechten | aan | [srv-10](functionaliteiten/toegang/srv-10-de-actieve-gebruiker-en-zijn-rechten.md) |
| SRV-11 | Antwoord zonder aanmelding of zonder account | aan | [srv-11](functionaliteiten/toegang/srv-11-zonder-aanmelding-of-zonder-account.md) |
| SRV-12 | Sloten per rol | aan | [srv-12](functionaliteiten/toegang/srv-12-sloten-per-rol.md) |
| SRV-13 | Het portaal: wat alleen de eigenaar ziet en wat een rol mag lezen | aan | [srv-13](functionaliteiten/toegang/srv-13-het-portaal-tweede-slot.md) |
| SRV-14 | Het tweede slot van de eigenaar aansluiten | aangesloten; de stand van het slot (uit, schaduw of aan) is `[onbekend]` | [srv-14](functionaliteiten/toegang/srv-14-tweede-slot-van-de-eigenaar-aansluiten.md) |
| SRV-15 | Ingangen voor de identiteit | aan; per ingang kan de module een vlag toetsen | [srv-15](functionaliteiten/toegang/srv-15-ingangen-voor-de-identiteit.md) |
| SRV-16 | Limiet op pogingen per IP | aan | [srv-16](functionaliteiten/toegang/srv-16-limiet-per-ip.md) |

### Verzoek

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| SRV-17 | Statische bestanden serveren | aan | [srv-17](functionaliteiten/verzoek/srv-17-statische-bestanden-serveren.md) |
| SRV-18 | De router voor /api | aan | [srv-18](functionaliteiten/verzoek/srv-18-de-router-voor-api.md) |
| SRV-19 | De mutatielaag: transactie en idempotentiebon | aan | [srv-19](functionaliteiten/verzoek/srv-19-de-mutatielaag.md) |
| SRV-20 | Hooguit drie mutaties tegelijk | aan | [srv-20](functionaliteiten/verzoek/srv-20-hooguit-drie-mutaties-tegelijk.md) |
| SRV-21 | CSRF-controle | aan | [srv-21](functionaliteiten/verzoek/srv-21-csrf-controle.md) |
| SRV-22 | Beveiligingskoppen op elk antwoord | aan | [srv-22](functionaliteiten/verzoek/srv-22-beveiligingskoppen.md) |
| SRV-23 | Fouten vertalen en het logboek | aan | [srv-23](functionaliteiten/verzoek/srv-23-fouten-en-logboek.md) |
| SRV-24 | Aangemelde verzoeken buiten de routetabel | aan | [srv-24](functionaliteiten/verzoek/srv-24-stromen-buiten-de-router.md) |
| SRV-25 | Routes samenvoegen en in het proces aanroepen | aan | [srv-25](functionaliteiten/verzoek/srv-25-routes-samenvoegen-en-intern-aanroepen.md) |

### Routes in `server.mjs`

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| SRV-26 | Wie ben ik en wat mag ik zien (`GET /api/ik`) | aan | [srv-26](functionaliteiten/routes/srv-26-wie-ben-ik.md) |
| SRV-27 | Schakelaars bekijken (`GET /api/schakelaars`) | aan | [srv-27](functionaliteiten/routes/srv-27-schakelaars-bekijken.md) |
| SRV-28 | De stand van de achtergrond bekijken (`GET /api/achtergrond`) | aan | [srv-28](functionaliteiten/routes/srv-28-stand-van-de-achtergrond.md) |
| SRV-29 | Lijsten voor de keuzevelden (`GET /api/lijsten`) | aan | [srv-29](functionaliteiten/routes/srv-29-lijsten-voor-de-keuzevelden.md) |
| SRV-30 | De urenroutes die in `server.mjs` staan (`GET`, `POST /api/uren`, `PUT`, `DELETE /api/uren/:id`, `GET /api/rapport`) | aan; het gedrag staat bij module uren | [srv-30](functionaliteiten/routes/srv-30-de-urenroutes-in-server-mjs.md) |
| SRV-31 | De audit van één object lezen (`GET /api/audit`) | aan als route; geen scherm gevonden dat hem aanroept | [srv-31](functionaliteiten/routes/srv-31-audit-van-een-object-lezen.md) |
| SRV-32 | Accounts beheren (`POST /api/gebruikers`, `PUT`, `DELETE /api/gebruikers/:id`, `POST /api/gebruikers/:id/toegang`, `POST /api/gebruikers/:id/ontkoppel`) | aan | [srv-32](functionaliteiten/routes/srv-32-accounts-beheren.md) |
| SRV-33 | Stamdata: klanten, projecten en taken (`POST /api/klanten`, `PUT /api/klanten/:id`, `POST /api/projecten`, `PUT /api/projecten/:id`, `POST /api/taken`) | aan | [srv-33](functionaliteiten/routes/srv-33-stamdata-klanten-projecten-taken.md) |
| SRV-34 | De CEO-route van Learning (`GET /api/learningceo`) | achter de vlag `LEARNING_VLAG` | [srv-34](functionaliteiten/routes/srv-34-de-ceo-route-van-learning.md) |

De 21 routes die de inventaris voor `server.mjs` telt (`inventaris/routes/hoofdmap.md`, kop `server.mjs`) staan alle in SRV-26 tot en met SRV-34. Routes buiten de routetabel (`GET /api/health`, `POST /mcp`, de ingangen voor de identiteit en de stromen buiten de router) staan in SRV-04, SRV-08, SRV-14, SRV-15 en SRV-24.

### Gedeeld: `hulp.mjs`, `db.mjs` en het pakket

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| SRV-35 | CSV voor Excel maken | aan | [srv-35](functionaliteiten/gedeeld/srv-35-csv-voor-excel.md) |
| SRV-36 | Gedeelde keuringen en de fout met een code | aan | [srv-36](functionaliteiten/gedeeld/srv-36-keuringen-en-fout.md) |
| SRV-37 | Audit schrijven en een vlag lezen | aan | [srv-37](functionaliteiten/gedeeld/srv-37-audit-schrijven-en-vlag-lezen.md) |
| SRV-38 | De eigen kring | aan | [srv-38](functionaliteiten/gedeeld/srv-38-de-eigen-kring.md) |
| SRV-39 | Modules die per persoon uit kunnen | aan | [srv-39](functionaliteiten/gedeeld/srv-39-modules-per-persoon.md) |
| SRV-40 | Een klantnaam in een tekst vinden | aan | [srv-40](functionaliteiten/gedeeld/srv-40-klantnaam-in-een-tekst-vinden.md) |
| SRV-41 | De keuring voor een correctie op een rit of bon | aan | [srv-41](functionaliteiten/gedeeld/srv-41-correctie-op-rit-of-bon-keuren.md) |
| SRV-42 | Een vrije poort zoeken | aan | [srv-42](functionaliteiten/gedeeld/srv-42-een-vrije-poort-zoeken.md) |
| SRV-43 | De databaseverbinding en de pool | aan | [srv-43](functionaliteiten/gedeeld/srv-43-de-databaseverbinding.md) |
| SRV-44 | Migraties toepassen | aan; loopt bij elke start | [srv-44](functionaliteiten/gedeeld/srv-44-migraties-toepassen.md) |
| SRV-45 | De laatste migratie terugdraaien | aan als functie; geen route | [srv-45](functionaliteiten/gedeeld/srv-45-de-laatste-migratie-terugdraaien.md) |
| SRV-46 | Een database uit fase 1 overnemen | aan als functie; geen route | [srv-46](functionaliteiten/gedeeld/srv-46-een-oude-database-overnemen.md) |
| SRV-47 | Het pakket: scripts, afhankelijkheden en de Node-versie | aan | [srv-47](functionaliteiten/gedeeld/srv-47-pakket-scripts-en-afhankelijkheden.md) |

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Tabellen en eenheden | [gegevens.md](gegevens.md) |
| Wat de server altijd afdwingt of nooit doet, de volgorde van de sloten, de audit-acties | [regels-en-grenzen.md](regels-en-grenzen.md) |
| De achtergrondtaken die `server.mjs` aanmeldt | [achtergrondtaken.md](achtergrondtaken.md) |
| Vlaggen, `config.json`, omgevingsvariabelen en vaste grenzen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Andere modules, extern en Claude (MCP) | [koppelingen.md](koppelingen.md) |
| Besluiten: wie, wanneer, bron | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen | [open-vragen.md](open-vragen.md) |
