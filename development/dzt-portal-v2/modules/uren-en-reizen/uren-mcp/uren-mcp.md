# Module: Uren-MCP (de team-MCP, de koppeling "DZT" voor Claude)

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 20 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de
hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De team-MCP is de koppeling waarmee een collega zijn eigen Claude aan het portaal hangt. Hij voegt in Claude een connector toe op het adres `URENMCP` (`server.mjs:273`), meldt zich aan met zijn eigen account en Claude krijgt daarna een lijst tools die past bij zijn rechten en bij de schakelaars die aan staan. De koppeling begon op 4 november 2026 met vijf tools voor uren (`urenmcp/mcp.mjs:1-4`) en heeft op het meetpunt 59 tools voor uren, werk, projecten, de kennisbank, offertes, klanten, zoeken, notities, feedback, facturen en de huisstijl (`urenmcp/mcp.mjs:1068-1523`). Bijna elke tool roept een bestaande route van het portaal aan met dezelfde gebruiker (`urenmcp/mcp.mjs:176`, `server.mjs:1276`); de module voegt daar eigen grenzen aan toe: daglimieten, herhaalbaarheid met een `opdracht_id` en een auditregel per schrijfactie. De module heeft geen eigen scherm in het portaal, op één blok in Beheer na waar een beheerder de limieten per persoon zet (`app.js:2907`).

## Afbakening en bestanden

Erbij: de afhandeling van het adres en het MCP-verzoek, de keuze welke tools een gebruiker krijgt, de 59 tools zelf (wat ze keuren, omzetten, afkappen en vastleggen), de limieten per persoon met hun twee routes en het blok in Beheer, het zoeken in de kennisbank (`urenmcp/kenniszoek.mjs`) en de twee toetsbestanden.

Niet erbij (zie [koppelingen](koppelingen.md)): de routes die de tools aanroepen en alles wat die routes keuren en schrijven. Die horen bij de modules Uren, Service, Projecten, Project-documenten, Orders en PO, Kansen, Offertes, Klantportaal (webofferte), Klanten, Zoeken en inbox, Notities, Learning, Kantoor-hulp (feedback), Samenwerking (releases), Facturen, Schil (huisstijl) en Vandaag en dag. Ook niet erbij: de eigen koppeling van de eigenaar (`mcp.mjs`, `mcp-http.mjs`, `mcp-tools.mjs`, module Assistent en gesprek), de Access-keuring en het tweede slot (module Identiteit).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `urenmcp/mcp.mjs` | De tools als functies (`maakUrenTools`), hun registratie met schema en beschrijving (`registreerUren`, `registreerGroepen`), de keuze van de groepen (`groepen`), de schrijflaag (`schrijf`) en de HTTP-kant (`maakUrenMcpHttp`) | 1555 |
| `urenmcp/limieten.mjs` | De standaard en de harde grens van de limieten, `limietenVan` en de twee routes `GET` en `PUT /api/mcplimiet/:id` | 53 |
| `urenmcp/kenniszoek.mjs` | Zoeken in de kennisbank op relevantie, suggesties bij een ticket of taak, wat aandacht vraagt; zonder database of model | 184 |
| `urenmcp/toets.mjs` | Moduletoets van de koppeling | 777 |
| `urenmcp/toets-kenniszoek.mjs` | Toets van het zoeken in de kennisbank | 98 |
| `server.mjs` | De twee hosts, de keuring van methode en pad, de aanmelding, de aanmaak van de tools met `intern`, de opname van de limietroutes | 2411 (deel) |
| `app.js` | Het blok "Claude (koppeling)" in het venster van een account in Beheer; de tag "via Claude" bij een uur | 10624 (deel) |
| `migraties/1111-uren-mcp.sql` | `uur.bron` mag `claude` zijn; vlag `uren.mcp` | 9 |
| `migraties/1112-mcp-groepen.sql` | Vlaggen `mcp.werk`, `mcp.kennis`, `mcp.offerte` | 8 |
| `migraties/1190-mcp-limieten.sql` | Tabel `mcp_limiet`; langere opmerking bij een projecttaak | 23 |
| `migraties/1340-mcp-stijl.sql` | Tabel `stijl_document` (van de module Schil); vlag `mcp.stijl` | 38 |
| `migraties/1342-mcp-groepen-team.sql` | Vlaggen `mcp.klanten`, `mcp.zoeken`, `mcp.notities`, `mcp.portaal` | 9 |
| `migraties/1415-kennis-bijlagen.sql` | Tabel `kennis_bijlage` (van Learning); vlag `learning.kennis.bijlagen` | 30 |
| `migraties/1505-mcp-factuur.sql` | Vlag `mcp.factuur` | 7 |
| `docs/uren-mcp.md` | Uitleg voor het team (bron voor bedoeling, niet voor gedrag) | 152 |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:149` en `server.mjs:169` (imports), `server.mjs:269-275` (hosts en `urenMcpMag`), `server.mjs:410-433` (de Access-keuring voor deze hosts), `server.mjs:934` (limietroutes), `server.mjs:1276` (aanmaak), `server.mjs:1293-1302` (afhandeling), `server.mjs:1767` (`config.urenmcp_aud`); `app.js:2903-2922` en `app.js:2956` (limieten in Beheer), `app.js:708` (tag "via Claude"); `urenapp/urenapp.js:517` ("via Claude" in de Uren-app, module Uren).

De module biedt twee routes aan in de routetabel (`GET` en `PUT /api/mcplimiet/:id`) en één ingang buiten de routetabel (`POST /mcp` op de eigen hosts). De inventaris noemt bij `urenmcp/mcp.mjs` ook `PUT /api/projectstappen/:id` (regel 581) en `POST /api/projectstappen/:id/opmerkingen` (regel 664): dat zijn aanroepen van routes van de module Projecten, geen eigen routes (`urenmcp/mcp.mjs:581`, `urenmcp/mcp.mjs:664`; de routes zelf staan in `werk/projecten.mjs:838` en `werk/projecten.mjs:996`). Ze staan bij MCP-20 en MCP-21.

Gelezen, helemaal: `urenmcp/mcp.mjs`, `urenmcp/limieten.mjs`, `urenmcp/kenniszoek.mjs`, de zeven migraties hierboven, `docs/uren-mcp.md`.

Gelezen, deels: `urenmcp/toets.mjs` (1-30, 61-88, 100-108, 116-131, 175-200, 354-362, 584-605, 762-777 en de kopregels van alle blokken); `urenmcp/toets-kenniszoek.mjs` (de kopregels); `server.mjs` (269-275, 366-376, 428-436, 695-700, 1270-1304 en de regels die zoeken op `urenmcp`, `mcplimiet` en `eigenaarSlot` oplevert); `app.js` (2900-2922, 2954-2957, 708); `hulp.mjs` (8-20, 33); `learning/kennis.mjs` (245-252); `CLAUDE.md` (2636-2741, 3074-3084); `huisstijl/toets.mjs` en `vandaag/toets.mjs` (alleen de regels die een toolnaam noemen).

Niet gelezen: de routes die de tools aanroepen (zie de lijst met vindplaatsen in [koppelingen](koppelingen.md)), `eigenaarslot/slot.mjs`, `access.mjs`, `klanten/feiten.mjs`, `vandaag/dashboard.mjs`, `werk/kern.mjs`, `learning/link.mjs`, `facturen.mjs`, `zoek/zoek.mjs`, `mcp.mjs`, `mcp-http.mjs`, `mcp-tools.mjs`, `migraties/terug/1190-mcp-limieten.sql`, `migraties/terug/1340-mcp-stijl.sql` en het plan `plannen/mcp-uitbreiding-verslag-17nov.md` (staat buiten de repo).

Onderwerpen zonder eigen bestand: achtergrondtaken (de module heeft er geen: in `urenmcp/` staat geen `elke(...)` en `server.mjs` start er geen voor deze module) en offline en toestellen (de koppeling bewaart niets op een toestel; de telling van verzoeken staat in het geheugen van de server, zie MCP-02).

## Wie mag wat

De rij rol per recht komt uit de migraties van andere modules en is hier niet nagelopen. Welke rechten een rol in productie heeft, is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| Een actief account met een aanmelding via de Access-app van dit adres | Een MCP-verzoek doen; de lijst van tools opvragen | `server.mjs:1296-1301` |
| De kring (elke rol buiten `BUITEN_KRING`, niet het agent-account) | Elke tool vraagt dit als eerste; daarbuiten bestaat geen groep en weigeren de uren-tools | `hulp.mjs:13-14`, `urenmcp/mcp.mjs:120`, `urenmcp/mcp.mjs:420` |
| `uur.eigen` | De vijf uren-tools, altijd voor het eigen account | `urenmcp/mcp.mjs:123`, `urenmcp/mcp.mjs:133` |
| `werk.gebruiken` of `werk.eigen` | De groep werk en de groep klanten | `urenmcp/mcp.mjs:76-77` |
| `werk.gebruiken` | De tools voor het team (tickets maken, projecten, projecttaken, documenten, documentatie, inkooporders, mail voorbereiden) | `urenmcp/mcp.mjs:426`, `urenmcp/mcp.mjs:1167`; per functie bijvoorbeeld `urenmcp/mcp.mjs:694`, `urenmcp/mcp.mjs:704` |
| `werk.gebruiken` en niet de rol stagiair of partner | `ticket_mail_voorbereiden` | `urenmcp/mcp.mjs:674` |
| `werk.gebruiken` en niet de rol stagiair | `po_maken`, `po_lezen` | `urenmcp/mcp.mjs:892`, `urenmcp/mcp.mjs:905` |
| `cc.eigenaar` (binnen het team) | `ticket_naar_sales` | `urenmcp/mcp.mjs:1210` |
| `offerte.schrijven` | De groep offerte; `offerte_producten` vraagt ook `product.lezen` | `urenmcp/mcp.mjs:76`, `urenmcp/mcp.mjs:426` |
| `notitie.schrijven` | De groep notities | `urenmcp/mcp.mjs:77` |
| `beheer.stamdata` (binnen de groep klanten) | `klant_aanmaken` | `urenmcp/mcp.mjs:450`, `urenmcp/mcp.mjs:1412` |
| `bijlageSchrijver` (binnen de groep kennis met bijlagen) | `kennis_bijlage_toevoegen` | `urenmcp/mcp.mjs:1336`, `learning/kennis.mjs:252` |
| De eigenaar (`cc.eigenaar` en het adres dat hard in de code staat, niet het agent-account) | De groep factuur; bij `offerte_webversie_voorbereiden` elke offerte | `urenmcp/mcp.mjs:80-81`, `urenmcp/mcp.mjs:78`, `urenmcp/mcp.mjs:1010` |
| Iedereen in de kring | De groepen kennis, zoeken, portaal en stijl; `feedback_geven` | `urenmcp/mcp.mjs:76-77` |
| `beheer.accounts` (niet het agent-account) | De limieten van een persoon lezen en zetten | `urenmcp/limieten.mjs:19` |

## Functionaliteiten

68 functionaliteiten, één bestand per functionaliteit, in tien submappen van `functionaliteiten/`. De eerste acht gaan over de koppeling zelf; de andere 60 zijn de 59 tools en de kennissuggesties bij `werk_lezen`.

### De koppeling zelf: adres, verzoek, tools per persoon, schrijfacties en limieten

Map: `functionaliteiten/koppeling/`

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| MCP-01 | Het adres en de aanmelding van de koppeling | aan | [mcp-01-het-adres-en-de-aanmelding.md](functionaliteiten/koppeling/mcp-01-het-adres-en-de-aanmelding.md) |
| MCP-02 | Een MCP-verzoek afhandelen | aan | [mcp-02-een-mcp-verzoek-afhandelen.md](functionaliteiten/koppeling/mcp-02-een-mcp-verzoek-afhandelen.md) |
| MCP-03 | De instructie die Claude van de server krijgt | aan | [mcp-03-de-instructie-van-de-server.md](functionaliteiten/koppeling/mcp-03-de-instructie-van-de-server.md) |
| MCP-04 | Welke tools een gebruiker krijgt | aan | [mcp-04-welke-tools-een-gebruiker-krijgt.md](functionaliteiten/koppeling/mcp-04-welke-tools-een-gebruiker-krijgt.md) |
| MCP-05 | Een schrijfactie van een groep: plafond, opdracht_id en audit | aan | [mcp-05-een-schrijfactie-van-een-groep.md](functionaliteiten/koppeling/mcp-05-een-schrijfactie-van-een-groep.md) |
| MCP-06 | Antwoorden en foutmeldingen naar Claude | aan | [mcp-06-antwoorden-en-foutmeldingen.md](functionaliteiten/koppeling/mcp-06-antwoorden-en-foutmeldingen.md) |
| MCP-07 | De limieten van een persoon lezen | aan | [mcp-07-de-limieten-van-een-persoon-lezen.md](functionaliteiten/koppeling/mcp-07-de-limieten-van-een-persoon-lezen.md) |
| MCP-08 | De limieten van een persoon zetten | aan | [mcp-08-de-limieten-van-een-persoon-zetten.md](functionaliteiten/koppeling/mcp-08-de-limieten-van-een-persoon-zetten.md) |

### Uren (altijd in de lijst, achter `uren.mcp`)

Map: `functionaliteiten/uren/`

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| MCP-09 | mijn_projecten: de projecten en taken waarop je uren schrijft | achter `uren.mcp` | [mcp-09-mijn-projecten.md](functionaliteiten/uren/mcp-09-mijn-projecten.md) |
| MCP-10 | mijn_week_lezen: je uren van één week | achter `uren.mcp` | [mcp-10-mijn-week-lezen.md](functionaliteiten/uren/mcp-10-mijn-week-lezen.md) |
| MCP-11 | uren_schrijven: uren in je eigen week zetten | achter `uren.mcp` | [mcp-11-uren-schrijven.md](functionaliteiten/uren/mcp-11-uren-schrijven.md) |
| MCP-12 | uur_wijzigen: een uur wijzigen dat via Claude is gezet | achter `uren.mcp` | [mcp-12-uur-wijzigen.md](functionaliteiten/uren/mcp-12-uur-wijzigen.md) |
| MCP-13 | reis_schrijven: de reis bij een klantuur | achter `uren.mcp` | [mcp-13-reis-schrijven.md](functionaliteiten/uren/mcp-13-reis-schrijven.md) |

### Werk voor iedereen met de groep werk (`mcp.werk`)

Map: `functionaliteiten/werk/`

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| MCP-14 | mijn_werk: je open projecttaken en tickets | achter `uren.mcp` en `mcp.werk` | [mcp-14-mijn-werk.md](functionaliteiten/werk/mcp-14-mijn-werk.md) |
| MCP-15 | dashboard_lezen: je werk in één oogopslag | achter `uren.mcp` en `mcp.werk`; de aanroep verwijst naar een naam buiten zijn bereik | [mcp-15-dashboard-lezen.md](functionaliteiten/werk/mcp-15-dashboard-lezen.md) |
| MCP-16 | takenlijst_lezen: je takenlijst | achter `uren.mcp` en `mcp.werk` | [mcp-16-takenlijst-lezen.md](functionaliteiten/werk/mcp-16-takenlijst-lezen.md) |
| MCP-17 | takenlijst_afvinken: een regel van je takenlijst op klaar zetten | achter `uren.mcp` en `mcp.werk` | [mcp-17-takenlijst-afvinken.md](functionaliteiten/werk/mcp-17-takenlijst-afvinken.md) |
| MCP-18 | werk_zoeken: tickets zoeken | achter `uren.mcp` en `mcp.werk` | [mcp-18-werk-zoeken.md](functionaliteiten/werk/mcp-18-werk-zoeken.md) |
| MCP-19 | werk_lezen: één ticket of projecttaak lezen | achter `uren.mcp` en `mcp.werk` | [mcp-19-werk-lezen.md](functionaliteiten/werk/mcp-19-werk-lezen.md) |
| MCP-20 | werk_bijwerken: een ticket of projecttaak bijwerken | achter `uren.mcp` en `mcp.werk` | [mcp-20-werk-bijwerken.md](functionaliteiten/werk/mcp-20-werk-bijwerken.md) |
| MCP-21 | werk_opmerking: een interne opmerking bij een ticket of projecttaak | achter `uren.mcp` en `mcp.werk` | [mcp-21-werk-opmerking.md](functionaliteiten/werk/mcp-21-werk-opmerking.md) |

### Werk voor het team (`mcp.werk` met `werk.gebruiken`)

Map: `functionaliteiten/team/`

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| MCP-22 | ticket_mail_voorbereiden: alles voor een mail aan de klant over een ticket | achter `uren.mcp` en `mcp.werk` | [mcp-22-ticket-mail-voorbereiden.md](functionaliteiten/team/mcp-22-ticket-mail-voorbereiden.md) |
| MCP-23 | ticket_maken: een nieuw ticket in Service | achter `uren.mcp` en `mcp.werk` | [mcp-23-ticket-maken.md](functionaliteiten/team/mcp-23-ticket-maken.md) |
| MCP-24 | project_taken: de projecten of de taken van één project | achter `uren.mcp` en `mcp.werk` | [mcp-24-project-taken.md](functionaliteiten/team/mcp-24-project-taken.md) |
| MCP-25 | taak_aanmaken: één of meer projecttaken maken | achter `uren.mcp` en `mcp.werk` | [mcp-25-taak-aanmaken.md](functionaliteiten/team/mcp-25-taak-aanmaken.md) |
| MCP-26 | taak_bijwerken: één projecttaak bijwerken of verplaatsen | achter `uren.mcp` en `mcp.werk` | [mcp-26-taak-bijwerken.md](functionaliteiten/team/mcp-26-taak-bijwerken.md) |
| MCP-27 | ticket_naar_sales: een ticket omzetten naar een kans | achter `uren.mcp` en `mcp.werk` | [mcp-27-ticket-naar-sales.md](functionaliteiten/team/mcp-27-ticket-naar-sales.md) |
| MCP-28 | po_maken: een inkooporder op een inkooptaak | achter `uren.mcp` en `mcp.werk` | [mcp-28-po-maken.md](functionaliteiten/team/mcp-28-po-maken.md) |
| MCP-29 | po_lezen: de inkooporders van een project | achter `uren.mcp` en `mcp.werk` | [mcp-29-po-lezen.md](functionaliteiten/team/mcp-29-po-lezen.md) |
| MCP-30 | project_lezen: een project volledig lezen | achter `uren.mcp` en `mcp.werk` | [mcp-30-project-lezen.md](functionaliteiten/team/mcp-30-project-lezen.md) |
| MCP-31 | project_bijwerken: velden van een project of een fase wijzigen | achter `uren.mcp` en `mcp.werk` | [mcp-31-project-bijwerken.md](functionaliteiten/team/mcp-31-project-bijwerken.md) |
| MCP-32 | documentatie_lezen: de documentatie van een project in lagen | achter `uren.mcp` en `mcp.werk` | [mcp-32-documentatie-lezen.md](functionaliteiten/team/mcp-32-documentatie-lezen.md) |
| MCP-33 | documentatie_bijwerken: plekken en apparaten in één keer zetten | achter `uren.mcp` en `mcp.werk` | [mcp-33-documentatie-bijwerken.md](functionaliteiten/team/mcp-33-documentatie-bijwerken.md) |
| MCP-34 | project_notitie: een regel in het projectlog | achter `uren.mcp` en `mcp.werk` | [mcp-34-project-notitie.md](functionaliteiten/team/mcp-34-project-notitie.md) |
| MCP-35 | document_koppelen: een Drive-document aan een project hangen | achter `uren.mcp` en `mcp.werk` | [mcp-35-document-koppelen.md](functionaliteiten/team/mcp-35-document-koppelen.md) |
| MCP-36 | project_documenten: de documenten van een project | achter `uren.mcp` en `mcp.werk` | [mcp-36-project-documenten.md](functionaliteiten/team/mcp-36-project-documenten.md) |
| MCP-37 | document_bijwerken: status, versie of titel van een document | achter `uren.mcp` en `mcp.werk` | [mcp-37-document-bijwerken.md](functionaliteiten/team/mcp-37-document-bijwerken.md) |

### Kennisbank (`mcp.kennis`, bijlagen ook `learning.kennis.bijlagen`)

Map: `functionaliteiten/kennis/`

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| MCP-38 | kennis_zoeken: zoeken in de kennisbank | achter `uren.mcp` en `mcp.kennis` | [mcp-38-kennis-zoeken.md](functionaliteiten/kennis/mcp-38-kennis-zoeken.md) |
| MCP-39 | kennis_onderhoud: welke artikelen aandacht vragen | achter `uren.mcp` en `mcp.kennis` | [mcp-39-kennis-onderhoud.md](functionaliteiten/kennis/mcp-39-kennis-onderhoud.md) |
| MCP-40 | kennis_aanpassen: een aanvulling in een bestaande procedure verwerken | achter `uren.mcp` en `mcp.kennis` | [mcp-40-kennis-aanpassen.md](functionaliteiten/kennis/mcp-40-kennis-aanpassen.md) |
| MCP-41 | kennis_schrijven: een artikel maken of bijwerken | achter `uren.mcp` en `mcp.kennis` | [mcp-41-kennis-schrijven.md](functionaliteiten/kennis/mcp-41-kennis-schrijven.md) |
| MCP-42 | kennis_bijlagen: de scripts en bestanden bij een artikel | achter `uren.mcp`, `mcp.kennis` en `learning.kennis.bijlagen` | [mcp-42-kennis-bijlagen.md](functionaliteiten/kennis/mcp-42-kennis-bijlagen.md) |
| MCP-43 | kennis_bijlage_lezen: de tekst van één bijlage | achter `uren.mcp`, `mcp.kennis` en `learning.kennis.bijlagen` | [mcp-43-kennis-bijlage-lezen.md](functionaliteiten/kennis/mcp-43-kennis-bijlage-lezen.md) |
| MCP-44 | kennis_bijlage_toevoegen: een script of bestand bij een artikel zetten | achter `uren.mcp`, `mcp.kennis` en `learning.kennis.bijlagen` | [mcp-44-kennis-bijlage-toevoegen.md](functionaliteiten/kennis/mcp-44-kennis-bijlage-toevoegen.md) |
| MCP-45 | Kennissuggesties bij een ticket of taak | achter `uren.mcp` en `mcp.kennis` | [mcp-45-kennissuggesties-bij-een-ticket-of-taak.md](functionaliteiten/kennis/mcp-45-kennissuggesties-bij-een-ticket-of-taak.md) |

### Offertes (`mcp.offerte`)

Map: `functionaliteiten/offerte/`

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| MCP-46 | offerte_producten: de productdatabase voor offertes | achter `uren.mcp` en `mcp.offerte` | [mcp-46-offerte-producten.md](functionaliteiten/offerte/mcp-46-offerte-producten.md) |
| MCP-47 | offerte_opstellen: een conceptofferte opstellen | achter `uren.mcp` en `mcp.offerte` | [mcp-47-offerte-opstellen.md](functionaliteiten/offerte/mcp-47-offerte-opstellen.md) |
| MCP-48 | offerte_lezen: je eigen conceptofferte terugzien | achter `uren.mcp` en `mcp.offerte` | [mcp-48-offerte-lezen.md](functionaliteiten/offerte/mcp-48-offerte-lezen.md) |
| MCP-49 | offerte_webversie_voorbereiden: stap 1 van de webofferte | achter `uren.mcp` en `mcp.offerte` | [mcp-49-offerte-webversie-voorbereiden.md](functionaliteiten/offerte/mcp-49-offerte-webversie-voorbereiden.md) |
| MCP-50 | offerte_webversie_publiceren: stap 2 van de webofferte | achter `uren.mcp` en `mcp.offerte` | [mcp-50-offerte-webversie-publiceren.md](functionaliteiten/offerte/mcp-50-offerte-webversie-publiceren.md) |

### Klanten (`mcp.klanten`)

Map: `functionaliteiten/klanten/`

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| MCP-51 | klanten_lijst: de klanten zoals het portaal ze toont | achter `uren.mcp` en `mcp.klanten` | [mcp-51-klanten-lijst.md](functionaliteiten/klanten/mcp-51-klanten-lijst.md) |
| MCP-52 | klant_feiten: de feiten van een klant als korte kaart | achter `uren.mcp` en `mcp.klanten` | [mcp-52-klant-feiten.md](functionaliteiten/klanten/mcp-52-klant-feiten.md) |
| MCP-53 | klant_kaart: de klantkaart van het portaal | achter `uren.mcp` en `mcp.klanten` | [mcp-53-klant-kaart.md](functionaliteiten/klanten/mcp-53-klant-kaart.md) |
| MCP-54 | klant_aanmaken: een nieuwe klant | achter `uren.mcp` en `mcp.klanten` | [mcp-54-klant-aanmaken.md](functionaliteiten/klanten/mcp-54-klant-aanmaken.md) |

### Zoeken, notities, feedback en portaal (`mcp.zoeken`, `mcp.notities`, `uren.mcp`, `mcp.portaal`)

Map: `functionaliteiten/zoeken-notities-portaal/`

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| MCP-55 | dzt_zoeken: zoeken in heel DZT | achter `uren.mcp` en `mcp.zoeken` | [mcp-55-dzt-zoeken.md](functionaliteiten/zoeken-notities-portaal/mcp-55-dzt-zoeken.md) |
| MCP-56 | notities_zoeken: zoeken in je notities | achter `uren.mcp` en `mcp.notities` | [mcp-56-notities-zoeken.md](functionaliteiten/zoeken-notities-portaal/mcp-56-notities-zoeken.md) |
| MCP-57 | notitie_lezen: één notitie helemaal | achter `uren.mcp` en `mcp.notities` | [mcp-57-notitie-lezen.md](functionaliteiten/zoeken-notities-portaal/mcp-57-notitie-lezen.md) |
| MCP-58 | notitie_schrijven: een nieuwe notitie | achter `uren.mcp` en `mcp.notities` | [mcp-58-notitie-schrijven.md](functionaliteiten/zoeken-notities-portaal/mcp-58-notitie-schrijven.md) |
| MCP-59 | notitie_aanvullen: tekst onderaan een notitie | achter `uren.mcp` en `mcp.notities` | [mcp-59-notitie-aanvullen.md](functionaliteiten/zoeken-notities-portaal/mcp-59-notitie-aanvullen.md) |
| MCP-60 | feedback_geven: feedback op het portaal | achter `uren.mcp` | [mcp-60-feedback-geven.md](functionaliteiten/zoeken-notities-portaal/mcp-60-feedback-geven.md) |
| MCP-61 | wat_is_nieuw: de release notes voor het team | achter `uren.mcp` en `mcp.portaal` | [mcp-61-wat-is-nieuw.md](functionaliteiten/zoeken-notities-portaal/mcp-61-wat-is-nieuw.md) |
| MCP-62 | mijn_meldingen: je eigen meldingen en hun stand | achter `uren.mcp` en `mcp.portaal` | [mcp-62-mijn-meldingen.md](functionaliteiten/zoeken-notities-portaal/mcp-62-mijn-meldingen.md) |

### Facturen (`mcp.factuur`, alleen de eigenaar)

Map: `functionaliteiten/factuur/`

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| MCP-63 | factuur_concept_maken: een factuurconcept met vrije regels | achter `uren.mcp` en `mcp.factuur` | [mcp-63-factuur-concept-maken.md](functionaliteiten/factuur/mcp-63-factuur-concept-maken.md) |
| MCP-64 | factuur_proforma: de link naar de pro forma | achter `uren.mcp` en `mcp.factuur` | [mcp-64-factuur-proforma.md](functionaliteiten/factuur/mcp-64-factuur-proforma.md) |
| MCP-65 | facturen_lezen: de factuurconcepten | achter `uren.mcp` en `mcp.factuur` | [mcp-65-facturen-lezen.md](functionaliteiten/factuur/mcp-65-facturen-lezen.md) |

### Huisstijl (`mcp.stijl`)

Map: `functionaliteiten/stijl/`

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| MCP-66 | huisstijl_lezen: de regels van de huisstijl | achter `uren.mcp` en `mcp.stijl` | [mcp-66-huisstijl-lezen.md](functionaliteiten/stijl/mcp-66-huisstijl-lezen.md) |
| MCP-67 | document_maken: een document in de huisstijl | achter `uren.mcp` en `mcp.stijl` | [mcp-67-document-maken.md](functionaliteiten/stijl/mcp-67-document-maken.md) |
| MCP-68 | mail_opmaken: een mail in de huisstijl opmaken | achter `uren.mcp` en `mcp.stijl` | [mcp-68-mail-opmaken.md](functionaliteiten/stijl/mcp-68-mail-opmaken.md) |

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
