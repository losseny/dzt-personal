# MY Sherpa — Verkenning van de oude NUC (MY815-Paxton) (8 december 2026)

- **Wat het is:** het systeemoverzicht van de oude Paxton-NUC aan boord, samengesteld door Losseny via TeamViewer (alleen
  gekeken, niets gewijzigd).
- **Van:** Losseny. **Aan:** Claude, in een sessie op 8 december 2026.
- **Datum:** de gegevens zijn opgehaald op 7 of 8 december 2026 (de nieuwste back-up in de lijst is van 7 december 2026,
  02:00).
- **Waar het origineel staat:** `~/Downloads/MY815-Paxton 2.pdf` (4 pagina's). Op verzoek van Losseny ("zet die pdf anders
  om naar md", 8 december 2026) omgezet naar dit bestand; de pdf staat niet in de repo.
- **Omzetting:** door Claude, tekst en tabellen letterlijk overgenomen; alleen de opmaak is markdown geworden.
- **Aanvullingen van Losseny** (8 december 2026, in de sessie, niet in de pdf): `.85` = `00-0b-d6-4a-69-f6`, `.86` =
  `00-0b-d6-51-b4-ea`; status en PSU staan op OK en de deuren staan op open; 26,9 GB vrij van 118. Verwerkt in
  [../net2/verkenning.md](../net2/verkenning.md) §2h.
- **Waarom het hier staat:** bron van §2h in het dossier.

---

## MY815-Paxton – Systeemoverzicht

### Windows

Windows 11 Pro, versie 26H2 (build 26300.9974)

### Paxton Net2

Net2 Access Control, versie 6.00.7619.6120 (taalbestand 6.00.7619.6120), **Net2 Lite**

### ipconfig /all

```
Host Name . . . . . . . : MY815-Paxton
Primary Dns Suffix  . . :
Node Type . . . . . . . : Hybrid
IP Routing Enabled. . . : No
WINS Proxy Enabled. . . : No

Ethernet adapter Ethernet:
  Description . . . . . : Intel(R) Ethernet Connection (4) I219-V
  Physical Address. . . : 94-C6-91-17-1A-6B
  DHCP Enabled. . . . . : No
  Autoconfiguration . . : Yes
  Link-local IPv6 . . . : fe80::1294:6778:cbb1:414e%6
  IPv4 Address. . . . . : 10.1.33.80
  Subnet Mask . . . . . : 255.255.255.0
  Default Gateway . . . : 10.1.33.254
  DHCPv6 IAID . . . . . : 43304593
  DHCPv6 Client DUID. . : 00-01-00-01-21-FD-11-CD-94-C6-91-17-1A-6B
  DNS Servers . . . . . : 10.1.12.10
                          10.1.12.11
  NetBIOS over Tcpip. . : Enabled

Wireless LAN adapter WiFi:
  Media State . . . . . : Media disconnected
  DNS Suffix  . . . . . : yacht-sherpa.com
  Description . . . . . : Intel(R) Dual Band Wireless-AC 8265
  Physical Address. . . : 28-C6-3F-4A-B5-64
  DHCP Enabled. . . . . : Yes

Wireless LAN adapter Local Area Connection* 2:
  Media State . . . . . : Media disconnected
  Description . . . . . : Microsoft Wi-Fi Direct Virtual Adapter
  Physical Address. . . : 28-C6-3F-4A-B5-65
  DHCP Enabled. . . . . : Yes

Wireless LAN adapter Local Area Connection* 3:
  Media State . . . . . : Media disconnected
  Description . . . . . : Microsoft Wi-Fi Direct Virtual Adapter #2
  Physical Address. . . : 2A-C6-3F-4A-B5-64
  DHCP Enabled. . . . . : Yes

Ethernet adapter Bluetooth Network Connection 2:
  Media State . . . . . : Media disconnected
  Description . . . . . : Bluetooth Device (Personal Area Network) #2
  Physical Address. . . : 28-C6-3F-4A-B5-68
  DHCP Enabled. . . . . : Yes
```

### Services (Net2 en SQL)

| Service | Status | Opstarttype | Aanmelden als |
|---|---|---|---|
| Net2 Client Service | Running | Automatic | Local System |
| Net2 CrewBoard Service | Running | Automatic | Local System |
| Net2 Service | Running | Automatic | Local System |
| SQL Server (NET2) | Running | Manual | Network Service |
| SQL Server Agent (NET2) | Gestopt | Disabled | Network Service |
| SQL Server Browser | Running | Automatic | Local Service |
| SQL Server VSS Writer | Running | Automatic | Local System |

> Let op: SQL Server (NET2) staat op **Manual**. Na een herstart start de database niet vanzelf op.

### TCP/IP Nodes (Net2 Server Configuration Utility)

| Naam | MAC-adres | Type | Firmware |
|---|---|---|---|
| 00-0B-D6-4A-69-F6 | 00-0B-D6-4A-69-F6 | Net2 plus | Up to date |
| 00-0B-D6-51-B4-EA | 00-0B-D6-51-B4-EA | Net2 plus | Up to date |

Beide nodes zijn aangevinkt (actief).

### Back-up

**Pad:** `C:\Net2 Access Control\Backup`

| Naam | Datum gewijzigd | Type | Grootte |
|---|---|---|---|
| master | 07/12/2026 02:00 | Map | |
| model | 07/12/2026 02:00 | Map | |
| msdb | 07/12/2026 02:00 | Map | |
| Net2 | 07/12/2026 02:00 | Map | |
| Net2Archive | 07/12/2026 02:00 | Map | |
| Net2Events | 07/12/2026 02:00 | Map | |
| Reports | 07/12/2026 02:00 | Map | |
| Net2Maintenance | 29/01/2013 04:51 | Windows Batch File | 2 KB |
| Net2Maintenance | 07/12/2026 02:00 | Text Document | 3 KB |

### Bevindingen in Net2

| Onderdeel | Bevinding |
|---|---|
| Users | 42 |
| Deuren | 2 |
| Controllers | Niet gevonden in de software (mogelijk elders te vinden) |
| Commission mode | Optie niet gevonden |
| Create copy | Beschikbaar |
| Browser | Opent de site |
| Milestone-integratie | Geen |

> Opmerking: onder TCP/IP Nodes staan wel 2 Net2 plus-apparaten. Dat zijn waarschijnlijk de controllers (één per deur).
