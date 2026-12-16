# MY Sherpa, Net2: werkwijze en verkenning van beide NUC's

> Afgesplitst van [my-sherpa.md](../my-sherpa.md) op 16 december 2026; daar staat welk §-nummer in welk bestand
> staat. De tekst hieronder is ongewijzigd.

## 2g. Stand op 7 december 2026: werkwijze en TeamViewer

**Werkwijze** (*gezegd*, doorgegeven door Losseny op 7 december 2026; wie het zei: [onbekend], *waarschijnlijk* Dennie),
letterlijk: "Makkelijkste is zelfde versie op andere pc. Database import , en daarna upgraden. , maar dat moet die claude
maar ff verifieren."

*Nagegaan* (Claude, 7 december 2026, tegen §2f): **klopt met de documentatie van Paxton.** APN-1071 eist dezelfde versie
op de nieuwe pc; importeren en daarna pas upgraden is de veilige route (dat een import naar een nieuwere versie vanzelf
bijwerkt, staat nergens). Voorbehouden: is de oude versie ouder dan V5, dan eerst Paxton-support (APN-1149); V6 vraagt een
database van minstens v4.24; voor V7 is geen eigen note gevonden. Vóór het upgraden opnieuw een back-up (Create copy) op de
nieuwe NUC.

**TeamViewer** (*gezegd* door Losseny, 7 december 2026): bij het inloggen op **beide** NUC's de melding "toegang
geblokkeerd". De verkenning (fase 0) kan daardoor niet. De precieze melding: [onbekend]. Mogelijke oorzaken
(*Gevonden*, Claude, 7 december 2026, uit het forum van TeamViewer, geen officiële bron): een allowlist op de NUC's die
onze TeamViewer-ID niet toelaat ("blocklisted or not allowlisted by this partner"); een tijdelijke blokkade na te veel
verkeerde wachtwoorden (met een aftelling); of een beperking na het afbreken van verbindingen. Dat beide NUC's het doen,
wijst *waarschijnlijk* op een instelling of beleid aan boord, niet op een tikfout.

*Aanvulling 7 december 2026:* volgens Losseny ligt het *waarschijnlijk* aan een verouderde TeamViewer op de Windows-pc op
kantoor waarmee verbonden wordt (versie 15.84.6): na een bug zou de boot hebben bijgewerkt en de oude versie blokkeren.
*Gevonden* (Claude, 7 december 2026, zoekresultaten, niet op de site van TeamViewer zelf gelezen): een lek met CVSS 10.0
in de clients van TeamViewer is opgelost in **15.84.7**; TeamViewer nam ook een maatregel aan de serverkant. Dat past bij
de verklaring van Losseny. Actie: de pc op kantoor naar 15.84.7 of nieuwer.

*Aanvulling 7 december 2026, avond:* ook na het bijwerken van de pc op kantoor lukt het niet. *Waarschijnlijk* draaien de
NUC's een oude TeamViewer die na het lek TV-2026-1017 alleen partners toelaat die er eerder op zaten. Dat is een interne zaak
voor alle klanten (besluit Losseny, 7 december 2026: "dit is meer intern"); zie
[../../../intern/teamviewer/teamviewer.md](../../../intern/teamviewer/teamviewer.md). Voor de Sherpa: iemand aan boord moet
TeamViewer op beide NUC's bijwerken voordat de verkenning kan.

## 2h. Verkenning van de oude NUC (8 december 2026)

*Bron:* [../bronnen/2026-12-08-verkenning-oude-nuc-my815-paxton.md](../bronnen/2026-12-08-verkenning-oude-nuc-my815-paxton.md),
samengesteld door Losseny via TeamViewer (alleen gekeken, niets gewijzigd), plus zijn aanvullingen in de sessie met Claude
op 8 december 2026. TeamViewer werkte weer nadat het aan boord was bijgewerkt (*waarschijnlijk*; zie §2g).

| Onderdeel | Aangetroffen | Gevolg |
|---|---|---|
| Computernaam | `MY815-Paxton` | Klopt met de IT-documentatie |
| Windows | Windows 11 Pro 26H2 (build 26300.9974) | De compatibiliteitspagina van Paxton (§2f) noemt 22H2 tot en met 24H2; 26H2 staat er niet op, maar Net2 draait er nu wel op |
| Netwerk | Vast adres `10.1.33.80`/24, gateway `10.1.33.254`, DNS `10.1.12.10` en `10.1.12.11`; wifi niet verbonden | Klopt met de documentatie (C-3 voor deze NUC). De nieuwe NUC krijgt bij de overstap dezelfde instellingen |
| Net2 | **Versie 6.00.7619.6120, Net2 Lite** | Lite: geen licentie over te zetten. V6: nieuwer dan V5, dus geen Paxton-support nodig voor de import (§2f). Op de nieuwe NUC **precies deze versie** installeren |
| Diensten | Net2 Service, Net2 Client Service en Net2 CrewBoard Service draaien (automatisch). SQL Server (NET2) draait, maar staat op **handmatig**; SQL Server Agent (NET2) uit | Net2 werkt. Start de oude NUC opnieuw op, dan start de database niet vanzelf. Nu niets aan veranderen |
| Gebruikers en deuren | 42 gebruikers, 2 deuren | — |
| Controllers (TCP/IP Nodes) | 2 Net2 plus, beide aangevinkt, firmware up-to-date: `10.1.33.85` = MAC `00-0B-D6-4A-69-F6`; `10.1.33.86` = MAC `00-0B-D6-51-B4-EA` (via ping en `arp -a`, Losseny, 8 december 2026) | Klopt met de documentatie (C-2). Geen derde controller: de "MEC" bestaat *waarschijnlijk* niet |
| Stand van de deuren in Net2 | Status en voeding (PSU) "OK"; de deuren staan op **"open"** (gezegd door Losseny, 8 december 2026) | Controllers online. Wat "open" hier precies betekent (deur open, of slot ontgrendeld door een tijdzone): [onbekend]; navragen of in Net2 nakijken |
| Commissioning Mode | Optie niet gevonden | "Create copy" is beschikbaar; volgens APN-1166 is die grijs als het systeem is vastgezet. Dus *waarschijnlijk* niet vastgezet |
| Automatische back-ups | Mappen in `C:\Net2 Access Control\Backup` (Net2, Net2Events, Net2Archive, Reports en de systeemdatabases), laatst 7 december 2026 02:00 | Er draait een dagelijkse back-up. Een eigen "Create copy" blijft nodig vóór de eerste handeling (besluit Losseny) |
| Schijf | 26,9 GB vrij van 118 GB | Genoeg voor een kopie van de database |
| Internet | Browser opent een website | — |
| Milestone | Geen koppeling | P-5 beantwoord: geen koppeling met Milestone |

**Nog niet gezien:** de TeamViewer-versie op deze NUC (voor het TeamViewer-ticket, zie
[../../../intern/teamviewer/teamviewer.md](../../../intern/teamviewer/teamviewer.md)).

## 2i. Verkenning van de nieuwe NUC (8 december 2026)

*Bron:* gezegd door Losseny in de sessie met Claude, 8 december 2026, na het kijken via TeamViewer (niets gewijzigd).

| Onderdeel | Aangetroffen | Gevolg |
|---|---|---|
| TeamViewer | 15.84.7 | Al bijgewerkt (SER-887) |
| Windows | Windows 11 Pro 24H2 (build 26100), 64-bits | Staat op de compatibiliteitslijst van Paxton (§2f); de oude NUC (26H2) niet |
| Netwerk | IP-adres `10.1.33.120`, gateway `10.1.33.254` (VLAN 33). ~~DHCP of vast: [onbekend]~~ **vast adres**, DHCP uit (Losseny, 8 december 2026). Hostnaam: [onbekend] | In hetzelfde VLAN als de oude NUC en de controllers. Bij de overstap wordt het vaste adres handmatig `.80` (§2c) |
| Bereikbaarheid | Ping naar `.80` (oude NUC), `.85` en `.86` (controllers) lukt | De nieuwe NUC ziet alles wat hij nodig heeft |
| Software | Geen Net2, Paxton of SQL Server | Schone machine; Net2 6.00.7619 kan er vers op (APN-1071: dezelfde versie als de oude) |
| Schijf | 441 GB vrij van 475 GB | Ruim voldoende |
| Internet | Werkt | Nodig voor de download van Net2 |

**Stand na beide verkenningen** (*Gevonden*, Claude, 8 december 2026): fase 0 is af, op DHCP en de hostnaam van de nieuwe NUC
na (DHCP inmiddels bekend: vast adres). Volgende stap volgens §2e fase 1: de back-up van de Net2-database op de oude NUC (Create copy) en een kopie van de NUC
af, daarna Net2 6.00.7619 op de nieuwe NUC. De installer van precies die versie moet nog gezocht worden: [onbekend].
