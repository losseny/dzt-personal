# Module: Offertes

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De module Offertes laat de eigenaar (en wie `offerte.schrijven` heeft) een offerte voor een klant maken, de PDF laten bouwen met de
offertekit, de status bijhouden van concept tot akkoord en een bestaande offerte-PDF importeren. Bij akkoord maakt de server een project,
termijnfacturen als concept, eventueel een Care-contract en inkooptaken. Daaromheen staan de productcatalogus met prijzen en prijsregels,
de leveranciers, de Care-calculatie, het betalingsschema en de algemene voorwaarden die achter elke PDF uit de kit komen. De schermen
staan in `sales/schermen.js` en worden geladen door Command (`#offertes`, `index.html:1880`) en door de Sales-schil op het portaal
(`/sales`, `sales/sales.html:27`); het scherm Producten staat in `app.js` onder Instellingen (`app.js:3129`).

## Afbakening en bestanden

Erbij: offertes maken, opstellen, wijzigen, de PDF, versies, status en akkoord, klaarzetten in Gmail en de controle op verstuurd, het
betalingsschema en de termijnfacturen bij akkoord, importeren uit een PDF of een Harvest-estimate, lessen, review, het offerteconcept uit
de mail, de Care-calculatie, de productcatalogus met prijzen, prijsregels, rollen, foto's en leveranciers, de offertekit en de voorwaarden.

Niet erbij (zie [koppelingen](koppelingen.md)): kansen en deals (module `kansen`), orders en PO (module `orders-en-po`), facturen zelf
(module `facturen`), de webofferte en Mijn DZT (module `klantportaal`), het offertedossier en de prijsaanvraag (module `kantoor-hulp`),
Care-contracten (module `care`), projectfases bij akkoord (module `projecten`), de Notion-koppeling en de deallijst
(`koppeling.mjs`, module `geheimen-en-koppelingen`), Gmail-concepten (`gmail.mjs`, module `mail-kern`) en de MCP-tools (modules
`assistent-en-gesprek` en `uren-mcp`). De toets van de conceptvoorstellen voor mail (`voorstel-toets.mjs`) hoort sinds 21 december 2026 bij
de module `mail-weging-en-concepten`.

| Bestand | Rol | Aantal regels |
|---|---|---|
| `sales.mjs` | Alle offerteroutes (`maakSalesRoutes`), `statusWissel`, de PDF-spec, de import, de Gmail-controle, `openOffertes` | 1247 |
| `offerte-hoofdstuk.mjs` | Hoofdstukken en optietabel keuren en naar HTML | 126 |
| `offerte-lang.mjs` | Vaste delen van de lange offerte (Wie is DZT, kaartstijl) | 51 |
| `offerte-regels.mjs` | Werkregel uit producten, onderdelen per soort, de review | 80 |
| `offerte-uit-mail.mjs` | De ronde die een offerteconcept uit een klantmail maakt | 139 |
| `offerte_lees.py` | Velden uit een kit-PDF lezen voor de import | 210 |
| `offerte_pdf.py` | De offertekit aanroepen en de voorwaarden achter de PDF zetten | 111 |
| `offertestatus.js` | Statuswissel in het scherm (vragen en serveraanroep) | 53 |
| `producten.mjs` | Productroutes (`maakProductRoutes`), prijsberekening per product, foto's, leveranciers | 496 |
| `foto_verklein.py` | Een productfoto of een tekening voor de lange offerte verkleinen tot PNG (OFF-14, OFF-32) | 36 |
| `producten-notion.mjs` | Catalogus uit Notion naar `product` (geen aanroep meer, zie OFF-36) | 114 |
| `termijnen.mjs` | Betalingsschema en termijnfacturen | 96 |
| `rekenaar.js` | Rekensom Care en NERYX voor het scherm | 166 |
| `sales/schermen.js` | Schermen Offertes, Offerte, Calculatie en de Gmail-kaart; daarnaast schermen van andere modules | 2238 (deel) |
| `sales/sales.js` | De schil van `/sales` | 185 (deel) |
| `sales/sales.html` | De pagina `/sales` | 30 |
| `sales/sales.css` | Opmaak van `/sales` | 262 |
| `offertekit/kit/build.py`, `rail.py`, `common.py`, `verify.py` | De offertekit: HTML bouwen, rail, controle | 414, 148, 43, 140 |
| `offertekit/HERKOMST.md` | Herkomst en wijzigingen van de kit | 32 |
| `offertekit/assets/` | Logo's en lettertypen | (binair) |
| `scripts/offerte-versie-samenvoegen.mjs` | Beheerscript: twee imports samenvoegen tot versies (OFF-40) | 45 |
| `voorwaarden/maak.py` | De voorwaarden als PDF maken | 79 |
| `voorwaarden/algemene-voorwaarden-v1.txt`, `-v1-1.txt` en de twee PDF's | Tekst en PDF van de voorwaarden | 78, 78 |
| `server.mjs` | Aansluiten van de routes, sloten per host, `STATISCH`, twee achtergrondtaken | 2411 (deel) |
| `app.js` | Scherm Producten, menu, doorsturen naar het portaal | 10624 (deel) |
| `index.html` | Laadt `rekenaar.js`, `offertestatus.js` en `sales-schermen.js` in Command | 1888 (deel) |
| Migraties | `001`, `002`, `004`, `005`, `012`, `013`, `014`, `510`, `603`, `604`, `981`, `983`, `985`, `986`, `1000`, `1012`, `1013`, `1158`, `1280`, `1288`, `1294`, `1299`, `1300`, `1586`, `1587` | zie [gegevens](gegevens.md) |
| Toetsen | `offertestatus-toets.mjs`, `termijnen-toets.mjs`, `rekenaar-toets.mjs`, `toets-offerte-uit-mail.mjs`, `toets-offerteimport.mjs`, `sales/toets.mjs`, deel van `toets.mjs` | zie [toetsen](toetsen.md) |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:923-924` (`maakSalesRoutes`), `server.mjs:945`
(`maakProductRoutes`), `server.mjs:280-309` en `server.mjs:310-315` (sloten op het portaal), `server.mjs:1116` (`ZONDER_BON`),
`server.mjs:1187-1192` en `server.mjs:1241-1242` (`STATISCH`), `server.mjs:1948-1954` (taak `offerte-uit-mail`), `server.mjs:2353-2357`
(taak `offertemail`), `app.js:114-117` (doorsturen naar `/sales`), `app.js:368` (`SCHERMEN`), `app.js:538` (menu), `app.js:2624-2841`
(Producten), `app.js:3129` (Instellingen).

Gelezen, helemaal: `sales.mjs`, `offerte-hoofdstuk.mjs`, `offerte-lang.mjs`, `offerte-regels.mjs`, `offerte-uit-mail.mjs`,
`offerte_lees.py`, `offerte_pdf.py`, `offertestatus.js`, `producten.mjs`, `producten-notion.mjs`, `termijnen.mjs`, `rekenaar.js`,
`sales/sales.html`, `sales/sales.js`, `offertekit/HERKOMST.md`, `offertekit/kit/common.py`, `voorwaarden/maak.py`,
`scripts/offerte-versie-samenvoegen.mjs` (21 december 2026), de migraties `005`,
`012`, `013`, `014`, `603`, `604`, `981`, `983`, `985`, `986`, `1000`, `1012`, `1013`, `1158`, `1280`, `1288`, `1294`, `1299`, `1300`, `1586`.

Gelezen, deels: `db.mjs` (14-27), `hulp.mjs` (17-20) en `sql-poort.json` (209-212) voor OFF-40; `sales/schermen.js` (1-988, 2038-2238); `offertekit/kit/build.py` (1-14, 85-110, 273-300); `offertekit/kit/verify.py`
(1-100); `server.mjs` (252-320, 360-400, 915-945, 1114-1116, 1187-1245, 1404, 1549-1552, 1585, 1940-1955, 2262-2270, 2345-2360 en wat zoeken
op offerte, sales en producten gaf); `app.js` (110-130, 366-395, 530-545, 2624-2850, 3120-3135); `index.html` (1875-1880); migraties
`001` (88-140), `510` (1-36), `1587` (1-40); `CLAUDE.md` (221-400); `docs/ontwerp-offerte-import.md` (1-40); de toetsbestanden op de
koppen van de blokken; `voorwaarden/algemene-voorwaarden-v1-1.txt` (1-15).

Niet gelezen: `sales/sales.css` (alleen opmaak); `offertekit/kit/rail.py` (alleen de namen van de functies); `offertekit/assets/` (binair);
`voorwaarden/algemene-voorwaarden-v1.txt` en de inhoud van de voorwaarden na regel 15; `sales/schermen.js:989-2037` (Geld, Amex,
Analyse, Facturen, Inkoop en Care-contracten: andere modules, zie [verkeerd ingedeeld](open-vragen.md)); `sales.js:88-147` (Bedrijf en
Licenties: andere modules); `kantoor/dossier.mjs`, `webofferte/`, `orders/inkooptaken.mjs`, `werk/projecten.mjs`, `klanten/routes.mjs`
(alleen als koppeling genoemd).

## Wie mag wat

De rij rol per recht komt uit de migraties. Welke rechten een rol in productie heeft, is `[onbekend]` (zie
[inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| `offerte.lezen` (admin, finance, manager, techlead) | De lijst, het detail, de HTML, de PDF, de tekeningen, de mailcontrole | `sales.mjs:668`, `sales.mjs:676-719`, `sales.mjs:1049`, `sales.mjs:1105`, `sales.mjs:1145`, `sales.mjs:1232`; rollen: `migraties/003-identiteit-en-rechten.sql:17-21`, `migraties/1560-techlead-rechten.sql:19` |
| `offerte.schrijven` (admin, techlead) | Maken, opstellen, wijzigen, PDF, status, importeren, koppeling, verwijderen, schema, tekeningen, lessen, Gmail-concept, eigen concepten via de teamkoppeling | `sales.mjs:669` en elke schrijfroute; rollen: `migraties/003-identiteit-en-rechten.sql:21`, `migraties/1560-techlead-rechten.sql:20` |
| De eigenaar (e-mail gelijk aan `EIGENAAR_ADRES`) | Als enige een offerte op akkoord zetten | `sales.mjs:57`, `sales.mjs:243` |
| `tarief.lezen` (de server laat het alleen bij het account van de eigenaar) | Calculatie, verbodenlijst en review in het detail; ter review zetten; inkoop, leverancier, opslag en prijsregels bij producten; leveranciers lezen | `sales.mjs:695-698`, `sales.mjs:957`, `sales.mjs:1005`, `sales.mjs:1200`, `producten.mjs:266-269`, `producten.mjs:369`, `producten.mjs:394`; slot: `server.mjs:322`, `server.mjs:524` |
| `tarief.schrijven` (idem) | Prijsregels, rollen, leveranciers en contacten schrijven; eigen opslag of prijsregel op een product; een vaste verkoopprijs op hardware of licentie | `producten.mjs:310`, `producten.mjs:336`, `producten.mjs:356`, `producten.mjs:378`, `producten.mjs:401`, `producten.mjs:417`, `producten.mjs:445` |
| `product.lezen` (admin, finance, techlead) | De catalogus, een product, de foto, de rollen | `producten.mjs:264`, `producten.mjs:273-293`, `producten.mjs:349-354`, `producten.mjs:460`; rollen: `migraties/013-producten.sql:32`, `migraties/1560-techlead-rechten.sql:21` |
| `product.schrijven` (admin) | Product toevoegen en wijzigen, prijs toevoegen, foto en specs; de catalogus aanvullen vanuit een offerte | `producten.mjs:265`, `producten.mjs:195`, `sales.mjs:937`; rol: `migraties/013-producten.sql:32` |
| `factuur.schrijven` (blijft net als `tarief.*` alleen bij het account van de eigenaar) | Termijnfacturen bij akkoord | `sales.mjs:335`, `server.mjs:322`, `server.mjs:524` |
| Het agent-account (`ik.agent`) | Alleen verstuurd naar akkoord, met de rechten van de eigenaar voor die ene aanroep | `sales.mjs:1162-1176`; de route staat sinds 18 december 2026 niet meer in `AGENT_ROUTES` (`server.mjs:386-388`) |
| De maker van een concept via de teamkoppeling | Zijn eigen concept lezen, de PDF ophalen en opnieuw opstellen | `sales.mjs:452-461`, `sales.mjs:1117-1144`, `webofferte/webofferte.mjs:181` |
| Op `portal.dztechnologies.dev` | De offerteroutes en `/sales` alleen voor de eigenaar; met `offerte.lezen` alleen de lijst en de PDF, zonder concepten | `server.mjs:280-309`, `server.mjs:314-315`, `server.mjs:1550-1552`, `sales.mjs:682`, `sales.mjs:1157` |

## Functionaliteiten

Eén bestand per functionaliteit, in submappen van `functionaliteiten/` per onderdeel: `lijst-en-detail/`, `opstellen/`,
`bewerken-en-pdf/`, `status-en-versturen/`, `importeren/`, `producten/` en `schillen/`.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| OFF-01 | De offertelijst: zoeken en filteren | aan | [off-01](functionaliteiten/lijst-en-detail/off-01-de-offertelijst-zoeken-en-filteren.md) |
| OFF-02 | Een offerte openen: het detail | aan; vier kaarten niet getoond | [off-02](functionaliteiten/lijst-en-detail/off-02-een-offerte-openen-het-detail.md) |
| OFF-03 | De offerte bekijken als HTML of PDF per versie | aan | [off-03](functionaliteiten/lijst-en-detail/off-03-de-offerte-bekijken-als-html-of-pdf-per-versie.md) |
| OFF-04 | De webpagina-kaart in het detail | aan (scherm van een andere module) | [off-04](functionaliteiten/lijst-en-detail/off-04-de-webpagina-kaart-in-het-detail.md) |
| OFF-05 | Een lege offerte aanmaken | aan | [off-05](functionaliteiten/opstellen/off-05-een-lege-offerte-aanmaken.md) |
| OFF-06 | Wizard Nieuwe offerte met producten | aan | [off-06](functionaliteiten/opstellen/off-06-wizard-nieuwe-offerte-met-producten.md) |
| OFF-07 | Een offerte opstellen uit onderdelen | aan | [off-07](functionaliteiten/opstellen/off-07-een-offerte-opstellen-uit-onderdelen.md) |
| OFF-08 | Het eigen concept via de teamkoppeling | aan | [off-08](functionaliteiten/opstellen/off-08-het-eigen-concept-via-de-teamkoppeling.md) |
| OFF-09 | Calculatie Care en NERYX | aan | [off-09](functionaliteiten/opstellen/off-09-calculatie-care-en-neryx.md) |
| OFF-10 | Offerteconcept uit de mail | schaduw (beleid `offerteconcept`, beginstand `schaduw`) | [off-10](functionaliteiten/opstellen/off-10-offerteconcept-uit-de-mail.md) |
| OFF-11 | Lessen voor het volgende concept | aan | [off-11](functionaliteiten/opstellen/off-11-lessen-voor-het-volgende-concept.md) |
| OFF-12 | Een concept wijzigen | aan | [off-12](functionaliteiten/bewerken-en-pdf/off-12-een-concept-wijzigen.md) |
| OFF-13 | Hoofdstukken en optietabel | aan | [off-13](functionaliteiten/bewerken-en-pdf/off-13-hoofdstukken-en-optietabel.md) |
| OFF-14 | De lange offerte en tekeningen | aan | [off-14](functionaliteiten/bewerken-en-pdf/off-14-lange-offerte-en-tekeningen.md) |
| OFF-15 | De PDF maken met de offertekit | aan; kaart Controle niet getoond | [off-15](functionaliteiten/bewerken-en-pdf/off-15-de-pdf-maken-met-de-offertekit.md) |
| OFF-16 | Algemene voorwaarden achter de offerte | aan | [off-16](functionaliteiten/bewerken-en-pdf/off-16-algemene-voorwaarden-achter-de-offerte.md) |
| OFF-17 | Ter review | aan | [off-17](functionaliteiten/bewerken-en-pdf/off-17-ter-review.md) |
| OFF-18 | Status wisselen en een nieuwe versie | aan | [off-18](functionaliteiten/status-en-versturen/off-18-status-wisselen-en-nieuwe-versie.md) |
| OFF-19 | Akkoord: project, Care-contract en inkooptaken | aan | [off-19](functionaliteiten/status-en-versturen/off-19-akkoord-project-care-en-inkooptaken.md) |
| OFF-20 | Klaarzetten in Gmail | aan | [off-20](functionaliteiten/status-en-versturen/off-20-klaarzetten-in-gmail.md) |
| OFF-21 | Verstuurd herkennen in Gmail | aan | [off-21](functionaliteiten/status-en-versturen/off-21-verstuurd-herkennen-in-gmail.md) |
| OFF-22 | Betalingsschema per offerte | aan; scherm niet getoond | [off-22](functionaliteiten/status-en-versturen/off-22-betalingsschema-per-offerte.md) |
| OFF-23 | Termijnfacturen bij akkoord | aan | [off-23](functionaliteiten/status-en-versturen/off-23-termijnfacturen-bij-akkoord.md) |
| OFF-24 | Een offerte verwijderen | aan | [off-24](functionaliteiten/status-en-versturen/off-24-een-offerte-verwijderen.md) |
| OFF-25 | Import: het voorbeeld uit de PDF | aan | [off-25](functionaliteiten/importeren/off-25-import-het-voorbeeld-uit-de-pdf.md) |
| OFF-26 | Import vastleggen en automatisch koppelen | aan | [off-26](functionaliteiten/importeren/off-26-import-vastleggen-en-automatisch-koppelen.md) |
| OFF-27 | Importeren uit een Harvest-estimate | aan | [off-27](functionaliteiten/importeren/off-27-importeren-uit-een-harvest-estimate.md) |
| OFF-28 | De koppeling van een import wijzigen | aan | [off-28](functionaliteiten/importeren/off-28-de-koppeling-van-een-import-wijzigen.md) |
| OFF-29 | Een import bewerkbaar maken | aan | [off-29](functionaliteiten/importeren/off-29-een-import-bewerkbaar-maken.md) |
| OFF-40 | Twee imports samenvoegen tot versies (beheerscript) | aan als los script; geen route of taak | [off-40](functionaliteiten/importeren/off-40-twee-imports-samenvoegen-tot-versies.md) |
| OFF-30 | De productcatalogus lezen | aan | [off-30](functionaliteiten/producten/off-30-de-productcatalogus-lezen.md) |
| OFF-31 | Producten en prijzen beheren | aan | [off-31](functionaliteiten/producten/off-31-producten-en-prijzen-beheren.md) |
| OFF-32 | Productfoto en specs | aan | [off-32](functionaliteiten/producten/off-32-productfoto-en-specs.md) |
| OFF-33 | De verkoopprijs per product berekenen | aan | [off-33](functionaliteiten/producten/off-33-de-verkoopprijs-per-product-berekenen.md) |
| OFF-34 | Prijsregels en productrollen | aan | [off-34](functionaliteiten/producten/off-34-prijsregels-en-productrollen.md) |
| OFF-35 | Leveranciers en contacten | aan | [off-35](functionaliteiten/producten/off-35-leveranciers-en-contacten.md) |
| OFF-36 | Productcatalogus uit Notion | uit: geen aanroep in de code | [off-36](functionaliteiten/producten/off-36-productcatalogus-uit-notion.md) |
| OFF-37 | De Sales-schil op het portaal | aan, alleen de eigenaar | [off-37](functionaliteiten/schillen/off-37-de-sales-schil-op-het-portaal.md) |
| OFF-38 | Offertes in Command | aan; op het portaal doorgestuurd | [off-38](functionaliteiten/schillen/off-38-offertes-in-command.md) |
| OFF-39 | Open offertes voor het Kantoor | aan (geen scherm in deze module) | [off-39](functionaliteiten/schillen/off-39-open-offertes-voor-het-kantoor.md) |

Offline en toestellen: geen bestand. De Sales-schil bewaart bewust niets op het toestel en heeft geen servicewerker
(`sales/sales.html:6-8`, `sales/sales.js:6-7`); de wachtrij van Command (`app.js`) is voor deze module niet onderzocht.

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
| Open vragen, niet onderzocht en verkeerd ingedeeld | [open-vragen.md](open-vragen.md) |

De ingangen voor het vervolgonderzoek staan onderaan elk bestand van een functionaliteit.

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven is op 21 december 2026 bijgewerkt naar de nieuwe toewijzing. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `foto_verklein.py` | `notities` | 2 | 0 |
| `scripts/offerte-versie-samenvoegen.mjs` | `uitrol-en-bewaking` | 0 | 1 |

Beschreven op 21 december 2026 in OFF-40.

**Weg naar een andere module (21 december 2026):** `voorstel-toets.mjs` (229 regels) hoort sinds het besluit van Losseny van 21 december 2026 bij de module mail-weging-en-concepten (*"alles klopt"* op het advies van Claude; bij dit bestand liet Losseny de keuze aan Claude: *"kies de meest logische"*). Het toetst de conceptvoorstellen voor mail, die mail-weging-en-concepten beschrijft; de beschrijving staat in [toetsen van mail-weging-en-concepten](../../mail-en-communicatie/mail-weging-en-concepten/toetsen.md). Deze module had er geen functionaliteit over; alleen de vermelding in de bestandentabel en in [toetsen](toetsen.md) is weggehaald. Het bestand is op 21 december 2026 helemaal gelezen: het laadt geen bestand van deze module (`voorstel-toets.mjs:19-22`, `voorstel-toets.mjs:191`, `voorstel-toets.mjs:196`). Eén gesprek in de toets heeft een offerte als onderwerp, maar wordt als gewone mail behandeld (`voorstel-toets.mjs:169-172`).
