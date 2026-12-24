# Prioriteiten van Losseny

**Stand:** 23 december 2026 (mail tot 10:40 verwerkt). **Voorstel van Claude**, op basis van de keuzes van Losseny hieronder; de volgorde en het starten zijn nog niet per taak bevestigd.

**Waarom dit bestand bestaat:** één lijst van alles wat Losseny moet doen, met wat er eerst nodig is. Losseny, 17 december 2026: *"laten we dit in prios opzetten en dan
een skill voor maken"*. Bijhouden met de skill `prioriteiten`. De dagplanning staat in de weekplanning, niet hier.

## Afspraken

- **Neryx gaat voor** (Losseny, 17 december 2026: *"neryx taken hebben sws prio"*). Ander werk komt er alleen tussen met een harde termijn of als iemand erop wacht (invulling Claude).
- **PRIO 1** Neryx · **PRIO 2** heeft een datum, moet ertussendoor · **PRIO 3** overig.
- **Bakken** (Losseny wilde algemene labels): **Beheer** (draaiend en veilig houden), **Klanten** (bij of voor een klant), **Ontwikkeling** (bouwen of verbeteren),
  **Onderzoek** (eerst uitzoeken), **Organisatie** (alles eromheen).
- **Eerst nodig** = wat klaar moet zijn voordat de taak kan beginnen (Losseny: *"een kolom dependencies"*). "nr" verwijst naar deze lijst.
- **Start:** ja · nee · nakijken (niet bekend).

Bronnen: portaal (`mijn_werk`, `project_taken`, `werk_lezen`), de code van Neryx, de planning van week 51 en de mail tot 21 december 2026, 10:07 ([overzicht mail 21 dec](mail-overzicht/mail-overzicht-2026-12-21.md)).

## PRIO 1: Neryx

### Beheer

| Nr | Taak | Wanneer | Eerst nodig | Start |
|---|---|---|---|---|
| 1 | **PRO-1405** Schijf van de database loopt vol: groei meten, ruimte maken, voorstel voor een vaste plek aan Dennie | urgent | Niets. Het terugzetten testen kan pas na nr 4 | ja |
| 2 | **PRO-1302** VPN: is Amine nog beheerder? Losseny toevoegen, dan Amine eruit | 18 dec 2026 | Niets. Volgorde: eerst Losseny, dan Amine | ja |
| 3 | ~~**Cloudflare** uitnodiging accepteren~~ **klaar** (gezegd door Losseny, 18 dec 2026) | 19 dec 2026, 15:26 | Niets | klaar |
| 4 | ~~**PRO-1456** Nachtelijke back-up opzetten, terugzetten testen~~ **klaar** in het portaal op 20 dec 2026 (besluit Losseny: *"ja zet hem op klaar"*; [verslag](../development/neryx/2026-12-18-back-up-naar-r2-inrichten.md)). Dennie melden: concept klaar | | | klaar |
| 4b | **PRO-1514** R2-token en herstelsleutel van de Neryx-back-up in de kluis | | De keuze van de kluis (Dennie) | nee |
| 5 | **PRO-1457** Houdt een uitgeschakelde gebruiker toegang? Kan een klant een herstart klaarzetten? | | Testopstelling met een klantaccount | nakijken |
| 6 | **DZT-30** Controle op toegang per klant en de database, 2 kritieke punten | | Eerst nakijken wat al is opgelost; de toegangscontrole is in de code intussen gebouwd | ja |
| 61 | **Toegang van Amine in Neryx**: met zijn account nagaan waar hij nog bij kon; de verlopen API-key van de agent (stand-up 18 dec, overdracht) | week 52 en 53 | Hangt samen met nr 2; Jona maakt het ticket met subtickets | ja |
| 77 | **SSH-sleutels van Amine**: antwoord aan Jona verstuurd op 23 dec 2026 ([concept](../intern/beveiliging/concept-antwoord-jona-ssh-sleutels-amine.md)). Besluit Losseny: de sleutel blijft tot het omwisselen (*"zo dringend is het niet"*; de laptop van Amine is bij Losseny). Te doen: (a) Headscale nakijken (SER-949); (b) de DZT-sleutel maken (SER-948, Losseny: *"ik maak hem"*); (c) samen met Jona omwisselen, office-desktop eerst, op beide plekken (administrators_authorized_keys en het gebruikersprofiel) | **vrijdag 25 dec 2026** met Jona | (a) toegang tot de productieserver; (b) een plek in de kluis voor de privésleutel | ja |

### Klanten

| Nr | Taak | Wanneer | Eerst nodig | Start |
|---|---|---|---|---|
| 7 | ~~**SER-864** Henz: opnames die steeds starten en stoppen~~ **naar Mahir**: Dennie zette het ticket op 18 dec 2026 op naam van Mahir; in de overdracht is "Henz: alle tickets" van Mahir | was 8 dec 2026 | | weg |
| 8 | **PRO-1296** Harlem: Neryx-data herstellen; geen data sinds 8 november | was 27 nov 2026 | nr 2. Geen contract: afstemmen met Dennie | nee |
| 9 | **SER-920** KNHS: Neryx installeren, met Jona en Mahir | | Documentatie lezen, toegang tot het systeem, datum met Jona en Mahir | ja |
| 10 | **PRO-1511** Sea Huntress: Neryx op de nieuwe Smart Client | | Toegang op afstand en een moment met de boot | nakijken |
| 11 | **PRO-1303** Agent 0.7.1 op alle locaties | | Niets gevonden; 0.7.1 is al gebouwd en ondertekend | ja |
| 12 | **PRO-1304** `bd-cctv-client` naar onze eigen VPN | | nr 2 | nee |
| 13 | **PRO-1305** Henz: cameratelling klopt niet (117 gemeld, 111 echt) | | De oplossing staat al op branch `fix-archived-camera-count` (26 november): nakijken en samenvoegen. Daar staat 103 actief | ja |
| 14 | **PRO-1262** HVC: Guardian installeren | 7 jan 2027 | Tender winnen (6 januari) en akkoord van HVC-IT | nee |
| 62 | **Fleet**: draait Neryx bij IJzer & Schroot Putten, KNHS Ermelo en de Sea Huntress? (overdracht, punt 5) | vóór de kerst | Toegang tot Fleet | ja |
| 78 | **Evos**: vraag 3 tot en met 6 van het cyberteam over Neryx beantwoorden met Mahir (hosting, back-up, AI-model, risk assessment, minimale rechten) ([mail](../klanten/evos/mail/2026-12-22-vragen-cyberteam-offerte-of-202626.md)) | **23 of 24 dec 2026**; offerte geldig tot 27 dec | Het formulier Cloud Risk Assessment (via Tom Dearie); de echte stand van de AI-analyse (token ingetrokken) | bezig: antwoord aan Mahir verstuurd op 23 dec 2026 ([concept](../klanten/evos/concept-antwoord-mahir-vragen-cyberteam.md)); open: kleinste Milestone-rol testen met Mahir, de Cloud Risk Assessment invullen als het formulier er is, nakijken of vragen via Neryx vooraf worden vervangen |
| 83 | **Neryx-koppeling (MCP) afschermen**: de uitvoer van `run_powershell` gaat onafgeschermd naar Claude ([testrapport Jona, 23 dec 2026](../development/neryx/2026-12-23-testrapport-afscherming-koppeling-claude.md); `server/routers/remote_mcp.py` heeft geen afscherming). Afscherming inbouwen, of minstens wachtwoorden eruit filteren; daarna herhaalt Jona zijn tests. Tot die tijd: geen wachtwoorden opvragen via de koppeling ([concept](../klanten/evos/concept-aanvulling-mahir-koppeling-zonder-afscherming.md)) | "zo snel mogelijk" (Losseny, 23 dec 2026) | Stap 3 van Jona (lezen uit een testbestand) | ja |
| 84 | **Claude-token voor de AI-analyse van Neryx**: tijdelijk via amine@ een nieuw token maken (besluit Losseny, 23 dec 2026: *"ik ga het doen"*); daarna in de kluis en op de server, Neryx herstarten en testen. Op termijn een zakelijk account van DZT (keuze Dennie). Hoort bij SER-950 | | Dat de inlogcode voor amine@ in Linear binnenkomt (niet nagekeken) | ja |
| 79 | ~~**KNHS**: Jona antwoorden over het kennisartikel~~ **beantwoord** op 23 dec 2026 ([concept](../klanten/knhs/concept-antwoord-jona-installatie-neryx.md)). SER-920 gaat naar Jona en Mahir; zij testen eerst op een NUC op kantoor en sturen het verslag als Markdown of pdf. Losseny: de vingerafdruk van het certificaat vergelijken als Jona hem stuurt; het verslag controleren | | Het verslag van Jona en Mahir | wacht |

### Ontwikkeling

| Nr | Taak | Wanneer | Eerst nodig | Start |
|---|---|---|---|---|
| 15 | **PRO-1406** Runbook-engines testen | | nr 25 en het Milestone-systeem op kantoor. Aanzetten per locatie pas na akkoord van Dennie | nee |
| 16 | **PRO-1420** Live status in My DZT | | Keuze: hoe het portaal veilig bij Neryx komt. Hangt samen met nr 17 | ja |
| 17 | **SER-825** Camerastatus per locatie voor het portaal | | Branch `report-fixes` terugvinden; commit 2e4389b staat niet in de lokale kopie | nakijken |
| 18 | **PRO-1407** .NET-integratie en PowerShell-opzet | | Besluit van Losseny: maken we de ombouw af? | ja |
| 19 | **PRO-1408** Milestone-gebruiker in de onboarding | | Niets gevonden | ja |
| 20 | **PRO-1409** App, Electron en portaal één uiterlijk | | Niets gevonden | ja |
| 21 | **PRO-1411** App in de App Store en Google Play | | Developeraccounts (aangevraagd door Dennie) | nee |
| 22 | **PRO-1448** Dia 06 en 07 nakijken | | De presentatie moet gepubliceerd zijn | nakijken |
| 23 | **PRO-1396** HVC: live gegevens en SLA-cijfers | 31 mrt 2027 | Tender winnen, nr 14 en nr 16 | nee |
| 24 | **PRO-1268** Privacy Guard: fout oplossen, uitrollen bij HVC | 30 sep 2027 | De fout: niets. Uitrollen: tender winnen | ja |

### Onderzoek

| Nr | Taak | Wanneer | Eerst nodig | Start |
|---|---|---|---|---|
| 25 | **PRO-1458** Welke playbooks staan er in productie, en staat de motor aan? | | Toegang tot de productieserver | ja |
| 26 | **PRO-1459** Herstart via ONVIF bij onze merken | | Lijst van cameramerken bij klanten | ja |
| 27 | **PRO-1410** Firmware via de Milestone SDK | | Niets gevonden | ja |

## PRIO 2: heeft een datum

### Beheer

| Nr | Taak | Wanneer | Eerst nodig | Start |
|---|---|---|---|---|
| 28 | ~~**GitHub-tokens "dzt portaal" en "dzt port"**: zelf gemaakt? Anders verwijderen~~ **klaar**: door Losseny zelf gemaakt (gezegd door Losseny, 18 dec 2026) | 18 dec 2026 | Niets | klaar |
| 63 | **Supportmailbox** `support-inbox@` maken in Google Workspace (2FA, lid van support@) en koppelen aan het portaal; hoort bij PRO-1506 ([mail](../development/dzt-portal/mail/2026-12-19-supportmail-naar-portaal-linear-opzeggen-dennie.md)) | "zo snel mogelijk" | Beheerrechten in Google Workspace (nakijken); toegang tot 1Password (besluit Losseny, 23 dec 2026); een licentie. Uitgewerkt in [taak](../development/dzt-portal/taak-supportmailbox.md) | later (besluit Losseny, 23 dec 2026) |
| 80 | **Linear Triage** overnemen van Jona: klantvragen als ticket in het portaal ([mail](../development/dzt-portal/mail/2026-12-19-supportmail-naar-portaal-linear-opzeggen-dennie.md)) | 27 tot en met 30 dec 2026 | Toegang tot Linear: is er (Losseny, 23 dec 2026) | ja; toegezegd aan Jona (concept 23 dec 2026) |
| 64 | **TeamViewer 15.84.7** op de eigen DZT-apparaten (dia Losseny in de overdracht) | week 52 | Weten welke apparaten van DZT TeamViewer hebben | ja |
| 65 | **Alles on-prem**: voorstel met kosten op vijf vragen, met Jona ([mail](../intern/beveiliging/mail/2026-12-19-alles-on-prem-via-vpn-met-2fa-dennie.md)) | bespreken 5 jan 2027 | Hangt samen met nr 49 en 50 | ja |

### Klanten

| Nr | Taak | Wanneer | Eerst nodig | Start |
|---|---|---|---|---|
| 29 | ~~**Dennie antwoorden**: Mahir als update master~~ **klaar**, verstuurd 18 dec 2026. De vraag over de Sea Huntress niet gesteld (besluit Losseny) | 18 dec 2026 | Niets | klaar |
| 30 | **Louis Vuitton en Chanel**: een dag in januari, doorgeven aan Jona. Dennie, 19 dec 2026, aan iedereen: Barry een voorstel met datum en tijd sturen, samen met Chanel PC Hooftstraat ([mail](../klanten/circet/mail/2026-12-19-onderhoud-lv-datum-voor-barry-dennie.md)) | voor januari 2027 | Agenda van Jona en Mahir; niet op 8 januari | ja |
| 31 | **PRO-1275** HVC: stuk 10 tot en met 13 nagelopen (23 dec 2026); bevindingen als vragen aan Edwin ([concept](../klanten/hvc/concept-antwoord-edwin-verificatiestukken.md)). Daarna: zijn antwoorden verwerken | 6 jan 2027 | Antwoord van Edwin | ja |
| 32 | **PRO-1276** HVC: informatiebeveiligingsbeleid | 6 jan 2027 | Het concept in Drive | ja |
| 66 | **Chanel**: licentie terug naar DZT en Care Plus bestellen. Verdeling (23 dec 2026, verstuurd aan Jona): Jona doet Barry; Losseny mailt Sam samen met Jona, cc Dennie en Jona (concept staat in Gmail, versturen later op 24 dec 2026: *"nee later doen we dat"*); Jona had Barry op 21 dec al naar de bevestiging gevraagd, zonder antwoord en regelt bij bevestiging de licentie bij Sam en de quote en bestelling bij BusinessCom (IO260671); Losseny meldt Dennie de stand aan het eind van de dag ([concepten](../klanten/circet/concept-chanel-verdeling-en-mail-sam.md)) | **24 dec 2026**; voor 31 dec 2026 | De bevestiging van Chanel aan Sam | ja |
| 67 | ~~**Boka Spearfish**: wie gaat op 4 januari aan boord~~ **vervallen**: Boskalis keurt de offerte niet goed voor januari; Jeffrey kan 4 januari niet; Dennie plant een gesprek na de vakantie (Edwin, 23 dec 2026, [mail](../klanten/boskalis/mail/2026-12-19-boka-spearfish-offerte-of-202633-dennie.md)) | | | weg |
| 68 | ~~**NHG**: serverkeuze en opslag~~ **verstuurd** aan Edwin op 23 dec 2026 ([concept](../klanten/nhg/concept-antwoord-edwin-serverkeuze.md)): HPE DL20 Gen11 van Dutch IT, 2 x 16 TB ruim genoeg. Open bij Edwin: RAID (VROC of controller), rails, garantie on-site, de 30 dagen bij Cindy; bij Jona: Windows 11 Pro of Windows Server | | De antwoorden van Edwin en Jona | wacht |
| 69 | **ASWF (RH Marine)**: scope voor de GigE Vision-encoder met Jona; Mahir doet de redundantie (verdeling van Mahir, akkoord 23 dec 2026). Losseny leest eerst rapport v0.3 (portaal, stijldocument 24) en kijkt het advies van Mahir na voordat het naar Dennie gaat. SDK of GStreamer kiezen jullie samen op **vrijdag 25 dec 2026** ([concept](../klanten/aswf/concept-antwoord-mahir-verdeling.md)) | stukken voor 5 jan 2027 | Rapport v0.3 gelezen | ja |
| 70 | **MY Treehouse**: nakijken en uitzoeken welke IT-partij hun IT kan oppakken; "Losseny of Mahir" | vóór 5 jan 2027 | Afspreken met Mahir wie het doet; toegang vragen | nakijken |
| 71 | **Booking.com**: foto van de managementserver naar Dennie; "wie er het eerst is" | vóór 5 jan 2027 | Op kantoor zijn | ja |

### Organisatie

| Nr | Taak | Wanneer | Eerst nodig | Start |
|---|---|---|---|---|
| 33 | ~~**WBSO**: is de aanvraag ingediend?~~ **klaar**: ingediend, bevestigd door Thomas op 18 dec 2026, 10:15 ([mail](../wbso/mail/2026-12-18-aanvraag-ingediend-thomas.md)). Een adviseur van RVO belt waarschijnlijk voor een intake | 18 dec 2026 | | klaar |
| 34 | **PRO-1368** Bezoek van school voor de stage van Jakub plannen | 18 dec 2026 | Datum van Rick Mussche (Nova College) | ja |
| 35 | **Uitnodiging** voor 8 januari accepteren | 18 dec 2026 | Niets | ja |
| 36 | **WBSO-urenadministratie** klaar | voor 1 jan 2027 | Kiezen waar de uren en het bewijs komen. Thomas, 18 dec 2026: uren per medewerker per dag, en een projectadministratie (verslagen, notities, testresultaten, code). Thomas bood op 7 dec 2026 aan in januari te helpen | ja |
| 85 | **WBSO: de ingediende aanvraag inlezen** (bijlage `WBSO aanvraag 2027.1 (DZ Technologies BV)_DEF.pdf` bij de mail van Thomas van 18 dec 2026): nakijken of de drie wijzigingen van 17 dec erin staan (fasering T1 tot en met T3 op 30-09-2027 en T4 en T5 op 31-12-2027, Losseny contactpersoon, EUR 33) en de definitieve versie in `wbso/` bewaren ([mail](../wbso/mail/2026-12-18-aanvraag-ingediend-thomas.md)) | later (besluit Losseny, 24 dec 2026: *"zet inlezen als taak om later op te pakken"*) | Niets | ja |
| 37 | **Strategiesessie** 8 jan 2027: de punten van 17 dec zijn gestuurd. Nog: top 3 portaal en top 3 support voorbereiden (met Claude), en voor 6 jan eventueel een aanvulling met nieuwe punten (AI-analyse en Claude-account, afscherming koppeling, on-prem, Notion) ([voorbereiding](../intern/overleg/2027-01-08-strategiesessie-voorbereiding.md)) | aanvulling voor 6 jan 2027; sessie 8 jan 2027 | Na de vakantie, als het onderzoek naar on-prem en de Mobile Client verder is | ja |
| 38 | **Supportdienst week 53** (28 dec 2026 tot en met 3 jan 2027), vervanger Edwin (rooster in de overdracht van Dennie, 18 dec 2026) | week van 28 dec 2026 | Niets; ruilen alleen na afspraak | ja |
| 72 | **Notion**: antwoord aan Dennie (concept 23 dec 2026). Na 5 jan 2027 samen met Dennie de code aanpassen, uitrollen volgens zijn handboek en dan de sleutels intrekken ([bevindingen](../development/dzt-portal/notion-sleutels-intrekken-bevindingen.md)); daarbij het handboek `docs/handboek/` nalopen | antwoord voor 5 jan 2027; aanpassen na 5 jan | De pc en het akkoord van Dennie | ja |

## PRIO 3: overig

### Beheer

| Nr | Taak | Wanneer | Eerst nodig | Start |
|---|---|---|---|---|
| 39 | **SER-907** RustDesk: werkwijze maken en testen | | Een testsysteem | ja |
| 40 | **UniFi**: uitnodiging DZT Router accepteren | | Niets | ja |
| 73 | **RustDesk**: client installeren, kennisartikel met adres en publieke sleutel, onderling testen en daarna bij één klant, met Jona; hoort bij nr 39 ([mail](../intern/teamviewer/mail/2026-12-19-rustdesk-uitproberen-dennie.md)) | TeamViewer verlengt in april | Niets: adres en publieke sleutel heeft Losseny | ja |
| 81 | **RustDesk**: de publieke sleutel van de server opzoeken en met het adres naar Jona sturen; daarna het kennisartikel van Jona nakijken, in de eerste week van januari samen testen, het akkoord van een klant vragen; overzetten samen met Mahir ([concept, verstuurd 23 dec 2026](../intern/teamviewer/concept-antwoord-jona-rustdesk.md)) | test eerste week jan 2027 | Weten waar de publieke sleutel staat (Losseny zoekt het uit) | ja |

### Klanten

| Nr | Taak | Wanneer | Eerst nodig | Start |
|---|---|---|---|---|
| 41 | **Certificaat Putten** koppelen en testen | | Bepalen wie het doet | nakijken |
| 42 | **PRO-1449** ASWF: ORBNET-driver en licentie | | Geen contract: eerst afstemmen met Dennie | nee |
| 43 | **PRO-1265** HVC: update-bot en testprocedure | 7 jan 2027 | Tender winnen; Milestone-testserver | nee |
| 44 | **PRO-1266** HVC: toegang, MFA, jaarlijkse controle | 7 jan 2027 | Tender winnen; accounts van HVC-IT | nee |
| 45 | **PRO-1263** HVC: dashboard | 30 jan 2027 | Tender winnen | nee |
| 46 | **PRO-1267** HVC: nulmeting en upgrade van Milestone | 31 jan 2027 | Tender winnen; nr 44 | nee |
| 47 | **PRO-1264** HVC: sjabloon maandrapport | 1 feb 2027 | Tender winnen | nee |

### Ontwikkeling

| Nr | Taak | Wanneer | Eerst nodig | Start |
|---|---|---|---|---|
| 48 | **My DZT en portaal testen** op de nieuwe Windows-machine, met Jona | | Weten welke machine het is; GitHub-toegang | nakijken |
| 49 | **PRO-1503** Portaal: verhuisplan en inventaris, met Jona | | Niets gevonden | ja |
| 50 | **PRO-1504** Portaal: advies over de host, met Jona | | Beter na nr 49 (voorstel Claude). De keuze is van Dennie | ja |
| 51 | **PRO-1506** Mail aan support@ in het portaal, met Jona | | Eerst een week meedraaien zonder dat het iets doet; aanzetten na akkoord van Dennie | ja |
| 74 | **Portaal in C#**: structuur en template opzetten, Jona stap voor stap meenemen; alleen naar develop na review (stand-up 18 dec, overdracht) | | De coding conventions (klaar op 17 dec 2026) | ja |

### Onderzoek

| Nr | Taak | Wanneer | Eerst nodig | Start |
|---|---|---|---|---|
| 52 | **Keeper**: prijs van Secrets Manager opvragen | | Antwoord van Dennie op de mail van 17 december | nee |
| 75 | **Mobile Client bij klanten**: eerst dieper onderzoek naar de technische keuze (VPN of proxy met MFA; werkt de app van Milestone ermee; wat merkt de gebruiker; kan het via Neryx en Headscale; certificaat), daarna met Mahir Roy Elfering (Previder) bellen over Henz; nog niet met Hans ([mail](../intern/beveiliging/mail/2026-12-19-mobile-client-via-vpn-of-proxy-dennie.md), [antwoord](../intern/beveiliging/concept-antwoord-dennie-mobile-client.md)) | voor 5 jan 2027 (overzicht Jona) | Het overzicht per klant van Mahir en Jona helpt | ja |

### Organisatie

| Nr | Taak | Wanneer | Eerst nodig | Start |
|---|---|---|---|---|
| 53 | **Milestone-trainingen**: opmerkingen aan Dennie | stond voor week 51 | De opzet van Dennie lezen | ja |
| 54 | **Concept over TeamViewer** van 15 december versturen of weggooien | | Nalezen of het nog klopt | ja |
| 55 | **Coach**: ja of nee, en hoe | | Niets | ja |
| 56 | **PRO-1486** Oude klantdocumentatie naar de nieuwe Drive-mappen | | Niets gevonden | ja |
| 57 | **PRO-1277** HVC: security-training | 31 mrt 2027 | Tender winnen | nee |
| 76 | **Eigen opzet delen**: Markdown, Obsidian en de skills voor mail en uren (stand-up 18 dec) | | Niets | ja |
| 82 | **Jakub**: afspraken bevestigd op 23 dec 2026 ([concept](../intern/stage/jakub/concept-antwoord-afspraken-tickets.md)): tickets op In Review en samen nalopen met Jona; elke dag aan het eind van de dag het dagverslag en de stageverslagen naar Losseny; na elke fase een kort controlemoment. Losseny leest de verslagen | doorlopend | Niets | ja |

## Wacht op een ander

| Nr | Taak | Op wie | Waarop |
|---|---|---|---|
| 58 | **PRO-1510** BACnet-patch bij Tata Steel | Tata, via Edwin | Upgrade van Milestone bij Tata |
| | Kluis, 4G-router bij Evos, GitHub Team | Dennie | Antwoord op de mails van 17 december 2026 |
| | **RVO**: intake-gesprek over de WBSO | RVO | Thomas, 18 dec 2026: een adviseur belt waarschijnlijk; inhoudelijke vragen naar SubVice |
| | **eSIM** via de provider regelen; **uitnodiging voor het TC1-examen** | Dennie | Mail van 18 december 2026, 13:27 ([mail](../intern/mail/2026-12-18-esim-en-tc1-examen-dennie.md)) |

## Waarschijnlijk klaar, te bevestigen

| Nr | Taak | Waarom |
|---|---|---|
| 59 | **PRO-63** Training Port of Rotterdam | De training was op 26 november 2026 |
| 60 | **Sherpa**: elf oude acties in [../klanten/acties-klanten.md](../klanten/acties-klanten.md) | De update en de verhuizing zijn gedaan |

## Wat maakt het meeste los

- **nr 2** (VPN) maakt nr 8 en 12 mogelijk.
- **nr 3** (Cloudflare, klaar op 18 december 2026) maakt nr 4 mogelijk, en daarmee het testen van het terugzetten bij nr 1.
- **nr 25** (playbooks) maakt nr 15 mogelijk.
- **6 januari 2027** (uitslag van de HVC-tender) bepaalt nr 14, 23, 43 tot en met 47 en 57.

## Logboek

- **17 december 2026** (Losseny gaf de regels en labels; Claude schreef): eerste versie met 60 punten.
- **18 december 2026** (gezegd door Losseny: *"github token was ik en cloudflare heb ik al geaccepteerd"*; Claude schreef): nr 3 en nr 28 klaar; nr 28 geldt ook voor het tweede token "dzt port" (17 december 2026, 22:31); nr 4 op nakijken.
- **18 december 2026** (Claude): nr 29 klaar; antwoord aan Dennie verstuurd om 09:28.
- **18 december 2026** (Losseny vroeg: *"stuur hem nu een mail"*; Claude verstuurde om 13:27): Dennie gevraagd de provider te bellen voor de eSIM en een uitnodiging te sturen voor het TC1-examen; staat bij "Wacht op een ander".
- **18 december 2026** (besluit Losseny: back-up van Neryx heeft vandaag de hoogste prio): nr 4 bezig; bucket, token en eerste back-up klaar.
- **20 december 2026** (Claude): nr 4 bijna klaar; fase 1 tot en met 4 van de back-up gedaan, Dennie nog melden.
- **20 december 2026** (Losseny vroeg om een taak): nr 4b PRO-1514 toegevoegd (kluis voor token en herstelsleutel).
- **20 december 2026** (besluit Losseny): PRO-1456 op klaar in het portaal.
- **21 december 2026** (Losseny: *"haal mijn mails op"*; Claude schreef, voorstel): nr 61 tot en met 76 uit de overdracht van Dennie en zijn mails van 18 en 19 december; nr 7 naar Mahir; nr 33 klaar; nr 30, 36, 37 en 38 bijgewerkt.
- **23 december 2026** (besluit Losseny: *"laten we het als taak opslaan in dzt personal. dan pak ik het later op"*): nr 63 uitgewerkt als taak, op later.
- **23 december 2026** (Losseny: *"haal eerst mijn mails op"*; Claude schreef, voorstel): nr 77 tot en met 82 uit de mail van 21 tot en met 23 december ([overzicht](mail-overzicht/mail-overzicht-2026-12-23.md)).
- **23 december 2026** (Claude, na opnieuw ophalen): nr 67 vervallen (Boskalis).
- **23 december 2026** (Losseny: *"verstuurd maar"*): nr 78, antwoord aan Mahir over Evos verstuurd.
- **23 december 2026** (Losseny: *"verstuur maar"*): nr 77, antwoord aan Jona verstuurd; omwisselen vrijdag 25 december met Jona.
- **23 december 2026** (besluit Losseny: *"dat fixen we gewoon zo snel mogelijk"*): nr 83, afscherming in de Neryx-koppeling.
- **23 december 2026** (Losseny: *"stuur maar"*): nr 79, antwoord aan Jona over KNHS verstuurd.
- **23 december 2026** (Losseny: *"akkoord"*): nr 81, antwoord aan Jona over RustDesk verstuurd, met stappenplan.
- **23 december 2026** (Losseny: *"akkoord"*): nr 82, antwoord over de afspraken met Jakub verstuurd.
- **23 december 2026** (Losseny: *"versturen maar"*): nr 68, serverkeuze NHG verstuurd.
- **23 december 2026** (besluit Losseny, verdeling A): nr 66 Chanel, verdeling verstuurd aan Jona; mail aan Sam staat klaar voor 24 december.
- **23 december 2026** (Losseny): nr 69 bijgewerkt: verdeling ASWF, rapport v0.3 lezen voor vrijdag 25 december.
- **23 december 2026** (besluit Losseny): nr 84, tijdelijk Claude-token via amine@.
- **23 december 2026** (besluit Losseny): nr 37 bijgewerkt; de stand van zaken van Jona (21 december) vervalt.
- **24 december 2026** (besluit Losseny): nr 85, de ingediende WBSO-aanvraag inlezen, voor later.
- **24 december 2026** (Losseny): nr 66, mail aan Sam blijft als concept, later versturen.
