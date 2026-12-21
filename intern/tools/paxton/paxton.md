# Tool: Paxton (Net2, Net2 Entry)

**Stand:** 11 december 2026. **Opgesteld door:** Claude, op verzoek van Losseny (11 december 2026: *"maak in intern een
folder genaamd tools en dan paxton. en dan alles gerelateerd aan paxton zet je daar"*).

**Waarom dit bestand bestaat:** Paxton Net2 komt bij meer klanten van DZT terug (MY Sherpa, Harlem Building, de
Suprema-koppeling van Dennie). Wat we van Paxton zelf weten (training, support, documentatie) staat hier op één plek. Het
klantwerk blijft in de map van de klant; daar staat een link hierheen.

**Wat hier hoort** (indeling door Claude, 11 december 2026, nog niet bevestigd door Losseny): alles wat **van Paxton komt**
of over Paxton **in het algemeen** gaat, zoals mail met Paxton-support of -training, documentatie van Paxton, de antwoorden
van de trainer en kennisdeling over Net2. **Wat niet hier hoort:** het werk bij een klant (tickets, runbooks, berichten aan
de boot, mails van Dennie over een klus). Dat blijft bij de klant, bijvoorbeeld
[../../../klanten/my-sherpa/my-sherpa.md](../../../klanten/my-sherpa/my-sherpa.md).

## 1. Wat we weten

| Onderwerp | Wat | Bron | Zekerheid |
|---|---|---|---|
| Updatepad vanaf 6.00 | Van v5.01.2102 tot v6.05.1033 eerst naar een versie tussen 6.06.11130 en 6.07.13622 (SR3), daarna naar een nieuwere versie ("depending on OS compatibility"). Vanaf 6.09 rechtstreeks naar v7 (trainer, "uit mijn hoofd") | Paxton-support, 11 december 2026 ([mail](mail/2026-12-10-updatepad-net2-vraag-en-antwoord-support.md)); trainer, 10 december 2026 ([bron](bronnen/2026-12-10-paxton-training-antwoorden-trainer.md)) | [gecontroleerd] voor het eerste deel (officieel antwoord); het tweede deel alleen de trainer |
| **SDK stopt in v7** | "Vanaf Net2 versie 7 vervalt de mogelijkheid tot de SDK als functionaliteit. Integraties die nog functioneren op basis van de SDK zullen niet meer functioneren in combinatie met Net2 versie 7." De SDK werkt tot 6.9. Alternatief: de integrator vragen naar een WebAPI-versie | Paxton-support, 11 december 2026 | [gecontroleerd] (officieel antwoord). Let op: Dennie noemt in zijn kennisdeling een "OEM SDK" bij v7 ([mail](mail/2026-12-11-kennis-net2-api-autogen-token-exports-dennie.md)); hoe dat zich verhoudt: [onbekend], zie het artikel "Net2 v7 Local API en OEM SDK" in de kennisbank (Ongetest) |
| Net2 Lite | Blijft gratis in v7 | Paxton-support, 11 december 2026 | [gecontroleerd] |
| Windows 11 | Zie het compatibiliteitsschema van Paxton (https://www.paxton-access.com/nl/technische-support/software-compatibiliteit/). Net2 6.00 installeert niet op Windows 11 24H2 (SQL Server 2012 heeft PowerShell 2.0 nodig) | Paxton-support, 11 december 2026; eigen test bij de Sherpa, 9 december 2026 ([dossier](../../../klanten/my-sherpa/my-sherpa.md), Zijstap C1) | **6.09 werkt op Windows 11** (Paxton-support, 11 december 2026, 11:33) |
| Firmware van de controllers | Na een update krijgen alle controllers nieuwe firmware; alleen updaten als alle controllers stabiel online zijn. Terug naar oude firmware kan in stappen, "niet wenselijk". Een mislukte update kan "halve firmware" geven; dan vaak een hardware-reset van de Net2 Plus | Paxton-support, 11 december 2026; stappenplan van Paxton ([bron](bronnen/2026-12-10-paxton-software-updates-pagina-en-stappenplan.md)) | [gecontroleerd] |
| Stappenplan voor een update | Create copy, controllers uitvinken in de Configuration Utility, installateursmode aan, updaten, dan controllers één voor één weer aan | [stappenplan van Paxton](bronnen/2026-12-10-paxton-software-updates-pagina-en-stappenplan.md) (PDF uit 2021) | [gecontroleerd] in de PDF; de pagina is mogelijk verouderd |
| Net2 Entry: updatepad | Elke stap verplicht: 2.14 tot 2.19, 2.21, 3.0 SR5, 3.1 SR1, de nieuwste. Bij "de nieuwste Net2 versies" minimaal Entry-firmware 3.0 SR4. Risico op defecte apparatuur; liefst lokaal, met een unmanaged switch direct aan de componenten | Paxton-support, 11 december 2026 | [gecontroleerd]. **De eis van 3.0 SR4 geldt ook voor 6.09** (Paxton-support, 11 december 2026, 11:33). Firmware aflezen op het toestel: buitenpost, twee keer sterretje, installateurscode, belknop, dan Info; toestellen kunnen verschillende versies hebben |
| Net2 Entry: engineer code kwijt | Verborgen zwart knopje achter op een buitenpost, onder spanning indrukken; dan op het scherm een nieuwe installateurscode kiezen voor het hele Entry-systeem | Paxton-support, 11 december 2026 | [gecontroleerd] (officieel antwoord); niet getest |
| Verhuizen naar een andere pc | Officiële procedure APN-1071 en verwante notities (APN-1006, APN-1070, APN-1149, APN-1166, APN-1185) | uitgewerkt in [../../../klanten/my-sherpa/net2/antwoorden-van-paxton.md](../../../klanten/my-sherpa/net2/antwoorden-van-paxton.md) §2f (niet gekopieerd) | zie daar |
| Kennisbank DZT | Nieuwe artikelen van Dennie (11 december 2026, alle **Ongetest**): Net2 v7 Local API en OEM SDK; Suprema Paxton Integration 2.x (AutoGen Token, sync); vingerafdruk toevoegen vanaf een beheerlaptop; exporteren en vergelijken. Bijgewerkt: Suprema Paxton Integration 2.x in gebruik nemen; deuren in bulk hernoemen (DZT-Net2DeviceRename, geverifieerd) | [mail van Dennie](mail/2026-12-11-kennis-net2-api-autogen-token-exports-dennie.md) | De artikelen zelf zijn niet gelezen door Claude |

## 2. Contact en training

- **Paxton Benelux Support:** support@paxton-benelux.com, telefoon NL +31 (0)76 3333 999. Kantoor vanaf 08:30 op werkdagen
  (automatisch antwoord, 10 december 2026). Losseny had op 11 december 2026 contact met Jordi Snijders (Technical and Sales
  Support Benelux).
- **Training Net2 Lite:** gevolgd door Losseny en Jona op 10 december 2026 in Breda. Losseny is sindsdien "officieel
  geregistreerd Paxton Net2|Lite-installateur" ([mail](mail/2026-12-11-training-voltooid-net2-lite.md)). Of Jona dezelfde
  mail kreeg: [onbekend]. Vervolg dat Paxton aanbiedt: de gratis Net2 Pro Training (paxton.info/5074). Inschrijven: nog
  niet besproken.
- **De slides van de training:** paxton.info/3559 (niet opgehaald).

## 3. Waar Paxton bij klanten speelt

| Klant | Wat | Waar |
|---|---|---|
| MY Sherpa | Net2 6.00 Lite met CrewBoard (IntoAccess, via de OEM Client Library) en Net2 Entry; update en verhuizing naar een nieuwe NUC | [../../../klanten/my-sherpa/my-sherpa.md](../../../klanten/my-sherpa/my-sherpa.md) |
| Harlem Building | De deuren zitten in Paxton Net2 (keyfobs aanmelden; het alarmpaneel is een apart systeem, Vanderbilt SPC) | [../../../klanten/harlem/harlem.md](../../../klanten/harlem/harlem.md); mails in `../../../harlem/mail/` (30 november tot en met 2 december 2026) |
| Suprema-koppeling (klant [onbekend]) | Suprema Paxton Integration 2.x met BioStar; werk van Dennie | [mail van Dennie](mail/2026-12-11-kennis-net2-api-autogen-token-exports-dennie.md) |

## 3a. In de kennisbank van het portaal (15 december 2026)

Op verzoek van Losseny (*"nu moeten we alle kennis hier sturen naar het portaal"*; scope: Paxton en de Sherpa; artikelen van
Dennie aanvullen; alles als getest, besluit Losseny). Status van alle zeven: **Geverifieerd (DZT)**.

| Artikel | Wat | Link |
|---|---|---|
| Paxton Entry-panelen bijwerken naar de nieuwste firmware, op afstand vanaf de Net2-server | nieuw (uit de werkinstructie Entry) | [portaal](https://portal.dztechnologies.dev/kennis/981639a19f518811426adac435ce7798) |
| Net2 6.0x installeert niet op Windows 11 24H2 (SQL Server 2012 heeft PowerShell 2.0 nodig) | nieuw | [portaal](https://portal.dztechnologies.dev/kennis/accc85fa65f6c8eb88748c103ea64692) |
| Paxton Entry-paneel belt wel maar ontgrendelt de deur niet na Net2 v7 (firmware onder 3.0 SR4) | nieuw | [portaal](https://portal.dztechnologies.dev/kennis/644008c2b0e058488c3c12ac93e03b6c) |
| Paxton Net2-server verhuizen naar nieuwe hardware | aangevuld (artikel van Dennie) | [portaal](https://portal.dztechnologies.dev/kennis/c4447fa5a31f16aa900a132e5a8fb6fd) |
| Paxton Net2 upgraden naar v7: checklist en valkuilen | aangevuld (artikel van Dennie) | [portaal](https://portal.dztechnologies.dev/kennis/ac71efe6e78408e10dcf073a824b7a72) |
| Net2 Create copy stopt SQL en de Net2-services | aangevuld (artikel van Dennie) | [portaal](https://portal.dztechnologies.dev/kennis/8a6f99624ad0fd23229cba9483deccd7) |
| Net2 en BioStar exporteren en vergelijken (DZT-scripts) | aangevuld (artikel van Dennie) | [portaal](https://portal.dztechnologies.dev/kennis/70787679beee7451b24b991ea9b98c37) |

**Na te kijken** (Claude, 15 december 2026): in "Paxton Net2 upgraden naar v7" staat na het verwerken: *"Alle ACU's kunnen kort
PSU fault tonen. In het veld trok dat vanzelf weg na het opnieuw verbinden."* Dat is niet door ons aangeleverd en op de Sherpa
niet gezien; of het al in de tekst van Dennie stond: [onbekend].

## 4. Bronnen in deze map

| Bestand | Wat |
|---|---|
| [werkinstructie-net2-bijwerken-en-verhuizen.md](werkinstructie-net2-bijwerken-en-verhuizen.md) | **Werkinstructie** (versie 1, 15 december 2026): Net2 bijwerken van 6.00 naar v7 en v7 verhuizen naar een nieuwe server, op afstand; getest op de MY Sherpa (14 en 15 december 2026) |
| [werkinstructie-entry-firmware-bijwerken.md](werkinstructie-entry-firmware-bijwerken.md) | **Werkinstructie** (versie 1, 11 december 2026): Entry-panelen bijwerken van 2.18 tot de nieuwste, op afstand vanaf de Net2-server; getest op de MY Sherpa |
| [mail/2026-12-02-bevestiging-paxton-training-net2-lite.md](mail/2026-12-02-bevestiging-paxton-training-net2-lite.md) | Bevestiging van de inschrijving voor de training (verplaatst uit `intern/mail/`, 11 december 2026) |
| [mail/2026-12-09-herinnering-training-net2-lite.md](mail/2026-12-09-herinnering-training-net2-lite.md) | Herinnering voor de training |
| [mail/2026-12-10-updatepad-net2-vraag-en-antwoord-support.md](mail/2026-12-10-updatepad-net2-vraag-en-antwoord-support.md) | De zeven vragen aan Paxton-support en het antwoord (updatepad, SDK, Entry) |
| [mail/2026-12-11-training-voltooid-net2-lite.md](mail/2026-12-11-training-voltooid-net2-lite.md) | Training voltooid, geregistreerd installateur |
| [mail/2026-12-11-kennis-net2-api-autogen-token-exports-dennie.md](mail/2026-12-11-kennis-net2-api-autogen-token-exports-dennie.md) | Kennisdeling van Dennie over Net2 v7, de Local API en Suprema |
| [bronnen/2026-12-10-paxton-training-antwoorden-trainer.md](bronnen/2026-12-10-paxton-training-antwoorden-trainer.md) | Transcriptie van de vragen aan de trainer (verplaatst uit `klanten/my-sherpa/bronnen/`, 11 december 2026) |
| [bronnen/2026-12-10-paxton-software-updates-pagina-en-stappenplan.md](bronnen/2026-12-10-paxton-software-updates-pagina-en-stappenplan.md) | Supportpagina en stappenplan voor updates (verplaatst uit `klanten/my-sherpa/bronnen/`, 11 december 2026) |
| [bronnen/2026-12-10-paxton-stappenplan-net2-en-paxton10-updaten.pdf](bronnen/2026-12-10-paxton-stappenplan-net2-en-paxton10-updaten.pdf) | De PDF van het stappenplan (verplaatst uit `klanten/my-sherpa/bronnen/`, 11 december 2026) |

## 5. Open vragen

| # | Vraag | Aan wie |
|---|---|---|
| ~~PX-7~~ | **Beantwoord** 11 december 2026, 16:42: op dezelfde server de huidige utility verwijderen en 2.19 opnieuw installeren; of vanaf een andere pc in hetzelfde VLAN (maar maar één pc tegelijk ingelogd); een oude utility ziet alle panelen: alleen het juiste aanvinken, **nooit downgraden** (kan een paneel kapotmaken); Entry werkt met IPv6, voor SIP of de app moet IPv4 aan; nooit twee toestellen met hetzelfde IPv4-adres. Oorspronkelijke vraag: Hoe werk je een tweede Entry-paneel bij vanaf 2.18 als op de server al een nieuwere utility staat: oudere utility opnieuw installeren, of vanaf een andere pc in hetzelfde VLAN? Wat doet een oude utility met een paneel op een nieuwere versie? | Paxton-support |
| ~~PX-5~~ | **Beantwoord** 11 december 2026, 12:06: geen eenduidig antwoord; hangt af van of het toestel nog bereikbaar is voor een tweede poging. Entry updaten en configureren altijd lokaal (in hetzelfde VLAN, via IPv6). Factory reset = fabrieksinstellingen. Oorspronkelijke vraag: wat gebeurt er als een firmware-update van Entry mislukt? | Paxton-support |
| ~~PX-6~~ | **Beantwoord** 11 december 2026, 13:19: vanaf de server via TeamViewer telt als lokaal (als de server in hetzelfde VLAN zit); per stap de utility van die versie installeren en alle toestellen bijwerken; firmware aflezen in de utility alleen in de nieuwste versies; installateurscode altijd nodig om in te loggen; zowel buiten- als binnenposten bijwerken. Oorspronkelijke vraag: Telt de update vanaf de Net2-server via TeamViewer als lokaal? Met welk programma stuur je de firmware, en kan Entry Configuration Utility 2.18 de nieuwere firmware versturen? Toont de utility de firmware per toestel? Buitenposten en monitoren, of alleen buitenposten? | Paxton-support |
| ~~PX-1~~ | **Beantwoord** 11 december 2026, 11:33: 6.09 werkt op Windows 11. Oorspronkelijke vraag: Op welke Net2-versies draait Windows 11 24H2? Belangrijk voor 6.09 op de nieuwe NUC van de Sherpa. Nagekeken door Claude op 11 december 2026: de Nederlandse compatibiliteitspagina noemt 6.09 niet en spreekt zichzelf tegen (tabel: v7 alleen Windows 10; tekst: "de huidige versie" ook Windows 11); de Engelse pagina noemt Windows 11 23H2 en 25H2 zonder Net2-versie, 24H2 niet. *Waarschijnlijk* wel, omdat Net2 vanaf 6.7 SR4 SQL 2022 gebruikt (de oorzaak van de mislukte installatie van 6.00 was SQL 2012) | gevraagd aan Paxton-support, 11 december 2026, 10:50 |
| ~~PX-2~~ | **Beantwoord** 11 december 2026, 11:33: ja, ook voor 6.09. Oorspronkelijke vraag: Geldt de eis "Entry minimaal 3.0 SR4" ook voor Net2 6.09, of alleen voor v7? | gevraagd aan Paxton-support, 11 december 2026, 10:50 (antwoord gevraagd vóór 12:00) |
| PX-8 | Wordt Net2 v7 (7.00.16916) ondersteund op Windows 11 Pro 24H2 (build 26100)? De Nederlandse compatibiliteitspagina vinkt bij v7 alleen Windows 10 aan, maar noemt Windows 11 in de tekst; de Engelse pagina noemt 22H2, 23H2 en 25H2, niet 24H2. Nodig voor de verhuizing bij de Sherpa ([../../../klanten/my-sherpa/net2/plan-verhuizing-nieuwe-nuc.md](../../../klanten/my-sherpa/net2/plan-verhuizing-nieuwe-nuc.md) §2t, MV-1) | ~~Paxton-support~~ **Vervallen:** v7 installeerde op 14 december 2026 zonder problemen op Windows 11 Pro 24H2 bij de Sherpa (Losseny) |
| PX-3 | Hoe verhoudt de "OEM SDK" in het artikel van Dennie over v7 zich tot "de SDK vervalt vanaf v7" van Paxton-support? | het artikel lezen; anders Dennie |
| PX-4 | De Net2 Pro Training volgen? | Losseny, eventueel met Dennie |

## Logboek

- **11 december 2026** (besluit Losseny: map `intern/tools/paxton/`; Claude schreef): dit bestand aangemaakt; de mail met
  Paxton-support, de herinnering, "training voltooid" en de kennisdeling van Dennie vastgelegd; de bevestiging van de
  training, de antwoorden van de trainer en het stappenplan (md en PDF) hierheen verplaatst met `git mv`, links in
  `klanten/my-sherpa/my-sherpa.md` en `mail-overzicht-2026-12-04.md` aangepast.
- **11 december 2026** (Claude): de compatibiliteitspagina's nagekeken voor PX-1 (geen uitsluitsel); vervolgvragen aan Paxton-support verstuurd (10:50), zie de [mail](mail/2026-12-10-updatepad-net2-vraag-en-antwoord-support.md) §3.
- **11 december 2026** (antwoord Paxton 11:33, vraag Losseny 11:50): PX-1 en PX-2 beantwoord (6.09 werkt op Windows 11; Entry-eis geldt ook voor 6.09); de SDK werkt met 6.09, in v7 alleen een Web API; PX-5 gevraagd.
- **11 december 2026** (Paxton 12:06, Losseny 12:21): PX-5 beantwoord (Entry altijd lokaal, via IPv6; factory reset wist instellingen); PX-6 gevraagd.
- **11 december 2026** (Paxton 13:19): PX-6 beantwoord. Entry: per stap de utility van die versie installeren; installateurscode altijd nodig; binnen- en buitenposten.
- **11 december 2026** (Losseny 16:19): PX-7 gevraagd (het reservepaneel van de Sherpa). Ervaring: de melding "Completed" van 3.0 SR5 naar 3.1 SR1 kwam pas later binnen; eerst leek de update mislukt.
- **11 december 2026** (Paxton 16:42): PX-7 beantwoord; nooit downgraden; één pc tegelijk ingelogd in de Entry-software.
- **11 december 2026** (Losseny: "schrijf de werkinstructie"): werkinstructie voor het bijwerken van Entry, versie 1.
- **15 december 2026** (Losseny: "werkinstructie voor Net2"): werkinstructie Net2 bijwerken en verhuizen, versie 1.
- **15 december 2026** (Losseny vroeg; Claude schreef): drie nieuwe artikelen in de kennisbank en vier artikelen van Dennie aangevuld (§3a).
- **21 december 2026** (Losseny vroeg; Claude deed het): de zeven kennisartikelen van §3a als projecttaak in het portaal, PRO-1535 tot en met PRO-1541, op klaar. Zie [taken-in-portaal-2026-12-21.md](../../../planning/2026/december/taken-in-portaal-2026-12-21.md).
