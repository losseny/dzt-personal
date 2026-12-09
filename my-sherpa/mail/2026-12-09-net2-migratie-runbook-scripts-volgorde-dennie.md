# Mail: Net2-migratie naar nieuwe hardware: runbook, scripts en volgorde (Dennie)

- **Van:** Dennie Zaad · **Aan:** Losseny · **Cc:** geen
- **Datum:** woensdag 9 december 2026, 15:35 (Nederlandse tijd)
- **Gmail:** "Net2-migratie naar nieuwe hardware: runbook, scripts en volgorde", thread `1a25b3b75ea78d07`
- **Bijlagen:** geen
- **Opgehaald door:** Claude, 9 december 2026, op verzoek van Losseny ("er is een net2 migratie mail van dennie haal hem binnen")
- **Waarom het hier staat:** de werkwijze van Dennie voor de overstap van Net2 bij de MY Sherpa; gaat vóór het draaiboek in
  [../my-sherpa.md](../my-sherpa.md) §2j waar ze verschillen.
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
