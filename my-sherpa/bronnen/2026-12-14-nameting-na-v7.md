# Bron: nameting na v7 (Inventory NA-V7 en gebruikersexport), MY Sherpa, 14 december 2026

- **Wat het is:** de uitvoer van `DZT-Net2Migrate-v1.0.ps1 -Phase Inventory -Label NA-V7` en
  `DZT-Net2UserExport-v1.1.ps1 -AsSystem -OutFolder C:\DZT\Net2Migrate\na-v7` op de oude NUC, na de update naar v7 (fase D,
  stap 1 van §2s in [../my-sherpa.md](../my-sherpa.md)). Vergelijken met
  [2026-12-11-nulmeting-voor-v7.md](2026-12-11-nulmeting-voor-v7.md).
- **Gedraaid door:** Losseny, 14 december 2026 (de export om 13:03 tijd van de NUC, oostkust VS = 19:03 Nederlandse tijd);
  uitvoer geplakt in de chat. Vastgelegd door Claude.
- **Letterlijk**, op één punt na: drie regels van de lijst Software stonden in de plak achter elkaar op één regel; hier
  onder elkaar gezet. Geen geheimen of namen in de uitvoer.

---

```
PS C:\DZT> .\DZT-Net2Migrate-v1.0.ps1 -Phase Inventory -Label NA-V7

========================================
  DZT-Net2Migrate v1.0  Inventory (NA-V7)
========================================
  Inventaris draait als SYSTEM (nodig voor SQL)...

Host MY815-PAXTON | Microsoft Windows 10 Pro 10.0.19045
  IP Bluetooth Network Connection 2 169.254.127.96/16
  IP Local Area Connection* 3     169.254.181.162/16
  IP Local Area Connection* 2     169.254.125.206/16
  IP WiFi                         169.254.0.0/16
  IP Ethernet                     10.1.33.80/24
Software:
  64-bit Milestone XProtect Mobile Administrator Plug-in       22.3.47.3
  GDR 1190 for SQL Server 2022 (KB5102334) (64-bit)            16.0.1190.2
  Hotfix 7507 for SQL Server 2012 (KB4583465)                  11.4.7507.2
  Microsoft SQL Server 2022 (64-bit)
  Milestone XProtect Management Client 2022 R3                 22.3.3
  Milestone XProtect Mobile Two-step Verification providers    22.3.47.3
  Net2 Access Control                                          7.0.16916.3243
  Net2 Access Control Application Notes                        7.00.16916.3243
  Net2 Access Control Core                                     7.00.16916.3243
  Net2 Access Control Initialisation                           7.00.16916.3243
  Net2 Access Control Log Collector                            7.00.16916.3243
  Net2 Access Control OEM Redistributable                      7.0.16916.3243
  Net2 Access Control Preparation                              7.00.16916.3243
  Net2 Access Control Server                                   7.00.16916.3243
  Net2 Install Checklist                                       7.00.16916.3243
  Net2CrewBoard                                                1.0.2.0
  Service Pack 4 for SQL Server 2012 (KB4018073)               11.4.7001.0
  XProtect Management Client 2022 R3 (64-bit)                  22.33.73
Services:
  SQL Server (NET2)                             Running  Auto
  Net2 Client Service                           Running  Auto
  Net2 CrewBoard Service                        Stopped  Disabled
  Net2 Nginx Service                            Stopped  Disabled
  Net2 Service                                  Running  Auto
  SQL Server Agent (NET2)                       Stopped  Disabled
  SQL Server CEIP service (NET2)                Running  Auto
SQL .\NET2 : 16.0.1190.2 Express Edition (64-bit)
  DB Net2                 29.1 MB
  DB Net2Archive          7.5 MB
  DB Net2Events           205.3 MB
Tabellen geteld: 165
Gebruikers 44 (actief 44), kaarten 42
ACU's via TCP/IP (EthernetInterfaces): 2, kolommen in C:\DZT\Net2Migrate\acus-NA-V7.csv
Map C:\Net2 Access Control : 81 bestanden, 2609.5 MB
API-licenties: geen
Integraties: 64-bit Milestone XProtect Mobile Administrator Plug-in, Milestone XProtect Management Client 2022 R3, Milestone XProtect Mobile Two-step Verification providers, Net2 Access Control OEM Redistributable, XProtect Management Client 2022 R3 (64-bit)
Paxton-register: C:\DZT\Net2Migrate\paxton-registry-NA-V7.reg

Inventaris: C:\DZT\Net2Migrate\inventory-NA-V7.json
Let op (handmatig): Classic ACU's controleren voor een latere upgrade naar v7; TCP/IP-nodes en Wiegand-instellingen in de Configuration Utility vastleggen met screenshots.
PS C:\DZT> .\DZT-Net2UserExport-v1.1.ps1 -AsSystem -OutFolder C:\DZT\Net2Migrate\na-v7
Export draait als SYSTEM. Bij 4 miljoen events kan dit een paar minuten duren...
Windows PowerShell transcript start
Draait als: NT AUTHORITY\SYSTEM
Databases op .\NET2: Net2, Net2Events, Net2Archive
Net2-database: Net2
Schema van de relevante tabellen: C:\DZT\Net2Migrate\na-v7\net2-schema-20261214-1303.txt
Gebruikers: dbo.Users
Gebruikers gevonden: 50. Extra kolommen: ExpiryDate, ActivateDate, Active
Kaarten: dbo.Cards, kolom CardNo
Events: Net2Events.dbo.Events, gebruiker UserID, datum EventTime, rijen ca. 492428
Export: C:\DZT\Net2Migrate\na-v7\net2-users.csv
Totaal 50 | met kaart 40 | event in laatste 90 dagen 30 | laatste event ouder dan 12 maanden of nooit 15
Kolommen: UserID;Naam;Kaarten;LaatsteEvent;Events90d;ExpiryDate;ActivateDate;Active
Windows PowerShell transcript end
PS C:\DZT>
```

---

## Vergelijking met VOOR-V7 (Claude, 14 december 2026)

| | VOOR-V7 (11 december) | NA-V7 (14 december) |
|---|---|---|
| Gebruikers (actief), kaarten | 44 (44), 42 | 44 (44), 42 |
| Export: totaal, met kaart, event in 90 dagen, ouder dan 12 maanden of nooit | 50, 40, 30, 15 | 50, 40, 30, 15 |
| ACU's via TCP/IP | 2 | 2 |
| Events (rijen) | ca. 491886 | ca. 492428 (+542) |
| Net2 | 6.0.7619.6120 | 7.0.16916.3243 |
| SQL `.\NET2` | 11.0.7507.2 Express | 16.0.1190.2 Express (2022) |
| SQL Server (NET2) | Running, Manual | Running, Auto |
| Net2 CrewBoard Service | Running, Auto | Stopped, Disabled |
| Tabellen | 161 | 165 |
| DB Net2, Archive, Events | 17.1, 6, 202.5 MB | 29.1, 7.5, 205.3 MB |
| Map `C:\Net2 Access Control` | 80 bestanden, 2638.5 MB | 81 bestanden, 2609.5 MB |
| Registerexport | fout, geen JSON | gelukt, JSON geschreven |

**Uitkomst:** gebruikers, kaarten en controllers zijn compleet; er komen weer events binnen. **Opvallend:**

1. "Milestone SDK 3.5 Redistributable Paxton" staat niet meer bij de software en de integraties. In Net2 staan twee camera's
   (LD en MD Crew Entrance Port). Of die nog werken: **[onbekend]**, nakijken in Net2 Access Control bij Cameras.
2. Nieuwe diensten van v7 en SQL 2022: "Net2 Nginx Service" (Stopped, Disabled), "SQL Server CEIP service (NET2)" (Running,
   Auto; CEIP stuurt gebruiksgegevens naar Microsoft).
3. Onderdelen van SQL Server 2012 (Hotfix 7507, SP4) staan nog in de lijst naast SQL 2022; opruimen later.
4. De registerfout van 9 en 11 december treedt onder v7 niet meer op: de sleutel bestaat nu *waarschijnlijk*.

## Aanvulling: camera's en execution policy (14 december 2026)

- **Camera LD Crew Entrance Port** in Net2 Access Control ([IMG_0175](2026-12-14-fase-c/IMG_0175.jpg), 19:08): de pagina
  van de camera laadt ("Network Camera WV-S2531L", naam "Crew-Entrance-LD", adres 10.1.33.37), maar geen beeld; **Script
  Error**: *"Object doesn't support property or method 'addEventListener'"* in `jquery-3.6.0.min.js` van de camera.
  **Gevonden** (Claude): de camera is rechtstreeks aangesloten, niet via Milestone; *waarschijnlijk* kan de ingebouwde
  browser van Net2 (oude Internet Explorer-engine) het script van de camera niet aan. Of het vóór de update werkte:
  [onbekend] (niet getest). MD niet bekeken.
- **Vraag aan de CTO** (WhatsApp, opgesteld door Claude, verstuurd door Losseny): *"Quick question: do you ever look at the
  crew entrance cameras inside the Paxton software, or only in Milestone?"* **Antwoord van de CTO** (WhatsApp, geplakt
  door Losseny): *"we just use milestone or the crestron which is just the camera IP also"*. De cameraweergave in Net2 wordt
  niet gebruikt; de scriptfout heeft geen gevolgen voor de bemanning. Bekende beperking, geen actie.
- **D5:** `Get-ExecutionPolicy -List` geeft overal **Undefined** (gezegd door Losseny: *"is undefined"*).
