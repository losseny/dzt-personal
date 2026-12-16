# Werkinstructie: Paxton Net2 bijwerken naar v7 en verhuizen naar een nieuwe server, op afstand

**Stand:** 15 december 2026, versie 1. **Opgesteld door:** Claude, op verzoek van Losseny ("morgen beginnen met de
werkinstructie voor Net2"; "de focus is dat dit reproduceerbaar moet zijn"). **Getest:** één keer, op de MY Sherpa:
deel A op 14 december 2026 (Net2 Lite 6.00.7619 naar 7.00.16916 op Windows 10 Pro 22H2, 2 TCP/IP-controllers Net2 plus,
2 deuren), deel B op 15 december 2026 (naar een nieuwe server met Windows 11 Pro 24H2). Alles op afstand via TeamViewer,
met iemand aan boord voor de tests. Wat niet getest is, staat erbij.

**Waarom dit bestand bestaat:** zodat een collega die er niet bij was dezelfde update en verhuizing kan doen, met dezelfde
stappen, controles en valkuilen. Het verloop op de Sherpa staat in het dossier
([../../../klanten/my-sherpa/net2/plan-update-naar-v7.md](../../../klanten/my-sherpa/net2/plan-update-naar-v7.md), §2s en §2t) en in de bronnen:
[fase C, 14 december](../../../klanten/my-sherpa/bronnen/2026-12-14-fase-c-net2.md),
[overstap, 15 december](../../../klanten/my-sherpa/bronnen/2026-12-15-overstap-nieuwe-nuc.md).

**Twee delen:**
- **A. Bijwerken** op de bestaande server, van een oude versie naar v7.
- **B. Verhuizen** van v7 naar een nieuwe server (bijvoorbeeld omdat de oude Windows-pc vervangen wordt).

Waarom eerst A en dan B: Net2 6.00 installeert niet op Windows 11 24H2 (de installer van SQL Server 2012 heeft PowerShell 2.0
nodig, die er niet meer is; Sherpa, 9 december 2026). Een kopie gaat alleen naar **dezelfde versie** (Paxton APN-1071). De
trainer van Paxton (10 december 2026): eerst op de oude pc naar v7, daarna verhuizen.

---

## 1. Wat je vooraf moet weten en hebben

| # | Wat | Hoe nagaan of regelen | Bron |
|---|---|---|---|
| V1 | **De huidige versie en soort** (Lite of Pro) | Net2 Access Control > Help > About | Sherpa |
| V2 | **Het updatepad** | Zie §2 | Paxton-support |
| V3 | **Entry-toestellen op minimaal 3.0 SR4** (als er Entry is) | Eerst Entry bijwerken: [werkinstructie-entry-firmware-bijwerken.md](werkinstructie-entry-firmware-bijwerken.md). De installer van 6.07 en v7 vraagt het ook (Install Checklist) | Paxton-support, 11 december 2026 |
| V4 | **Het wachtwoord van de operator "System engineer"** | Nodig voor de Configuration Utility en de installer van v7. In de kluis | Sherpa |
| V5 | **Koppelingen die via de SDK lopen** | v7 heeft geen SDK of OEM Client Library meer, alleen een Web API (Paxton). Nakijken welke software met Net2 praat (diensten, programma's). Op de Sherpa: CrewBoard (IntoAccess), niet in gebruik, uitgeschakeld | Paxton-support; Sherpa |
| V6 | **Iemand ter plaatse** bij de deuren | Voor de tests en bij problemen. Op de Sherpa: de CTO, later de chief engineer | Sherpa |
| V7 | **Wanneer het systeem op scherp gaat** (bij een koppeling met een alarm, zoals een Crestron) | Tussen het loskoppelen en weer koppelen van de controllers werken de Triggers and Actions niet. Klaar zijn vóór dat moment | Sherpa (arm-en om 18:00 aan boord) |
| V8 | **Een plek buiten de locatie voor de kopieën** | Op de Sherpa: de kantoor-pc, via de bestandsoverdracht van TeamViewer. Vooraf testen met een klein bestand | Sherpa (K8) |
| V9 | **Toegang op afstand die een herstart overleeft** | TeamViewer (werkt op ID, niet op IP). Bij een herstart even opnieuw verbinden | Sherpa |

---

## 2. Het pad

| Van | Naar | Bron |
|---|---|---|
| 5.01.2102 tot en met 6.05.1033 (dus ook 6.00) | eerst een versie tussen **6.06.11130 en 6.07.13622 (SR3)**, dan verder | Paxton-support |
| 6.06 of 6.07 | v7 (op de Sherpa: 6.07.13622 rechtstreeks naar 7.00.16916, gelukt) | Sherpa, 14 december 2026 |
| 6.09 | v7 rechtstreeks | de trainer ("uit mijn hoofd") |

v7 gebruikt **SQL Server 2022 Express** ("Het is niet mogelijk om een andere versie van SQL te gebruiken", compatibiliteitspagina
Paxton). v7 draaide op de Sherpa op Windows 10 Pro 22H2 en op Windows 11 Pro 24H2; de compatibiliteitspagina van Paxton is
daar niet eenduidig over (nagekeken 14 december 2026).

---

## 3. Bestanden

| Bestand | Waar | Controle |
|---|---|---|
| Net2 6.07.13622.4566 (`Setup.exe`, met submap Redist) | download via Paxton-support (links in hun mail, niet hier) | SHA1-checksums van Paxton; Authenticode Valid |
| Net2 7.00.16916.3243 (`Net2Setup.exe`) | idem | Authenticode Valid |
| Scripts `DZT-Net2Migrate-v1.0.ps1` en `DZT-Net2UserExport-v1.1.ps1` | GitHub, repo milestone-toolkit, map engines/Access Control (Dennie) | |

Handtekening nakijken op de server (PowerShell):

```powershell
Get-AuthenticodeSignature '<pad>\Net2Setup.exe' | Format-List Status,SignerCertificate
```

Status moet **Valid** zijn, met Paxton als ondertekenaar.

---

## 4. Vastleggen vóór je iets verandert (deel A, op de bestaande server)

| Stap | Wat | Waarom |
|---|---|---|
| K1 | **Alle tabbladen van de Net2 Server Configuration Utility** fotograferen (in het Startmenu soms "Net2 Configuration Utility"; inloggen als System engineer). Op 6.00: General, Database, Wiegand, TCP/IP Nodes, Net2Air Bridges, HTML Reports, Email, SMS, Diagnostics, Printer Options. Bij **TCP/IP Nodes** elke node aanklikken en van elke node de subtabbladen Configuration, IP Address Configuration en Advanced | Deze instellingen gaan niet mee in een kopie (runbook Dennie) |
| K2 | **Triggers and Actions:** de lijst fotograferen; daarna elke regel openen en **elke pagina** van de wizard fotograferen; bij de relaispagina de lijst **helemaal naar beneden scrollen** (anders mis je de actie) | Geen export mogelijk (de trainer); bij een probleem moet je ze kunnen nabouwen |
| K3 | **Deuren:** per deur de instellingen (open-tijd, lezers) en of ze online zijn (groen vinkje) | Vergelijken na de update |
| K4 | **Nulmeting:** `DZT-Net2Migrate-v1.0.ps1 -Phase Inventory -Label VOOR` en `DZT-Net2UserExport-v1.1.ps1 -AsSystem -OutFolder <eigen map>` (zie §7) | Met cijfers kunnen aantonen dat er niets verloren gaat |
| K5 | **Diensten** in `services.msc`: SQL Server (NET2), Net2 Service, Net2 Client Service, andere Net2-diensten (bijvoorbeeld CrewBoard) | Op de Sherpa stond SQL op Handmatig |

Foto's mag je met de telefoon maken; let op dat er geen wachtwoord, code of TeamViewer-ID in beeld staat.

---

## 5. Deel A: bijwerken naar v7 op de bestaande server

| Stap | Wat je doet | Klaar als | Ervaring op de Sherpa |
|---|---|---|---|
| A1 | Koppelingen die niet meer werken onder v7 **uitschakelen** (dienst stoppen, opstarttype Uitgeschakeld), na een kopie van hun map | de dienst staat op Disabled | CrewBoard: map gekopieerd naar `C:\DZT\`, dienst uitgeschakeld |
| A2 | Configuration Utility > Database > **Create copy**; daarna nakijken dat SQL, Net2 Service en Net2 Client Service weer draaien (bij een andere klant kwamen ze niet vanzelf terug, Dennie); de kopie naar buiten de locatie, even groot | de kopie staat buiten de locatie | 46,17 MB |
| A3 | Iemand ter plaatse inlichten: tot A7 werken de Triggers and Actions (bijvoorbeeld arm/disarm, brandalarmregels) niet, de deuren wel met tag of code. Deuren die "open gehouden" worden, blijven *waarschijnlijk* open | akkoord van iemand ter plaatse | de deuren stonden vrij open (disarm in de ochtend) en bleven open |
| A4 | Net2 Access Control > Doors: alle deuren online (groen). Configuration Utility > General: **Enable commissioning mode** aan. TCP/IP Nodes: **alle nodes uitvinken**, Apply, de vraag om de server te herstarten met **Yes** | in de client alle deuren rood kruis | na de herstart toonde de Firmware-kolom "Update pending" bij beide nodes; *waarschijnlijk* omdat er geen verbinding is |
| A5 | Alle Net2-programma's sluiten; `Setup.exe` van **6.07.13622** als administrator; Install Checklist (firmware, Entry 3.0 SR4) aanvinken | Help > About: 6.7.13622.4566; gebruikers, deuren, Triggers and Actions compleet; nodes nog uit | zonder problemen |
| A6 | `Net2Setup.exe` van **v7** als administrator; Install Checklist; inloggen als System engineer als erom gevraagd wordt; SQL 2022 wordt geïnstalleerd: **niet onderbreken**; herstarts toestaan | Help > About: 7.0.16916.3243; gebruikers, deuren, Triggers and Actions compleet; nodes nog uit | na de herstart vroeg Windows om **Net2CrewBoardMgr.exe** (Publisher Unknown) beheerdersrechten te geven: **No**. In de boom van de client ontbraken eerst IO Boards, Triggers and Actions en Cameras; na even wachten of uitklappen stonden ze er |
| A7 | **Met iemand ter plaatse:** de nodes weer aanvinken, Apply, herstart. De controllers krijgen nieuwe firmware; **niet onderbreken**; tijdens de update reageert de deur niet op een tag (Paxton) | alle deuren groen; Firmware "Up to date" | beide tegelijk aangevinkt; firmware 6.01 |
| A8 | **Testen ter plaatse:** arm-en en disarm-en (Triggers and Actions), een tag op elke deur, de exitknoppen; events komen binnen | alles werkt | arm/disarm met knop en Crestron-scherm, tags: werkt |
| A9 | SQL Server (NET2) op **Automatisch** (stond op Handmatig); Net2 Service en Net2 Client Service op Automatisch | na een herstart start alles vanzelf | |
| A10 | Nieuwe **Create copy** van v7 (andere naam, anders overschrijft hij de vorige), naar buiten de locatie | | |
| A11 | **Nameting** met label `NA-V7` (§7) en vergelijken met de nulmeting | gelijke aantallen | 44 gebruikers, 42 kaarten, 2 ACU's: gelijk |

---

## 6. Deel B: v7 verhuizen naar een nieuwe server

**Regel:** er mag **nooit** een moment zijn waarop twee Net2-servers met dezelfde controllers praten (runbook Dennie,
Paxton). De nieuwe server krijgt het IP-adres van de oude, zodat alles wat naar de server wijst, blijft werken.

### B0. Voorbereiden (de oude server blijft de deuren regelen)

| Stap | Wat je doet | Klaar als | Ervaring op de Sherpa |
|---|---|---|---|
| B0.1 | Nieuwe server: tijdzone gelijk aan de oude (de events worden met tijd gelogd) | dezelfde tijd | regio bleef Australia (besluit Losseny); de tijd klopt |
| B0.2 | Installer van v7 (**dezelfde versie** als de oude) naar de nieuwe server; Authenticode Valid | | |
| B0.3 | v7 installeren als administrator. Bij het eerste inloggen vraagt v7 voor System engineer een **e-mailadres** en een nieuw wachtwoord: v7 doet een eenmalige 2FA (Dennie). Gebruik een adres van DZT, niet een privé-adres; wachtwoord in de kluis | Help > About: dezelfde versie | Windows 11 Pro 24H2: installeerde zonder problemen |
| B0.4 | **Geen TCP/IP-nodes toevoegen, niet op Detect klikken.** Net2 Service en Net2 Client Service op Handmatig en gestopt | TCP/IP Nodes leeg | |
| B0.5 | **Firewallregel** op de nieuwe server (PowerShell als administrator), met de IP-adressen van de controllers: `New-NetFirewallRule -DisplayName "DZT blokkeer ACU tot overstap" -Direction Outbound -RemoteAddress <ip1>,<ip2> -Action Block`. Testen: `Test-NetConnection <ip1> -Port 10001` geeft TcpTestSucceeded **False** | de nieuwe server kan de controllers niet bereiken | gedaan; False |
| B0.6 | Navragen of er **andere pc's met de Net2-client** zijn | | alleen op de oude server |

### B1. De overstap (met iemand ter plaatse)

| Stap | Wat je doet | Klaar als | Ervaring op de Sherpa |
|---|---|---|---|
| B1.1 | Oude server: **Create copy**; diensten nakijken; de kopie naar de nieuwe server én buiten de locatie, overal even groot | | 47,09 MB |
| B1.2 | Nieuwe server: Net2 Service starten als nodig; Configuration Utility > Database > **Import copy** | 44 gebruikers, Triggers and Actions compleet (vergelijk met K2); staan er nodes in TCP/IP Nodes, uitvinken | geen nodes na de import; alles klopte |
| B1.3 | Iemand ter plaatse inlichten (zoals A3). Oude server: **alle nodes uitvinken**, Apply, Yes | in de client van de oude server alle deuren rood kruis | |
| B1.4 | Oude server: Net2 Service en Net2 Client Service **stoppen en Uitgeschakeld**; SQL mag blijven | | |
| B1.5 | **Vrij IP-adres** zoeken voor de oude server: `Test-Connection <ip> -Count 1 -Quiet` (moet False zijn) én niet in `arp -a`. Let op apparaten die uit staan (op de Sherpa: het reservepaneel). Windows meldt zelf een adresconflict | een vrij adres | `10.1.33.121` |
| B1.6 | Oude server naar het vrije adres (`ncpa.cpl` > Ethernet > IPv4: adres, masker, gateway, DNS); opnieuw verbinden. **Daarna** de nieuwe server naar het oude adres; opnieuw verbinden; `ipconfig` nakijken. Nooit twee keer hetzelfde adres | beide op hun nieuwe adres | oude `.80` naar `.121`, nieuwe `.120` naar `.80` |
| B1.7 | Nieuwe server: firewallregel weg (`Remove-NetFirewallRule -DisplayName "DZT blokkeer ACU tot overstap"`), `Test-NetConnection` geeft **True**; SQL, Net2 Service, Net2 Client Service op **Automatisch** en starten | | |
| B1.8 | Nieuwe server: Configuration Utility nalopen tegen K1 (commissioning mode en de rest); TCP/IP Nodes: de nodes aanvinken (of Detect/Add), Apply, Yes. De melding "Connection to server lost ... This application will now terminate" in de client hoort bij de herstart: OK, wachten, opnieuw openen | alle deuren groen; Firmware "Up to date" | de tweede node stond eerst op "Unknown", na opnieuw openen "Up to date" |
| B1.9 | **Testen ter plaatse** (zoals A8); daarna weer in de normale stand (bijvoorbeeld disarm) | alles werkt | chief engineer: arm-en sluit beide deuren, 3 kaartlezers, 2 exitknoppen, alarmen; disarm: deuren open |
| B1.10 | Create copy op de nieuwe server, buiten de locatie; **nameting** met label `NA-MIGRATIE` (§7) en vergelijken | gelijke aantallen; de events zijn mee | gelijk; events +387 (de tests) |

**Terugvallen** (niet nodig geweest): nieuwe server terug naar zijn eigen adres en Net2-diensten uit; oude server terug op
het oude adres, diensten aan, nodes aanvinken. Daarom de oude server **niet wissen** tot alles getest is.

**Entry** hoeft niet gemigreerd te worden: de Entry Configuration Utility slaat niets op, de instellingen staan op de panelen
(de trainer). **Wel de utility op de nieuwe server installeren**, anders kan na het uitzetten van de oude server niemand de
panelen nog beheren (Paxton: lokaal, in hetzelfde VLAN, via IPv6):

| Stap | Wat je doet | Klaar als | Ervaring op de Sherpa |
|---|---|---|---|
| B2.1 | De utility op de oude server sluiten (maar één pc tegelijk ingelogd, Paxton) | | |
| B2.2 | Installer van de **nieuwste** utility (Windows-versie) naar de nieuwe server; Authenticode Valid; installeren als administrator | | 4.3 |
| B2.3 | Openen, site kiezen, inloggen met de engineer code (in de kluis); niets aanpassen of bijwerken | | site Default, code van zes cijfers |
| B2.4 | Per paneel nakijken: Information (firmware), Network (IPv4, IPv6), SIP (Registered); de site-instellingen (SIP-account, adresboek) | alles zoals vastgelegd | paneel 7356108: 4.02.16916, `.122`, Registered; adresboek en SIP-account aanwezig |

Ziet de utility geen panelen: IPv6 op de netwerkkaart van de nieuwe server nakijken.

---

## 7. De scripts (nameting)

Op de server, PowerShell **als administrator**, in de map met de scripts:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
Get-ChildItem .\*.ps1 | Unblock-File
.\DZT-Net2Migrate-v1.0.ps1 -Phase Inventory -Label <LABEL>
.\DZT-Net2UserExport-v1.1.ps1 -AsSystem -OutFolder C:\DZT\Net2Migrate\<eigen-map>
```

- Zonder `-OutFolder` schrijft de export naar `C:\Backup\net2-users.csv` en **overschrijft** hij de vorige.
- De export (namen, kaarten) **blijft op de server**; niet rondsturen.
- Daarna PowerShell sluiten en in een nieuw venster `Get-ExecutionPolicy -List`: alles Undefined.
- Onder 6.00 stopte Inventory met een registerfout (geen JSON); onder v7 niet. Compare werkte daardoor niet; met de hand
  vergelijken (gebruikers, kaarten, ACU's, export, aantal events).

---

## 8. Valkuilen (gezien op de Sherpa)

- **De Configuration Utility** heet in het Startmenu soms "Net2 Configuration Utility"; het inlogscherm heet "Server
  Configuration Logon". Niet verwarren met de **Entry** Configuration Utility (site en engineer code).
- **Apply in de Configuration Utility herstart de Net2-server**; de client verliest dan de verbinding.
- **Triggers and Actions lopen via de server.** Zolang de controllers los zijn, werken arm/disarm en alarmregels niet; deuren
  die open gehouden werden, sluiten niet vanzelf.
- **Na een herstart vraagt Net2CrewBoardMgr.exe om beheerdersrechten** (oude koppeling, uitgever onbekend): No.
- **In de boom van de client van v7** kunnen onderdelen eerst ontbreken; even wachten of uitklappen.
- **Cameras in Net2** (een netwerkcamera die rechtstreeks gekoppeld is) gaven onder v7 een scriptfout in plaats van beeld; aan
  boord werden ze niet in Net2 gebruikt (de CTO). Vooraf vragen of de klant ze in Net2 gebruikt.
- **Bestanden met wachtwoorden op het bureaublad** (op de Sherpa: "Paxton Password"): niet openen, niet overnemen; melden.

---

## 9. Niet onderzocht

- Net2 **Pro** (licentie bij een verhuizing): op de Sherpa was het Lite.
- **RS-485-controllers** of meer dan twee controllers (firmware per controller tot 15 minuten, Paxton).
- Een verhuizing waarbij de nieuwe server een **ander IP-adres** houdt.
- **MFA** voor operators in v7 aanzetten; op de Sherpa uitgelaten, aan de klant voorleggen.
- Waarom de database Events na de import groter was (265 MB tegen 205 MB) bij hetzelfde aantal rijen.

## Logboek

- **15 december 2026** (Losseny vroeg, Claude schreef): versie 1, na de update (14 december) en de verhuizing (15 december)
  op de MY Sherpa.
- **15 december 2026** (Losseny: "en entry dan moet die niet geinstalleerd worden??"): stap B2, de Entry-utility op de
  nieuwe server.
