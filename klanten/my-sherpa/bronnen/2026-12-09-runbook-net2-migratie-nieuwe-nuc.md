# Bron: Runbook M/Y Sherpa, Paxton Net2 migratie naar nieuwe NUC (9 december 2026)

- **Wat het is:** het runbook voor de overstap van Net2 bij de MY Sherpa, als Markdown-bestand.
- **Waar het origineel staat:** `~/Downloads/Runbook M Y Sherpa Paxton Net2 migratie naar nieuwe NUC.md` op de Mac van
  Losseny (bestand van 9 december 2026, 16:11). Kop: "Dec 9, 2026 · @losseny". *Waarschijnlijk* een export van document 13
  in het DZT-portaal ("Net2-migratie naar nieuwe hardware"), dat Dennie noemt in zijn mail van dezelfde dag
  ([../mail/2026-12-09-net2-migratie-runbook-scripts-volgorde-dennie.md](../mail/2026-12-09-net2-migratie-runbook-scripts-volgorde-dennie.md)).
  Wie het schreef: [onbekend]; vermoedelijk Dennie (met Claude), voor Losseny.
- **Aangeleverd door:** Losseny, 9 december 2026 ("downloads staat ook een md file voor migration. haal dat ook even
  binnen in dzt personal"); overgenomen door Claude.
- **Waarom het hier staat:** dit runbook gaat vóór het eigen draaiboek in [../net2/eerdere-plannen/2026-12-08-draaiboek-overstap.md](../net2/eerdere-plannen/2026-12-08-draaiboek-overstap.md) §2j.
- **Geheimen:** geen wachtwoorden in de tekst. Het bevat wel het telefoonnummer van de CTO (contactgegeven, mag in een
  letterlijke bron; niet herhalen in het dossier).
- **Tekst:** hieronder ongewijzigd.

---

# Runbook M/Y Sherpa: Paxton Net2 migratie naar nieuwe NUC

Dec 9, 2026 · @losseny

## Doel en uitgangspunten

Net2 verhuist van de oude NUC (10.1.33.80) naar de nieuwe NUC (nu 10.1.33.120) op exact dezelfde versie. Pas na een bewezen werkende verhuizing volgt eventueel een upgrade naar v7, op een apart moment. Ticket: SER-849 (Yacht Living Solutions, M/Y Sherpa / MY 815).

**Uitgangspunten**

- Verhuizen en upgraden zijn twee aparte stappen. Zo blijft er altijd een werkend terugvalpunt.
- Diagnose eerst, dan pas handelen. Elke fase eindigt met een controle voordat de volgende begint.
- Nooit twee Net2-servers tegelijk met dezelfde ACU's laten praten.
- De oude NUC blijft intact (niet wissen, niet herinstalleren) tot na de vrijgave en een eventuele upgrade.
- De deuren werken lokaal door op de ACU's. Tijdens het omschakelen komen alleen events en wijzigingen niet binnen.
- Alles gebeurt remote via TeamViewer. Plan sessies in de middag of vroege avond (NL-tijd): het schip ligt in de VS, oostkust is 6 uur vroeger.

**Status van deze procedure:** gebaseerd op Paxton APN-1071, het DZT-kennisartikel "Paxton Net2-server verhuizen naar nieuwe hardware" en de lessen van MY Alaiya. DZT-Net2Migrate v1.0 is nog niet in het veld gedraaid. Sherpa is de eerste echte toepassing: noteer afwijkingen zodat het script en het artikel bijgewerkt kunnen worden.

## Huidige situatie M/Y Sherpa

De oude NUC draait Net2 Lite 6.00.7619.6120 met 2 deuren, 2 Net2 plus-controllers en 42 gebruikers. De nieuwe NUC is leeg en klaar. Bron: verkenningen van Losseny op 7 en 8 december 2026 (SER-849). De IT-documentatie V5.0 van het schip is niet bevestigd door Yacht Living Solutions: gebruik hem als startpunt, niet als waarheid.

| Onderdeel | Oude NUC | Nieuwe NUC |
| --- | --- | --- |
| Hostnaam | MY815-Paxton001 | nog na te gaan |
| IP-adres | 10.1.33.80 (VLAN 33) | 10.1.33.120, vast; wordt bij omschakelen .80 |
| Switchpoort | MY815\_CCTV\_ASW001 poort 1/0/42 | nog na te gaan |
| Windows | Windows 11 Pro 26H2 | Windows 11 Pro 24H2 (build 26100), 64-bits |
| Net2 | 6.00.7619.6120, Lite | niet geinstalleerd |
| SQL Server (NET2) | aanwezig, staat op **handmatig** starten | niet geinstalleerd |
| Vrije schijfruimte | 26,9 GB | 441 GB van 475 GB |
| Back-up | dagelijks automatisch, C:\\Net2 Access Control\\Backup | n.v.t. |
| Integraties | geen (geen Milestone-koppeling) | n.v.t. |

**Controllers en netwerk**

| Apparaat | IP-adres | Switchpoort | Status 7 dec |
| --- | --- | --- | --- |
| Net2 plus, LD Crew Entrance | 10.1.33.85 | 1/0/45 | online, PSU OK |
| Net2 plus, MD Crew Entrance | 10.1.33.86 | 1/0/47 | online, PSU OK |
| Controller MEC | geen IP bekend | onbekend | bestaan nog te bevestigen |
| Axis P8221 deurintercom | 10.1.33.95 |  | niet gekoppeld aan Net2 |

VLAN 33 = 10.1.33.0/24, gateway 10.1.33.254. Switches: Cisco 2960-X, MY815\_CCTV\_ASW001 (48 poorten) en ASW002 (24 poorten). De Milestone-server (10.1.33.15) en de CCTV-NUC's (.70 tot .72) zitten in hetzelfde VLAN en kunnen als springplank dienen.

**Wat dit betekent voor de migratie**

- Net2 Lite heeft geen licentie om over te zetten. Er zijn ook geen API-licenties of integraties om mee te nemen.
- Beide controllers zijn Net2 plus (TCP/IP). Er zijn op dit moment geen Classic-units gezien, wat een latere upgrade naar v7 mogelijk maakt. De MEC-controller moet dit nog bevestigen.
- SQL op handmatig is een risico: na een herstart start Net2 niet vanzelf. Op de nieuwe NUC zetten we SQL op Automatic.
- De deuren staan in Net2 op "open". Nog navragen wat dat betekent (bewust vrijgeschakeld, rooster, of storing) voordat er iets verandert.
- Stand 9 december: beide NUC's staan offline in TeamViewer. Alles wacht tot ze weer online zijn.

## Fase 0: voorbereiding en open vragen

Geen enkele handeling op de NUC's voordat deze lijst af is. De belangrijkste blokkade is het installatiebestand van exact Net2 6.00.7619.6120.

**Af te stemmen met de boot (CTO Yacht Sherpa, +44 7362 602057, ook WhatsApp)**

- [ ] Beide NUC's weer online in TeamViewer (9 december offline: netwerk of stroom?).
- [ ] Bevestigen: de nieuwe NUC vervangt de oude (geen tweede server ernaast).
- [ ] Wat betekent "deuren op open" in Net2? Bewust, rooster of storing? Gewenste toestand na de migratie vastleggen.
- [ ] Bestaat controller MEC? Zo ja: type, IP-adres, aangesloten via TCP/IP of RS485 achter een andere ACU.
- [ ] Avond voor het omschakelen afspreken, met iemand aan boord die per deur kan testen met een kaart.
- [ ] Iemand aan boord die bij de switch of de NUC kan als de remote verbinding wegvalt.
- [ ] Wie gebruikt de Net2-client nog meer (werkplek bemanning)? Die moet na de wissel naar .80 blijven wijzen.

**Software en toegang**

- [ ] Installatiebestand Net2 **6.00.7619.6120** regelen. Eerst zoeken op de oude NUC (Downloads, C:\\Net2 Access Control, installatiemap). Anders via Paxton support. Lukt dat niet: zie "Als dezelfde versie niet te krijgen is" hieronder.
- [ ] Verifieren dat Net2 6.00 op Windows 11 24H2 installeert en draait. Bij twijfel: Paxton support of eerst testen.
- [ ] Net2-operator met System Engineer- of Supervisor-rechten, met werkend wachtwoord (staat in IT-Documentation V5.0, opvragen bij Dennie).
- [ ] Lokaal beheeraccount op beide NUC's.
- [ ] Scripts uit GitHub `dz-technologies-dev/milestone-toolkit`, map `engines/Access Control/`: DZT-Net2Migrate-v1.0.ps1 en DZT-Net2UserExport-v1.1.ps1. Via TeamViewer naar C:\\DZT\\ op beide NUC's.
- [ ] Overdrachtsmap kiezen: USB-stick aan boord, of een share/de nieuwe NUC zelf (D:\\ bestaat mogelijk niet, dan bijvoorbeeld C:\\Net2-Migratie op de nieuwe NUC via TeamViewer-bestandsoverdracht).

**Netwerk**

- [ ] Hostnaam en switchpoort van de nieuwe NUC vastleggen.
- [ ] Controleren dat .80 na de wissel vrij is (oude NUC krijgt een ander adres of gaat van het netwerk).
- [ ] Tijdelijk adres voor de oude NUC na de wissel reserveren, bijvoorbeeld 10.1.33.81 (eerst pingen dat het vrij is).

**Als dezelfde versie niet te krijgen is**

Import copy werkt alleen betrouwbaar op dezelfde versie. Opties, in volgorde van voorkeur:

1. Paxton support levert 6.00.7619 of bevestigt een veilige route.
2. Op de oude NUC eerst in-place upgraden naar een beschikbare versie, die versie dan op de nieuwe NUC installeren en verhuizen. Nadeel: de oude NUC is dan niet meer het ongewijzigde terugvalpunt. Alleen na een volledige back-up en met akkoord van Dennie.
3. Met 42 gebruikers en 2 deuren: schone installatie op de nieuwe NUC en de gegevens handmatig opnieuw invoeren op basis van DZT-Net2UserExport (CSV) en screenshots. Meer werk, maar volledig onafhankelijk van versies.

Kies samen met Dennie voordat fase 1 begint.

## Fase 1: oude NUC (10.1.33.80), nulmeting en pakket

Fase 1 legt vast hoe de oude NUC er nu uitziet en maakt het pakket dat naar de nieuwe NUC gaat. Er verandert niets aan de werking, behalve de korte stop van SQL tijdens Create copy. Doe deze fase op dezelfde dag als fase 2, liefst kort voor het omschakelen, zodat de database actueel is.

**1.1 Sessie openen**

1. TeamViewer naar de oude NUC. Inloggen met het lokale beheeraccount.
2. PowerShell als Administrator starten en de scripts vrijgeven:

```powershell
Set-ExecutionPolicy -Scope Process Bypass -Force
cd C:\DZT
Get-ChildItem C:\DZT\*.ps1 | Unblock-File
```

3. Controleren dat SQL en Net2 draaien (SQL staat hier op handmatig):

```powershell
Get-Service | Where-Object { $_.DisplayName -match 'Net2|Paxton|SQL Server \(' } | Format-Table DisplayName, Status, StartType -AutoSize
```

**1.2 Nulmeting**

```powershell
.\DZT-Net2Migrate-v1.0.ps1 -Phase Inventory -Label OUD
.\DZT-Net2UserExport-v1.1.ps1 -AsSystem
```

Beide draaien als SYSTEM via een tijdelijke geplande taak (localadmin heeft meestal geen SQL-login op .\\NET2). Uitvoer in C:\\DZT\\Net2Migrate: inventory-OUD.json, inventory-OUD.log, acus-OUD.csv en paxton-registry-OUD.reg.

Controleer in het log: 42 gebruikers, kaarten, 2 ACU's in EthernetInterfaces. Wijkt het af, eerst uitzoeken.

**1.3 Screenshots (handmatig, niet in de database)**

Deze instellingen gaan niet mee met Import copy. Sla screenshots op in C:\\DZT\\Net2Migrate\\screenshots.

- [ ] Net2 Server Configuration Utility: elk tabblad, vooral TCP/IP Nodes, ACU's in een ander subnet, Wiegand en Security.
- [ ] Net2 Help > About (versie en editie).
- [ ] Per deur: deurinstellingen, open tijd, rooster, en de huidige "open"-status.
- [ ] Toegangsniveaus, tijdzones, afdelingen.
- [ ] Operators en hun rechten.
- [ ] Lijst met controllers en hun serienummers.

**1.4 Create copy**

1. Net2-client sluiten op alle werkplekken.
2. Net2 Server Configuration Utility > Database > **Create copy**. Opslaan in C:\\Net2 Access Control.
3. Create copy stopt SQL en de Net2-services. Daarna direct controleren dat ze weer draaien (commando uit 1.1). Draait SQL niet, start hem handmatig:

```powershell
Get-Service | Where-Object { $_.Name -like 'MSSQL$*' } | Start-Service
Get-Service | Where-Object { $_.DisplayName -match 'Net2' } | Start-Service
```

4. Net2-client openen en een event zien binnenkomen (deur laten openen door de bemanning).

**1.5 Pakket maken**

Eerst dry-run, dan uitvoeren. De oude NUC heeft maar 26,9 GB vrij: check de grootte van C:\\Net2 Access Control voordat je lokaal kopieert.

```powershell
.\DZT-Net2Migrate-v1.0.ps1 -Phase Package -Target C:\Net2-Migratie
.\DZT-Net2Migrate-v1.0.ps1 -Phase Package -Target C:\Net2-Migratie -Execute
```

Het pakket bevat: C:\\Net2 Access Control, ApiLicences (bij Lite leeg), ProgramData\\Paxton Access, de inventaris en de nieuwste Create copy-zip, met manifest.sha256.csv.

Zet daarna C:\\Net2-Migratie over naar de nieuwe NUC (TeamViewer-bestandsoverdracht of USB). Bewaar ook een kopie buiten het schip (DZT-share), want dit is het terugvalpunt.

**Controle einde fase 1**

- [ ] inventory-OUD.json aanwezig, aantallen kloppen.
- [ ] Gebruikersexport (CSV) aanwezig.
- [ ] Screenshots compleet.
- [ ] Create copy-zip aanwezig, SQL en Net2 draaien weer.
- [ ] Pakket op de nieuwe NUC en buiten het schip.

## Fase 2: nieuwe NUC (10.1.33.120), installatie en import

Fase 2 zet Net2 in exact dezelfde versie op de nieuwe NUC en laadt de database van de oude. De nieuwe NUC blijft in deze fase op .120 en praat **nog niet** met de controllers.

**2.1 Net2 installeren**

1. TeamViewer naar de nieuwe NUC, lokaal beheeraccount.
2. Installer Net2 6.00.7619.6120 als Administrator starten. Dezelfde editie (Lite) en dezelfde opties als op de oude NUC (zie screenshots).
3. Laat de installer SQL Express met instance NET2 aanmaken.
4. **Niet** in de Configuration Utility op TCP/IP Nodes detecteren. Anders gaan twee servers met dezelfde ACU's praten.
5. Herstarten als de installer daarom vraagt.

**2.2 Server inrichten**

SQL op Automatic (op de oude stond hij handmatig) en herstart na een crash:

```powershell
Set-Service -Name 'MSSQL$NET2' -StartupType Automatic
sc.exe failure 'MSSQL$NET2' reset= 86400 actions= restart/60000/restart/60000/restart/120000
Get-Service | Where-Object { $_.DisplayName -match 'Net2|Paxton' } | ForEach-Object { sc.exe failure $_.Name reset= 86400 actions= restart/60000/restart/60000/restart/120000 }
```

Controleer de servicenaam eerst met `Get-Service MSSQL*`. Heet de instance anders, pas de naam aan.

Virusscanner-uitzonderingen (Defender):

```powershell
Add-MpPreference -ExclusionPath 'C:\Net2 Access Control'
Add-MpPreference -ExclusionPath 'C:\Program Files (x86)\Paxton Access'
Add-MpPreference -ExclusionPath 'C:\Program Files\Microsoft SQL Server'
```

Fout 0xc0000142 betekent dat PowerShell niet als Administrator draait.

Energiebeheer: slaapstand uit, zodat de NUC altijd bereikbaar blijft:

```powershell
powercfg /change standby-timeout-ac 0
powercfg /change hibernate-timeout-ac 0
```

**2.3 Database importeren**

1. Net2-client en Net2-server sluiten.
2. Uit het pakket C:\\Net2-Migratie\\Net2 Access Control terugzetten naar C:\\Net2 Access Control, inclusief de Create copy-zip.
3. Net2 Server Configuration Utility > Database > **Import copy**, de zip kiezen, OK.
4. Na afloop controleren dat SQL en de Net2-services draaien.
5. ApiLicences: bij Lite leeg, niets te doen. Staat er toch iets in het pakket, terugzetten in de map ApiLicences onder de Paxton-installatiemap.
6. Net2-client openen: 42 gebruikers, 2 deuren, toegangsniveaus, tijdzones en operators aanwezig?

**Controle einde fase 2**

- [ ] Net2 6.00.7619.6120 Lite geinstalleerd (Help > About).
- [ ] SQL op Automatic, herstelacties ingesteld.
- [ ] Import copy geslaagd, gegevens zichtbaar in de client.
- [ ] Geen TCP/IP-nodes gedetecteerd op de nieuwe NUC.

## Fase 3: vergelijken, GO of NO-GO

Alleen bij GO wordt er omgeschakeld. Bij NO-GO blijft de oude NUC gewoon in bedrijf en er is niets aan de hand.

Op de nieuwe NUC:

```powershell
Set-ExecutionPolicy -Scope Process Bypass -Force
cd C:\DZT
.\DZT-Net2Migrate-v1.0.ps1 -Phase Inventory -Label NIEUW
.\DZT-Net2Migrate-v1.0.ps1 -Phase Compare -Old C:\Net2-Migratie\DZT-Net2Migrate\inventory-OUD.json -New C:\DZT\Net2Migrate\inventory-NIEUW.json
```

**Beoordeling**

| Check | GO | NO-GO |
| --- | --- | --- |
| Net2-versie | gelijk (6.00.7619.6120) | verschillend |
| Gebruikers, actief, kaarten | gelijk aan oud | elk verschil |
| ACU's (TCP/IP) | 2 op beide | ander aantal |
| Tabellen in Net2 | alle aantallen gelijk | een tabel wijkt af |
| Tabellen in Net2Events | gelijk of meer op nieuw (nieuwe events na import) | minder op nieuw |
| API-licenties, integraties | geen op beide | n.v.t. bij Sherpa |

De verschillen staan in compare-\<datum>.csv naast inventory-NIEUW.json. Bewaar die bij het opleveringsdossier.

Bij NO-GO: niet omschakelen. Oorzaak zoeken (vaak een verouderde Create copy-zip of een import op een andere versie), fase 1.4 en 2.3 opnieuw doen.

**Let op:** DZT-Net2Migrate v1.0 draait hier voor het eerst in het veld. Leest het script de tabel EthernetInterfaces of de gebruikers niet goed, beoordeel dan handmatig met de screenshots en de gebruikersexport, en noteer wat er misging.

## Fase 4: omschakelen (avond, aan boord iemand stand-by)

De nieuwe NUC neemt het adres 10.1.33.80 over. Zo blijven clients, documentatie en eventuele firewallregels kloppen. Reken op 30 tot 60 minuten waarin Net2 geen events ontvangt. De deuren werken lokaal door.

**4.0 Bevriezen**

- [ ] Vanaf de Create copy geen wijzigingen meer in Net2 (geen nieuwe gebruikers of kaarten). Is er toch iets gewijzigd: op de avond zelf opnieuw Create copy, Import copy en Compare.
- [ ] Contactpersoon aan boord bereikbaar en bij de deuren.
- [ ] TeamViewer-sessies op beide NUC's open. TeamViewer loopt via internet en overleeft een IP-wissel meestal, maar houd de springplank (Milestone-server 10.1.33.15) achter de hand.

**4.1 Oude NUC loskoppelen van de controllers**

1. Net2 Server Configuration Utility > TCP/IP Nodes: beide controllers uitvinken, toepassen.
2. Net2-services stoppen en op Disabled zetten, zodat ze na een herstart niet terugkomen:

```powershell
Get-Service | Where-Object { $_.DisplayName -match 'Net2|Paxton' } | ForEach-Object { Stop-Service $_.Name -Force; Set-Service $_.Name -StartupType Disabled }
```

3. Oude NUC naar een tijdelijk adres (eerst `Test-Connection 10.1.33.81 -Count 2` om te zien dat het vrij is). Controleer de adapternaam met `Get-NetAdapter`:

```powershell
$if = 'Ethernet'
New-NetIPAddress -InterfaceAlias $if -IPAddress 10.1.33.81 -PrefixLength 24 -DefaultGateway 10.1.33.254
Remove-NetIPAddress -InterfaceAlias $if -IPAddress 10.1.33.80 -Confirm:$false
```

Alternatief: de oude NUC uitzetten of de kabel laten loskoppelen door de bemanning.

**4.2 Nieuwe NUC naar 10.1.33.80**

1. Vooraf de DNS-servers van de oude NUC noteren (`Get-DnsClientServerAddress`).
2. Adres wisselen:

```powershell
$if = 'Ethernet'
Test-Connection 10.1.33.80 -Count 2   # moet nu FALEN
New-NetIPAddress -InterfaceAlias $if -IPAddress 10.1.33.80 -PrefixLength 24 -DefaultGateway 10.1.33.254
Remove-NetIPAddress -InterfaceAlias $if -IPAddress 10.1.33.120 -Confirm:$false
Set-DnsClientServerAddress -InterfaceAlias $if -ServerAddresses <dns-van-de-oude-NUC>
```

3. TeamViewer opnieuw verbinden als de sessie wegvalt. Internet testen.

**4.3 Controllers koppelen aan de nieuwe NUC**

1. Net2 Server Configuration Utility > TCP/IP Nodes > detecteren. Beide controllers (.85 en .86) aanvinken.
2. ACU's in een ander subnet en Wiegand-instellingen overnemen van de screenshots (fase 1.3).
3. Net2-server herstarten via de Configuration Utility.
4. Bereikbaarheid testen:

```powershell
.\DZT-Net2Migrate-v1.0.ps1 -Phase PingAcus -Old C:\Net2-Migratie\DZT-Net2Migrate\inventory-OUD.json
```

Ping is leidend. De poort 10001-test is een aanname voor Net2 plus en nog niet geverifieerd.

5. In de Net2-client: beide controllers online, geen PSU- of tamperfouten. Kort een PSU fault na het opnieuw verbinden kan, die hoort vanzelf weg te gaan.

## Fase 5: testen en vrijgeven

De migratie is pas klaar als elke deur is getest en een herstart goed gaat. Doe deze tests dezelfde avond, met de bemanning aan de deur.

**Functioneel**

- [ ] LD Crew Entrance (10.1.33.85): kaart van een bekende gebruiker, deur opent, event zichtbaar in Net2.
- [ ] MD Crew Entrance (10.1.33.86): idem.
- [ ] MEC (als die bestaat): idem.
- [ ] Een kaart zonder rechten wordt geweigerd, event zichtbaar.
- [ ] Deurstatus "open" is weer zoals afgesproken in fase 0.
- [ ] Testgebruiker aanmaken, toegang geven, testen aan een deur, weer verwijderen.
- [ ] Exit-knoppen en deurcontacten werken (event in Net2).

**Technisch**

- [ ] Gecontroleerde herstart van de nieuwe NUC. Daarna komen SQL, Net2-services en de controllers vanzelf online, zonder in te loggen:

```powershell
Restart-Computer -Force
# na herstart:
Get-Service | Where-Object { $_.DisplayName -match 'Net2|Paxton|SQL Server \(' } | Format-Table DisplayName, Status, StartType -AutoSize
```

- [ ] Automatische back-up van Net2 ingesteld op de nieuwe NUC (zoals op de oude: dagelijks, C:\\Net2 Access Control\\Backup). Een eerste back-up handmatig starten en controleren.
- [ ] Net2-clients op andere werkplekken (als die er zijn) maken verbinding met 10.1.33.80.
- [ ] Tijd en tijdzone van de nieuwe NUC kloppen (events krijgen de juiste tijd).

**Vrijgave**

- [ ] Alle punten hierboven groen: vrijgave aan de boot melden.
- [ ] Oude NUC uit laten staan (of op .81 zonder Net2-services). Niet wissen tot minstens 2 weken na de vrijgave en tot na een eventuele upgrade.

## Fase 6: upgrade naar Net2 v7 (apart moment)

Upgraden gebeurt pas na een vrijgegeven migratie, op een eigen avond, en alleen als de klant het wil. Net2 6.00 is sterk verouderd. v7 brengt onder meer MFA en ondersteuning van nieuwere Windows-versies. Doel: Net2 7.0 SR3 (build 7.0.16916.3243, de versie van MY Alaiya).

**Vooraf**

- [ ] Geen Classic-ACU's. v7 werkt alleen met Net2 plus. LD en MD zijn plus. MEC eerst bevestigen.
- [ ] Met Paxton verifieren: kan 6.00.7619 direct naar 7.0, of is een tussenstap nodig? En blijft Lite Lite onder v7?
- [ ] Operator met System Engineer- of Supervisor-rechten (de installer vraagt dit bij een upgrade vanaf een versie onder 6.9).
- [ ] Verse Create copy, en controleren dat SQL en Net2 daarna weer draaien.
- [ ] Nulmeting: `.\DZT-Net2Migrate-v1.0.ps1 -Phase Inventory -Label VOOR-V7` en `.\DZT-Net2UserExport-v1.1.ps1 -AsSystem`.

**Installer**

1. Net2-software sluiten op de server en de werkplekken.
2. Installer als Administrator starten, met de operator inloggen als daarom gevraagd wordt.
3. Melding over Classic-ACU's: stoppen.
4. MFA uit laten.
5. De installer zet SQL Express over naar SQL 2022 (map MSSQL16.NET2). Dat duurt 5 tot 15 minuten. Niet afbreken.
6. Herstart toestaan. De installer gaat daarna verder. Een tweede herstart kan klaarstaan.

**Direct daarna**

```powershell
Set-Service -Name 'MSSQL$NET2' -StartupType Automatic
Add-MpPreference -ExclusionPath 'C:\Program Files\Microsoft SQL Server\MSSQL16.NET2'
sc.exe failure 'MSSQL$NET2' reset= 86400 actions= restart/60000/restart/60000/restart/120000
```

- [ ] Help > About toont v7.
- [ ] Beide controllers online. Een korte PSU fault direct na de upgrade trok bij Alaiya vanzelf weg.
- [ ] Vergelijken: `-Phase Inventory -Label NA-V7`, daarna `-Phase Compare` tegen VOOR-V7. Versie wijkt bewust af, de rest moet gelijk zijn.
- [ ] Per deur opnieuw testen (fase 5, functioneel).
- [ ] Pas na deze upgrade en twee weken stabiel draaien mag de oude NUC gewist worden.

Zie ook het DZT-kennisartikel "Paxton Net2 upgraden naar v7: checklist en valkuilen" (ongetest in het veld, behalve bij Alaiya).

## Terugvalplan

Tot de vrijgave is terugvallen naar de oude NUC binnen 15 minuten mogelijk, omdat die ongewijzigd blijft. Val terug als een controller niet online komt, een deurtest faalt of Compare NO-GO geeft na het omschakelen.

1. Nieuwe NUC: in de Configuration Utility de TCP/IP-nodes uitvinken, Net2-services stoppen.
2. Nieuwe NUC terug naar 10.1.33.120:

```powershell
$if = 'Ethernet'
New-NetIPAddress -InterfaceAlias $if -IPAddress 10.1.33.120 -PrefixLength 24 -DefaultGateway 10.1.33.254
Remove-NetIPAddress -InterfaceAlias $if -IPAddress 10.1.33.80 -Confirm:$false
```

3. Oude NUC terug naar 10.1.33.80 (zelfde commando met .81 en .80 omgedraaid).
4. Oude NUC: Net2-services terug op Automatic en starten. SQL handmatig starten (die stond op handmatig):

```powershell
Get-Service | Where-Object { $_.Name -like 'MSSQL$*' } | Start-Service
Get-Service | Where-Object { $_.DisplayName -match 'Net2|Paxton' } | ForEach-Object { Set-Service $_.Name -StartupType Automatic; Start-Service $_.Name }
```

5. Configuration Utility op de oude NUC: TCP/IP-nodes weer aanvinken, controllers online, een deur testen.
6. Vastleggen wat er misging in SER-849 en opnieuw plannen.

Na een mislukte v7-upgrade (fase 6): niet terug in-place. Op de oude NUC, die dan nog op 6.00 staat, de terugval hierboven gebruiken.

## Oplevering en documentatie

Na de vrijgave moet de documentatie van Sherpa kloppen, want de huidige IT-documentatie V5.0 is niet bevestigd.

- [ ] Opleveringsdossier in SER-849: inventory-OUD/NIEUW.json, compare-CSV, PingAcus-uitvoer, screenshots, gebruikersexport, testresultaten per deur.
- [ ] Bijgewerkte netwerkgegevens: hostnaam en switchpoort nieuwe NUC, adres oude NUC, wel of geen MEC-controller.
- [ ] Wachtwoorden niet in het ticket, alleen in de beveiligde documentatie (via Dennie).
- [ ] Kopie van het pakket buiten het schip bewaard.
- [ ] Afwijkingen van dit runbook en problemen met DZT-Net2Migrate terugmelden, zodat het script en het kennisartikel bijgewerkt worden. Werkte het: kennisartikel op getest zetten.
- [ ] Care-voorstel: Neryx-AccessGuard voor een nachtelijke SQL-back-up en gezondheidscontrole van Net2.

## Bronnen

- Ticket SER-849 in het DZT-portaal (verkenningen 7 en 8 december 2026, notities van Dennie).
- DZT-kennisartikel "Paxton Net2-server verhuizen naar nieuwe hardware (eerst zelfde versie, daarna pas upgraden)".
- DZT-kennisartikel "Paxton Net2 upgraden naar v7: checklist en valkuilen".
- [Paxton APN-1071, Net2-pc vervangen](https://www.paxton-access.com/wp-content/uploads/2023/07/APN-1071-SE.pdf)
- DZT-runbook in het portaal, document 13.
- GitHub `dz-technologies-dev/milestone-toolkit`, map `engines/Access Control/`: DZT-Net2Migrate-v1.0.ps1, DZT-Net2UserExport-v1.1.ps1, README.

DZ Technologies B.V. · Energieweg 14G, 2404HE Alphen a/d Rijn · info@dztechnologies.nl · +31 6 21422446
