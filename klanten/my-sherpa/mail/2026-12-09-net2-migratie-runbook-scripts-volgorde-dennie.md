# Mail: Net2-migratie naar nieuwe hardware: runbook, scripts en volgorde (Dennie)

- **Van:** Dennie Zaad · **Aan:** Losseny · **Cc:** geen
- **Datum:** woensdag 9 december 2026, 15:35 (Nederlandse tijd)
- **Gmail:** "Net2-migratie naar nieuwe hardware: runbook, scripts en volgorde", thread `1a25b3b75ea78d07`
- **Bijlagen:** geen
- **Opgehaald door:** Claude, 9 december 2026, op verzoek van Losseny ("er is een net2 migratie mail van dennie haal hem binnen")
- **Waarom het hier staat:** de werkwijze van Dennie voor de overstap van Net2 bij de MY Sherpa; gaat vóór het draaiboek in
  [../net2/eerdere-plannen/2026-12-08-draaiboek-overstap.md](../net2/eerdere-plannen/2026-12-08-draaiboek-overstap.md) §2j waar ze verschillen.
- **Weggelaten:** de handtekening.

---

Hoi Losseny,

Voor de Net2-migratie naar nieuwe hardware staat alles klaar. Kort wat je
waar vindt en in welke volgorde.

*Waar staat wat*

   1. Runbook: DZT-portaal, document 13 "Net2-migratie naar nieuwe
   hardware".
   2. Kennisbank: "Paxton Net2-server verhuizen naar nieuwe hardware",
   "Paxton Net2 upgraden naar v7" en "Net2 Create copy stopt SQL en de
   Net2-services".
   3. Scripts: GitHub, repo dz-technologies-dev/milestone-toolkit, map
   engines/Access Control (branch feature/access-control-engine, PR #3, nog
   niet gemerged). Gebruik DZT-Net2Migrate-v1.0.ps1 en
   DZT-Net2UserExport-v1.1.ps1.

*Eerst verifiëren bij de klant*

   1. Huidige Net2-versie en editie (Lite of Pro), via Help > About.
   2. Aantal en type ACU's. Classic-units blokkeren de upgrade naar v7.
   3. Integraties op de server (Milestone, intercom, API-licenties).
   4. Nieuwe hardware: Windows-versie, netwerk in hetzelfde segment als de
   ACU's, nieuw of zelfde IP.
   5. Operator met System Engineer- of Supervisor-rechten.
   6. Stilstandvenster. Deuren werken lokaal door, events en wijzigingen
   niet.

*Volgorde*

   1. Oude server: DZT-Net2Migrate -Phase Inventory -Label OUD, plus
   DZT-Net2UserExport -AsSystem.
   2. Screenshots van alle tabbladen van de Net2 Server Configuration
   Utility (TCP/IP Nodes, ACU's in ander subnet, Wiegand, Security). Die
   instellingen gaan niet mee.
   3. Create copy. Daarna checken of SQL, Net2 Service en Net2 Client weer
   draaien: Create copy stopt ze en ze kwamen bij Alaiya niet vanzelf terug.
   4. -Phase Package -Target <usb/share>, eerst zonder, dan met -Execute.
   5. Nieuwe server: exact dezelfde Net2-versie installeren, C:\Net2 Access
   Control terugzetten, Import copy, API-licenties terugzetten.
   6. -Phase Inventory -Label NIEUW, dan -Phase Compare. Alleen bij GO
   verder.
   7. Omschakelen: oude server los van de ACU's, bij voorkeur het oude IP
   naar de nieuwe server, TCP/IP-nodes opnieuw detecteren, -Phase PingAcus.
   8. Testen per zone, gecontroleerde herstart, oude server uit maar niet
   wissen.
   9. Pas daarna de upgrade.

*Let op*

   1. Nooit twee Net2-servers tegelijk met dezelfde ACU's laten praten.
   2. Scripts als Administrator, eerst Set-ExecutionPolicy -Scope Process
   Bypass -Force en Unblock-File.
   3. DZT-Net2Migrate is nog niet in het veld getest. Draai Inventory eerst
   en stuur me de output, dan lopen we die samen na.
   4. Nog te verifiëren: of de Net2 Pro-licentie meeverhuist of via Paxton
   support opnieuw moet, en of poort 10001 klopt voor de PingAcus-check.

Vragen of iets wijkt af van het runbook: bel of app me.

---

## Aanvulling 11 december 2026: het antwoord van Losseny en de vraag van Dennie

Opgehaald door Claude op 11 december 2026, op verzoek van Losseny ("ja leg 1 tot 4 vast"). Letterlijk; handtekening en citaat
weggelaten. De bevindingen zelf staan ook in [../my-sherpa.md](../my-sherpa.md).

**Losseny aan Dennie, woensdag 9 december 2026, 16:56** (bericht `1a25b85b92bdd6fb`):

> Hoi Dennie,
>
> Dank voor het runbook en de scripts. Ik heb Inventory en de gebruikersexport vandaag op de oude NUC van de Sherpa gedraaid (scripts uit commit a3c825e). Hieronder de uitvoer en wat me opviel.
>
> 1. Inventory stopt bij de registerexport
> De laatste regel van het log is: "FOUT: ERROR: The system was unable to find the specified registry key or value." Daardoor is inventory-OUD.json niet geschreven, en die is straks nodig voor Compare en PingAcus. Waarschijnlijk bestaat HKLM\SOFTWARE\Paxton Access niet op deze 64-bits machine, en maakt Windows PowerShell 5.1 van de melding van reg.exe een fout door de combinatie van 2>$null en ErrorActionPreference Stop. Voorstel: de export alleen doen als de sleutel bestaat (Test-Path "Registry::$k"), of die regel in een eigen try/catch zetten. Kun jij het script aanpassen? Dan draai ik Inventory opnieuw.
>
> 2. Het log (tot de fout)
> Host MY815-PAXTON | Microsoft Windows 10 Pro 10.0.19045
> IP Ethernet 10.1.33.80/24
> Software: Net2 Access Control 6.0.7619.6120 (Core, Server, OEM Redistributable, Log Collector), Net2 Entry Configuration Utility 2.18, Net2CrewBoard 1.0.2.0, SQL Server 2012 Express SP4 (11.0.7507.2), Milestone XProtect Management Client 2022 R3, Milestone XProtect Mobile Administrator Plug-in en Two-step Verification providers 22.3.47.3, Milestone SDK 3.5 Redistributable Paxton
> Services: SQL Server (NET2) Running/Manual, Net2 Client Service, Net2 CrewBoard Service en Net2 Service Running/Auto, SQL Server Agent (NET2) Disabled
> Databases: Net2 17,1 MB, Net2Archive 6 MB, Net2Events 201,9 MB; 161 tabellen
> Gebruikers 43 (actief 43), kaarten 41; ACU's via TCP/IP: 2
> C:\Net2 Access Control: 80 bestanden, 2,6 GB; API-licenties: geen
>
> 3. Gebruikersexport (gelukt)
> 49 rijen in dbo.Users, 39 met een kaart, 31 met een event in de laatste 90 dagen, 13 al meer dan 12 maanden niets. De CSV staat in C:\DZT\Net2Migrate op de NUC; die stuur ik niet rond.
>
> 4. Twee koppelingen die niet in het runbook staan
> - Net2 CrewBoard Service: C:\Program Files (x86)\IntoAccess\Net2CrewBoard\, product "Net2YachtCloud" 1.0.2.0 (bestanden van 2018, configuratie gewijzigd in maart 2023). Hij praat via de OEM-bibliotheek van Paxton met Net2. Waarschijnlijk stuurt hij het aan- en afmelden van de bemanning naar CrewBoard van YachtCloud. Die moet dus mee naar de nieuwe NUC. Ken jij IntoAccess, of weet je wie dit heeft geïnstalleerd?
> - Milestone: de Management Client 2022 R3 en "Milestone SDK 3.5 Redistributable Paxton" staan op de NUC. Waarschijnlijk is er dus een koppeling tussen Milestone en Net2. Ik kijk op de Milestone-server (.15) of daar een Net2-koppeling naar .80 staat. Als de nieuwe NUC .80 krijgt, werkt die waarschijnlijk door.
>
> 5. Verder
> - De oude NUC draait Windows 10 Pro 22H2, niet Windows 11 zoals ik eerder dacht.
> - De klok van de NUC staat op de tijd van de Amerikaanse oostkust; de nieuwe NUC krijgt dezelfde tijdzone.
> - Morgen op de Paxton-training vraag ik waar ik Net2 6.00.7619 kan krijgen en of die op Windows 11 24H2 draait.
>
> Volgende stappen aan mijn kant: de schermafdrukken van de Configuration Utility, de deuren en de operators, en het installatiebestand zoeken.
>
> Groet,
> Losseny

(Het IP-adres stond in de mail als een Google-doorstuurlink; hier alleen het adres.)

**Dennie aan Losseny, woensdag 9 december 2026, 17:28** (bericht `1a25ba2967f72096`):

> Hey,
>
> Okay en staat nu de nieuwe software erop?

**Gevonden** (Claude, 11 december 2026): in de Gmail-draad staat na 17:28 geen antwoord meer. Het logboek van
[../my-sherpa.md](../my-sherpa.md) noemt een kort bericht van Losseny daarna; dat ging *waarschijnlijk* via een ander kanaal.
Later ingehaald: CrewBoard wordt niet gebruikt (de CTO, 11 december 2026) en de registerfout in het script is nog niet aan
Dennie gemeld (open, zie het dossier).

