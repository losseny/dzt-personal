# Bron: nameting op de nieuwe NUC na de overstap (NA-MIGRATIE), MY Sherpa, 15 december 2026

- **Wat het is:** de uitvoer van `DZT-Net2Migrate-v1.0.ps1 -Phase Inventory -Label NA-MIGRATIE` en
  `DZT-Net2UserExport-v1.1.ps1 -AsSystem -OutFolder C:\DZT\Net2Migrate\na-migratie` op de **nieuwe NUC** (PAXTON-SERVER),
  na de overstap (§2t in [../my-sherpa.md](../my-sherpa.md)). Vergelijken met
  [2026-12-14-nameting-na-v7.md](2026-12-14-nameting-na-v7.md).
- **Gedraaid door:** Losseny, 15 december 2026 (export om 09:14 tijd van de NUC = 15:14 Nederlandse tijd), vanuit
  `C:\Users\admin\Downloads\DZT\paxton\DZT-Net2-scripts`; uitvoer geplakt in de chat. Besluit Losseny: *"nameting wel doen"*.
  Vastgelegd door Claude.
- **Letterlijk**, op één punt na: vijf regels van de lijst Software stonden in de plak achter elkaar; hier onder elkaar.
  Geen geheimen of namen in de uitvoer.

---

```
PS C:\Users\admin\Downloads\DZT\paxton\DZT-Net2-scripts> .\DZT-Net2Migrate-v1.0.ps1 -Phase Inventory -Label NA-MIGRATIE

========================================
  DZT-Net2Migrate v1.0  Inventory (NA-MIGRATIE)
========================================
  Inventaris draait als SYSTEM (nodig voor SQL)...

Host PAXTON-SERVER | Microsoft Windows 11 Pro 10.0.26100
  IP Bluetooth Network Connection 169.254.141.210/16
  IP Ethernet                     10.1.33.80/24
Software:
  GDR 1190 for SQL Server 2022 (KB5102334) (64-bit)            16.0.1190.2
  Microsoft SQL Server 2022 (64-bit)
  Net2 Access Control                                          7.0.16916.3243
  Net2 Access Control Application Notes                        7.00.16916.3243
  Net2 Access Control Core                                     7.00.16916.3243
  Net2 Access Control Initialisation                           7.00.16916.3243
  Net2 Access Control Log Collector                            7.00.16916.3243
  Net2 Access Control OEM Redistributable                      7.0.16916.3243
  Net2 Access Control Preparation                              7.00.16916.3243
  Net2 Access Control Server                                   7.00.16916.3243
  Net2 Install Checklist                                       7.00.16916.3243
  Service Pack 4 for SQL Server 2012 (KB4018073)               11.4.7001.0
Services:
  SQL Server (NET2)                             Running  Auto
  SQL Server Agent (NET2)                       Stopped  Disabled
  SQL Server CEIP service (NET2)                Running  Auto
  Net2 Client Service                           Running  Auto
  Net2 Service                                  Running  Auto
  Net2 Nginx Service                            Stopped  Disabled
SQL .\NET2 : 16.0.1190.2 Express Edition (64-bit)
  DB Net2                 27.1 MB
  DB Net2Archive          6.3 MB
  DB Net2Events           265.2 MB
Tabellen geteld: 165
Gebruikers 44 (actief 44), kaarten 42
ACU's via TCP/IP (EthernetInterfaces): 2, kolommen in C:\DZT\Net2Migrate\acus-NA-MIGRATIE.csv
Map C:\Net2 Access Control : 29 bestanden, 337.2 MB
API-licenties: geen
Integraties: Net2 Access Control OEM Redistributable
Paxton-register: C:\DZT\Net2Migrate\paxton-registry-NA-MIGRATIE.reg

Inventaris: C:\DZT\Net2Migrate\inventory-NA-MIGRATIE.json
Let op (handmatig): Classic ACU's controleren voor een latere upgrade naar v7; TCP/IP-nodes en Wiegand-instellingen in de Configuration Utility vastleggen met screenshots.
PS C:\Users\admin\Downloads\DZT\paxton\DZT-Net2-scripts> .\DZT-Net2UserExport-v1.1.ps1 -AsSystem -OutFolder C:\DZT\Net2Migrate\na-migratie
Export draait als SYSTEM. Bij 4 miljoen events kan dit een paar minuten duren...
Windows PowerShell transcript start
Draait als: NT AUTHORITY\SYSTEM
Databases op .\NET2: Net2, Net2Events, Net2Archive
Net2-database: Net2
Schema van de relevante tabellen: C:\DZT\Net2Migrate\na-migratie\net2-schema-20261215-0914.txt
Gebruikers: dbo.Users
Gebruikers gevonden: 50. Extra kolommen: ExpiryDate, ActivateDate, Active
Kaarten: dbo.Cards, kolom CardNo
Events: Net2Events.dbo.Events, gebruiker UserID, datum EventTime, rijen ca. 492815
Export: C:\DZT\Net2Migrate\na-migratie\net2-users.csv
Totaal 50 | met kaart 40 | event in laatste 90 dagen 30 | laatste event ouder dan 12 maanden of nooit 15
Kolommen: UserID;Naam;Kaarten;LaatsteEvent;Events90d;ExpiryDate;ActivateDate;Active
Windows PowerShell transcript end
```

---

## Vergelijking met NA-V7 (Claude, 15 december 2026)

| | NA-V7 (oude NUC, 14 december) | NA-MIGRATIE (nieuwe NUC, 15 december) |
|---|---|---|
| Host | MY815-PAXTON, Windows 10 Pro 10.0.19045, `.80` | PAXTON-SERVER, Windows 11 Pro 10.0.26100, `.80` |
| Net2, SQL | 7.0.16916.3243, 16.0.1190.2 | gelijk |
| Gebruikers (actief), kaarten | 44 (44), 42 | 44 (44), 42 |
| Export: totaal, met kaart, event in 90 dagen, ouder dan 12 maanden of nooit | 50, 40, 30, 15 | 50, 40, 30, 15 |
| ACU's via TCP/IP | 2 | 2 |
| Events (rijen) | ca. 492428 | ca. 492815 (+387: geschiedenis mee, tests van 14 en 15 december erbij) |
| Diensten SQL, Net2 Service, Net2 Client | Running, Auto | Running, Auto |
| Tabellen | 165 | 165 |
| DB Net2, Archive, Events | 29.1, 7.5, 205.3 MB | 27.1, 6.3, 265.2 MB |
| Map `C:\Net2 Access Control` | 81 bestanden, 2609.5 MB | 29 bestanden, 337.2 MB |
| Integraties | Milestone-onderdelen, OEM Redistributable | alleen OEM Redistributable |

**Uitkomst:** gebruikers, kaarten, controllers en de geschiedenis van de events zijn compleet op de nieuwe NUC. **Verklaring van
de verschillen** (Claude, *waarschijnlijk*): de map is kleiner omdat er nog geen oude nachtelijke back-ups staan; de
databasegroottes verschillen door hoe SQL bij een import ruimte reserveert (het aantal rijen klopt); Milestone-onderdelen
staan niet op de nieuwe NUC en worden in Net2 niet gebruikt (de CTO, 14 december 2026). "Service Pack 4 for SQL Server 2012"
is *waarschijnlijk* een restant van de mislukte installatie van 9 december 2026. De klok van de NUC staat op de tijd van de
Amerikaanse oostkust (09:14 = 15:14 Nederlandse tijd), ondanks de regio Australia.
