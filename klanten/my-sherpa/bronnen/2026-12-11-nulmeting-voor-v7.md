# Bron: nulmeting VOOR-V7 op de oude NUC (11 december 2026, rond 17:00)

- **Wat het is:** de uitvoer van `DZT-Net2Migrate-v1.0.ps1 -Phase Inventory -Label VOOR-V7` en `DZT-Net2UserExport-v1.1.ps1
  -AsSystem` op de oude NUC (MY815-PAXTON), vóór de update van Net2. Stap K4 van §2r.
- **Aangeleverd door:** Losseny, 11 december 2026, als geplakte tekst in de sessie met Claude.
- **Uitvoeren:** de eerste poging gaf "running scripts is disabled on this system" (execution policy). Opgelost met
  `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` (alleen voor dat venster; voorstel Claude). Daarna nagekeken
  met `Get-ExecutionPolicy -List`: alle scopes Undefined (gezegd door Losseny), dus de standaard Restricted geldt weer.
- **Weggelaten:** niets; de uitvoer bevat geen namen of kaartnummers (die staan alleen in `C:\Backup\net2-users.csv` op de NUC).
- **Waarom het hier staat:** de stand om na v7 mee te vergelijken.

---

```
PS C:\DZT> .\DZT-Net2Migrate-v1.0.ps1 -Phase Inventory -Label VOOR-V7

========================================
  DZT-Net2Migrate v1.0  Inventory (VOOR-V7)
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
  Hotfix 7507 for SQL Server 2012 (KB4583465)                  11.4.7507.2
  Milestone SDK 3.5 Redistributable Paxton                     3.5.0
  Milestone XProtect Management Client 2022 R3                 22.3.3
  Milestone XProtect Mobile Two-step Verification providers    22.3.47.3
  Net2 Access Control                                          6.0.7619.6120
  Net2 Access Control Application Notes                        6.00.7619.6120
  Net2 Access Control Core                                     6.00.7619.6120
  Net2 Access Control Log Collector                            6.00.7619.6120
  Net2 Access Control OEM Redistributable                      6.0.7619.6120
  Net2 Access Control Preparation                              6.00.7619.6120
  Net2 Access Control Server                                   6.00.7619.6120
  Net2CrewBoard                                                1.0.2.0
  Service Pack 4 for SQL Server 2012 (KB4018073)               11.4.7001.0
  XProtect Management Client 2022 R3 (64-bit)                  22.33.73
Services:
  SQL Server (NET2)                             Running  Manual
  Net2 Client Service                           Running  Auto
  Net2 CrewBoard Service                        Running  Auto
  Net2 Service                                  Running  Auto
  SQL Server Agent (NET2)                       Stopped  Disabled
SQL .\NET2 : 11.0.7507.2 Express Edition
  DB Net2                 17.1 MB
  DB Net2Archive          6 MB
  DB Net2Events           202.5 MB
Tabellen geteld: 161
Gebruikers 44 (actief 44), kaarten 42
ACU's via TCP/IP (EthernetInterfaces): 2, kolommen in C:\DZT\Net2Migrate\acus-VOOR-V7.csv
Map C:\Net2 Access Control : 80 bestanden, 2638.5 MB
API-licenties: geen
Integraties: 64-bit Milestone XProtect Mobile Administrator Plug-in, Milestone SDK 3.5 Redistributable Paxton, Milestone XProtect Management Client 2022 R3, Milestone XProtect Mobile Two-step Verification providers, Net2 Access Control OEM Redistributable, XProtect Management Client 2022 R3 (64-bit)
FOUT: ERROR: The system was unable to find the specified registry key or value.
PS C:\DZT> .\DZT-Net2UserExport-v1.1.ps1 -AsSystem
Export draait als SYSTEM. Bij 4 miljoen events kan dit een paar minuten duren...
Windows PowerShell transcript start
Draait als: NT AUTHORITY\SYSTEM
Databases op .\NET2: Net2, Net2Events, Net2Archive
Net2-database: Net2
Schema van de relevante tabellen: C:\Backup\net2-schema-20261211-1058.txt
Gebruikers: dbo.Users
Gebruikers gevonden: 50. Extra kolommen: ExpiryDate, ActivateDate, Active
Kaarten: dbo.Cards, kolom CardNo
Events: Net2Events.dbo.Events, gebruiker UserID, datum EventTime, rijen ca. 491886
Export: C:\Backup\net2-users.csv
Totaal 50 | met kaart 40 | event in laatste 90 dagen 30 | laatste event ouder dan 12 maanden of nooit 15
Kolommen: UserID;Naam;Kaarten;LaatsteEvent;Events90d;ExpiryDate;ActivateDate;Active
Windows PowerShell transcript end
```

---

**Vergeleken met 9 december 2026** (Claude): gebruikers (Inventory) 43 naar 44, kaarten 41 naar 42; export 49 naar 50 rijen, met
kaart 39 naar 40; event in 90 dagen 31 naar 30; geen event in 12 maanden of nooit 13 naar 15. Er is dus één gebruiker met kaart
bijgekomen. ACU's 2, versies en diensten gelijk. **Dezelfde fout als op 9 december** bij de registerexport. **Nagekeken door Losseny** (11 december 2026):
`Test-Path C:\DZT\Net2Migrate\inventory-VOOR-V7.json` geeft **False**; `acus-VOOR-V7.csv` en `C:\Backup\net2-users.csv`
geven **True**. Compare na v7 werkt dus niet; na v7 met de hand vergelijken (deze uitvoer, de twee CSV's, de schermafdrukken van K5).
