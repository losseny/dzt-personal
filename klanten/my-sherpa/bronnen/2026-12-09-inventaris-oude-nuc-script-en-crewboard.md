# Bron: inventaris van de oude NUC met DZT-Net2Migrate, en de dienst Net2 CrewBoard (9 december 2026)

- **Wat het is:** de uitvoer van `DZT-Net2Migrate-v1.0.ps1 -Phase Inventory -Label OUD` (commit `a3c825e`) en van een
  opvraging van de dienst "Net2 CrewBoard Service", op de oude NUC van de MY Sherpa.
- **Wie / wanneer:** uitgevoerd door Losseny via TeamViewer (vanaf de kantoorserver), 9 december 2026, rond 16:45;
  geplakt in de sessie met Claude. Stap A1 van het plan ([../net2/eerdere-plannen/2026-12-09-plan-van-aanpak.md](../net2/eerdere-plannen/2026-12-09-plan-van-aanpak.md) §2l).
- **Geheimen:** geen. De gebruikersexport (namen, kaarten) staat hier niet.
- **Tekst:** ongewijzigd.

## 1. Diensten vooraf

```
DisplayName              Status StartType
SQL Server (NET2)       Running    Manual
Net2 Client Service     Running Automatic
Net2 CrewBoard Service  Running Automatic
Net2 Service            Running Automatic
SQL Server Agent (NET2) Stopped  Disabled
```

## 2. Inventory -Label OUD

```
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
  Net2 Entry Configuration Utility                             2.18.7513.5930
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
  DB Net2Events           201.9 MB
Tabellen geteld: 161
Gebruikers 43 (actief 43), kaarten 41
ACU's via TCP/IP (EthernetInterfaces): 2, kolommen in C:\DZT\Net2Migrate\acus-OUD.csv
Map C:\Net2 Access Control : 80 bestanden, 2608.7 MB
API-licenties: geen
Integraties: 64-bit Milestone XProtect Mobile Administrator Plug-in, Milestone SDK 3.5 Redistributable Paxton, Milestone XProtect Management Client 2022 R3, Milestone XProtect Mobile Two-step Verification providers, Net2 Access Control OEM Redistributable, XProtect Management Client 2022 R3 (64-bit)
FOUT: ERROR: The system was unable to find the specified registry key or value.
```

## 3. De dienst Net2 CrewBoard

```
Name        : Net2CrewBoard
DisplayName : Net2 CrewBoard Service
PathName    : "C:\Program Files (x86)\IntoAccess\Net2CrewBoard\Net2CrewBoard.exe"
Description : Net2 CrewBoard Crewboard caller
StartName   : LocalSystem

CompanyName     :
ProductName     : Net2YachtCloud
FileDescription : Net2YachtCloud
ProductVersion  : 1.0.2.0

Name                                        Length LastWriteTime
nl-NL                                              02/10/2018 08:03:37
log4net.dll                                 288768 11/04/2016 07:37:54
Net2Base.dll                                398336 02/10/2018 08:53:34
Net2CrewBoard.exe                           58368  02/10/2018 08:53:34
Net2CrewBoard.exe.config                    3332   30/03/2023 10:34:46
Net2CrewBoardMgr.exe                        61952  02/10/2018 08:53:34
Net2CrewBoardMgr.exe.config                 1608   28/08/2018 09:02:54
Net2MgrBase.dll                             308736 02/10/2018 08:53:34
Net2SrvBase.dll                             17920  02/10/2018 08:53:34
Paxton.Cryptography.dll                     9216   23/02/2017 05:10:02
Paxton.Net2.OEMClientLibrary.dll            558080 23/02/2017 05:10:02
Paxton.Net2.Utils.dll                       177664 23/02/2017 05:10:02
Paxton.Remoting.Channel.dll                 65536  23/02/2017 05:10:02
Paxton.Remoting.RemotingLayerInterfaces.dll 15872  23/02/2017 05:10:02
```

## 4. DZT-Net2UserExport -AsSystem -OutFolder C:\DZT\Net2Migrate

(De CSV zelf, met namen en kaartnummers, blijft op de NUC.)

```
Export draait als SYSTEM. Bij 4 miljoen events kan dit een paar minuten duren...
Draait als: NT AUTHORITY\SYSTEM
Databases op .\NET2: Net2, Net2Events, Net2Archive
Net2-database: Net2
Schema van de relevante tabellen: C:\DZT\Net2Migrate\net2-schema-20261209-1054.txt
Gebruikers: dbo.Users
Gebruikers gevonden: 49. Extra kolommen: ExpiryDate, ActivateDate, Active
Kaarten: dbo.Cards, kolom CardNo
Events: Net2Events.dbo.Events, gebruiker UserID, datum EventTime, rijen ca. 491535
Export: C:\DZT\Net2Migrate\net2-users.csv
Totaal 49 | met kaart 39 | event in laatste 90 dagen 31 | laatste event ouder dan 12 maanden of nooit 13
Kolommen: UserID;Naam;Kaarten;LaatsteEvent;Events90d;ExpiryDate;ActivateDate;Active
```
