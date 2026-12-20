# Prioriteiten van Losseny

**Stand:** 17 december 2026, avond. **Voorstel van Claude**, op basis van de keuzes van Losseny hieronder; de volgorde en het starten zijn nog niet per taak bevestigd.

**Waarom dit bestand bestaat:** één lijst van alles wat Losseny moet doen, met wat er eerst nodig is. Losseny, 17 december 2026: *"laten we dit in prios opzetten en dan
een skill voor maken"*. Bijhouden met de skill `prioriteiten`. De dagplanning staat in de weekplanning, niet hier.

## Afspraken

- **Neryx gaat voor** (Losseny, 17 december 2026: *"neryx taken hebben sws prio"*). Ander werk komt er alleen tussen met een harde termijn of als iemand erop wacht (invulling Claude).
- **PRIO 1** Neryx · **PRIO 2** heeft een datum, moet ertussendoor · **PRIO 3** overig.
- **Bakken** (Losseny wilde algemene labels): **Beheer** (draaiend en veilig houden), **Klanten** (bij of voor een klant), **Ontwikkeling** (bouwen of verbeteren),
  **Onderzoek** (eerst uitzoeken), **Organisatie** (alles eromheen).
- **Eerst nodig** = wat klaar moet zijn voordat de taak kan beginnen (Losseny: *"een kolom dependencies"*). "nr" verwijst naar deze lijst.
- **Start:** ja · nee · nakijken (niet bekend).

Bronnen: portaal (`mijn_werk`, `project_taken`, `werk_lezen`), de code van Neryx, de planning van week 51 en de mail tot 17 december 2026, 21:13.

## PRIO 1: Neryx

### Beheer

| Nr | Taak | Wanneer | Eerst nodig | Start |
|---|---|---|---|---|
| 1 | **PRO-1405** Schijf van de database loopt vol: groei meten, ruimte maken, voorstel voor een vaste plek aan Dennie | urgent | Niets. Het terugzetten testen kan pas na nr 4 | ja |
| 2 | **PRO-1302** VPN: is Amine nog beheerder? Losseny toevoegen, dan Amine eruit | 18 dec 2026 | Niets. Volgorde: eerst Losseny, dan Amine | ja |
| 3 | ~~**Cloudflare** uitnodiging accepteren~~ **klaar** (gezegd door Losseny, 18 dec 2026) | 19 dec 2026, 15:26 | Niets | klaar |
| 4 | **PRO-1456** Nachtelijke back-up opzetten, terugzetten testen, Dennie melden. **Bijna klaar 20 dec 2026:** nachtruns, terugzetten uit R2 en meldingen klaar; Dennie nog melden ([verslag](../development/neryx/2026-12-18-back-up-naar-r2-inrichten.md)) | 18 dec 2026 (besluit Losseny: hoogste prio) | Bevestigen dat de testmails bij support@ binnenkwamen | ja |
| 4b | **PRO-1514** R2-token en herstelsleutel van de Neryx-back-up in de kluis | | De keuze van de kluis (Dennie) | nee |
| 5 | **PRO-1457** Houdt een uitgeschakelde gebruiker toegang? Kan een klant een herstart klaarzetten? | | Testopstelling met een klantaccount | nakijken |
| 6 | **DZT-30** Controle op toegang per klant en de database, 2 kritieke punten | | Eerst nakijken wat al is opgelost; de toegangscontrole is in de code intussen gebouwd | ja |

### Klanten

| Nr | Taak | Wanneer | Eerst nodig | Start |
|---|---|---|---|---|
| 7 | **SER-864** Henz: opnames die steeds starten en stoppen | was 8 dec 2026 | Toegang tot Henz. Alleen kijken, niets wijzigen | ja |
| 8 | **PRO-1296** Harlem: Neryx-data herstellen; geen data sinds 8 november | was 27 nov 2026 | nr 2. Geen contract: afstemmen met Dennie | nee |
| 9 | **SER-920** KNHS: Neryx installeren, met Jona en Mahir | | Documentatie lezen, toegang tot het systeem, datum met Jona en Mahir | ja |
| 10 | **PRO-1511** Sea Huntress: Neryx op de nieuwe Smart Client | | Toegang op afstand en een moment met de boot | nakijken |
| 11 | **PRO-1303** Agent 0.7.1 op alle locaties | | Niets gevonden; 0.7.1 is al gebouwd en ondertekend | ja |
| 12 | **PRO-1304** `bd-cctv-client` naar onze eigen VPN | | nr 2 | nee |
| 13 | **PRO-1305** Henz: cameratelling klopt niet (117 gemeld, 111 echt) | | De oplossing staat al op branch `fix-archived-camera-count` (26 november): nakijken en samenvoegen. Daar staat 103 actief | ja |
| 14 | **PRO-1262** HVC: Guardian installeren | 7 jan 2027 | Tender winnen (6 januari) en akkoord van HVC-IT | nee |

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

### Klanten

| Nr | Taak | Wanneer | Eerst nodig | Start |
|---|---|---|---|---|
| 29 | ~~**Dennie antwoorden**: Mahir als update master~~ **klaar**, verstuurd 18 dec 2026. De vraag over de Sea Huntress niet gesteld (besluit Losseny) | 18 dec 2026 | Niets | klaar |
| 30 | **Louis Vuitton en Chanel**: een dag in januari, doorgeven aan Jona | voor januari 2027 | Agenda van Jona en Mahir; niet op 8 januari | ja |
| 31 | **PRO-1275** HVC: kwaliteitshandboek en de stukken 10 tot en met 12 van Edwin | 6 jan 2027 | De concepten in Drive | ja |
| 32 | **PRO-1276** HVC: informatiebeveiligingsbeleid | 6 jan 2027 | Het concept in Drive | ja |

### Organisatie

| Nr | Taak | Wanneer | Eerst nodig | Start |
|---|---|---|---|---|
| 33 | **WBSO**: is de aanvraag ingediend? Anders Thomas bellen | 18 dec 2026 | Bericht van Thomas | ja |
| 34 | **PRO-1368** Bezoek van school voor de stage van Jakub plannen | 18 dec 2026 | Datum van Rick Mussche (Nova College) | ja |
| 35 | **Uitnodiging** voor 8 januari accepteren | 18 dec 2026 | Niets | ja |
| 36 | **WBSO-urenadministratie** klaar | voor 1 jan 2027 | Kiezen waar de uren en het bewijs komen | ja |
| 37 | **Strategiesessie** voorbereiden, met Claude | 8 jan 2027 | Agenda van Dennie volgt; de top 3 kan al | ja |
| 38 | **Supportweek** | week van 28 dec 2026 | Wil je ruilen, dan eerst met Mahir of Jona afspreken | nee |

## PRIO 3: overig

### Beheer

| Nr | Taak | Wanneer | Eerst nodig | Start |
|---|---|---|---|---|
| 39 | **SER-907** RustDesk: werkwijze maken en testen | | Een testsysteem | ja |
| 40 | **UniFi**: uitnodiging DZT Router accepteren | | Niets | ja |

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

### Onderzoek

| Nr | Taak | Wanneer | Eerst nodig | Start |
|---|---|---|---|---|
| 52 | **Keeper**: prijs van Secrets Manager opvragen | | Antwoord van Dennie op de mail van 17 december | nee |

### Organisatie

| Nr | Taak | Wanneer | Eerst nodig | Start |
|---|---|---|---|---|
| 53 | **Milestone-trainingen**: opmerkingen aan Dennie | stond voor week 51 | De opzet van Dennie lezen | ja |
| 54 | **Concept over TeamViewer** van 15 december versturen of weggooien | | Nalezen of het nog klopt | ja |
| 55 | **Coach**: ja of nee, en hoe | | Niets | ja |
| 56 | **PRO-1486** Oude klantdocumentatie naar de nieuwe Drive-mappen | | Niets gevonden | ja |
| 57 | **PRO-1277** HVC: security-training | 31 mrt 2027 | Tender winnen | nee |

## Wacht op een ander

| Nr | Taak | Op wie | Waarop |
|---|---|---|---|
| 58 | **PRO-1510** BACnet-patch bij Tata Steel | Tata, via Edwin | Upgrade van Milestone bij Tata |
| | Kluis, 4G-router bij Evos, GitHub Team | Dennie | Antwoord op de mails van 17 december 2026 |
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
