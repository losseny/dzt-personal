# MY Sherpa, Net2: plan voor de verhuizing naar de nieuwe NUC

> **Status:** deels uitgevoerd: fase M1 klaar op 15 december 2026. Open uit fase M2: wat er met de oude NUC gebeurt
> ([logboek](../logboek.md)).
>
> Afgesplitst van [my-sherpa.md](../my-sherpa.md) op 16 december 2026; daar staat welk §-nummer in welk bestand
> staat. De tekst hieronder is ongewijzigd.

## 2t. Plan: Net2 v7 verhuizen naar de nieuwe NUC (voorstel, 14 december 2026)

*Opgesteld door Claude op verzoek van Losseny ("laten we nu alvast wat voorbereiden voor migratie naar v7"), 14 december
2026. **Voorstel**, nog niet besloten; datum met de CTO nog af te spreken. Bronnen: de verkenning van de nieuwe NUC (§2i),
zijstap C1 (9 december 2026), het runbook van Dennie ([bron](../bronnen/2026-12-09-runbook-net2-migratie-nieuwe-nuc.md)),
APN-1071 en het stappenplan van Paxton (§2f, [../../../intern/tools/paxton/paxton.md](../../../intern/tools/paxton/paxton.md)), de
update van 14 december 2026 (§2s, [bron](../bronnen/2026-12-14-fase-c-net2.md)).*

**Uitgangspunt:** de oude NUC (MY815-PAXTON, `.80`, Windows 10) draait sinds 14 december 2026 Net2 **v7 7.0.16916.3243**
(Lite). Paxton (APN-1071): op de nieuwe pc **dezelfde versie**, dan Create copy en Import copy. De trainer (10 december
2026): *"Version 7 is compatible with both Windows 10 and Windows 11"*; aanbevolen route was eerst op de oude NUC naar v7,
dan verhuizen (zo gedaan). De nieuwe NUC (`.120`, Windows 11 Pro 24H2, hostnaam PAXTON-SERVER, regio Australia) is schoon,
op de Visual C++-runtime en de Log Collector van de mislukte installatie van 9 december na. Besluit B28: de nieuwe NUC krijgt
het adres `.80`.

### Fase M0: voorbereiden (zonder risico, de oude NUC blijft gewoon draaien)

| | Stap | Wat je bereikt |
|---|---|---|
| [ ] | M0.1 Nakijken dat Net2 v7 op **Windows 11 24H2** draait: compatibiliteitspagina van Paxton, anders Paxton-support. De trainer zei Windows 10 en 11; Paxton-support bevestigde Windows 11 alleen voor 6.09 (PX-1). De installatie van 9 december liep vast op SQL 2012; v7 brengt SQL 2022 mee (gezien op de oude NUC) | zekerheid vóór de installatie |
| [x] | M0.2 Nieuwe NUC: tijdzone en regio gelijk aan de oude; Windows-updates | **14 december 2026:** tijd klopt (gezegd door Losseny: *"tijd klopt"*); **regio blijft Australia** en **geen Windows-updates** (besluit Losseny: *"regio laat ik zo, updates doe ik niet"*). Kanttekening Claude: Windows kan zelf herstarten; updates eventueel een week onderbreken |
| [x] | M0.3 Installer van v7 naar de nieuwe NUC; handtekening nakijken | **14 december 2026:** overgezet, Authenticode **Valid** (gezegd door Losseny: *"valid"*) |
| [x] | M0.4 v7 installeren op de nieuwe NUC; geen nodes, Net2-diensten op Handmatig en gestopt | **14 december 2026, rond 20:00: gedaan** (gezegd door Losseny: *"ja gedaan"*). Eerste inlogscherm "Log onto Paxton-server" vroeg voor System engineer een **e-mailadres** en een nieuw wachtwoord; volgens Dennie doet v7 een eenmalige 2FA (*"Version 7 does... One time 2FA"*, doorgegeven door Losseny). Ingevuld e-mailadres: [onbekend]. Het wachtwoord: in de kluis (niet hier). Details (versie in Help > About, TCP/IP Nodes leeg, diensten Handmatig) niet met foto bevestigd. **MV-1 beantwoord: v7 installeert en draait op Windows 11 Pro 24H2** |
| [x] | M0.5 De CTO vragen: een datum en tijd voor de overstap | **gevraagd** 14 december 2026 (WhatsApp hieronder): morgen, rond dezelfde tijd als vandaag. Antwoord: [onbekend]. Andere pc's met de Net2-client: geen, alleen de oude NUC (gezegd door Losseny, MV-2) |

### Proefimport (voorstel Claude, 14 december 2026; nog niet gedaan)

Kan vóór de overstap, als test van de Import copy (MV-4). De gegevens worden bij de overstap opnieuw geïmporteerd (M1.1, M1.5).

| | Stap | Wat je bereikt |
|---|---|---|
| [ ] | P1 Op de nieuwe NUC, PowerShell als administrator: `New-NetFirewallRule -DisplayName "DZT blokkeer ACU tot overstap" -Direction Outbound -RemoteAddress 10.1.33.85,10.1.33.86 -Action Block`; nakijken met `Get-NetFirewallRule -DisplayName "DZT blokkeer ACU*"` | de nieuwe NUC kan de controllers niet bereiken, wat de import ook doet |
| [ ] | P2 De kopie van v7 van 14 december 2026 van de kantoor-pc naar de nieuwe NUC (`C:\DZT\import\`) | de kopie staat klaar |
| [ ] | P3 Configuration Utility > Database > Import copy | de gegevens staan op de nieuwe NUC |
| [ ] | P4 Nakijken: 44 gebruikers, 14 Triggers and Actions, deuren rood kruis; staan .85 en .86 in TCP/IP Nodes, dan uitvinken | MV-4 beantwoord |
| [ ] | P5 Net2-diensten weer op Handmatig en gestopt; de firewallregel blijft tot de overstap (in M1.6 weghalen: `Remove-NetFirewallRule -DisplayName "DZT blokkeer ACU tot overstap"`) | de nieuwe NUC staat weer stil |

### Fase M1: de overstap (met de CTO aan boord)

| | Stap | Wat je bereikt |
|---|---|---|
| [ ] | M1.1 Oude NUC: Create copy (v7), naar de nieuwe NUC én naar kantoor | de laatste stand staat veilig |
| [ ] | M1.2 Oude NUC: beide TCP/IP-nodes uitvinken, Apply, herstart van de server (zoals U2). De CTO weet vooraf dat Triggers and Actions (Crestron, brandalarm) tot M1.7 niet werken | de oude server laat de controllers los |
| [ ] | M1.3 Oude NUC: Net2-diensten stoppen en op Uitgeschakeld; het adres `.80` vrijmaken (ander adres in VLAN 33, of de NUC uit; zie open vragen) | de oude NUC kan de controllers niet meer pakken |
| [ ] | M1.4 Nieuwe NUC: vast adres van `.120` naar `.80` (gateway `.254`, DNS `10.1.12.10` en `.11` zoals de oude). TeamViewer valt even weg en komt terug | de nieuwe NUC heeft het adres van de server |
| [ ] | M1.5 Nieuwe NUC: Net2-diensten starten; Configuration Utility > Database > **Import copy** met de kopie van M1.1 | de gegevens staan op de nieuwe NUC |
| [ ] | M1.6 Instellingen nalopen tegen K5 ([bron](../bronnen/2026-12-14-net2-voor-k5.md)): commissioning mode aan, Wiegand uit, HTML Reports, enzovoort. TCP/IP-nodes `.85` en `.86` toevoegen (Detect of Add) en aanvinken | de nieuwe server praat met de controllers |
| [ ] | M1.7 Controleren: Help > About v7, 44 gebruikers, 14 Triggers and Actions, beide deuren groen; SQL-dienst en Net2-diensten op Automatisch | v7 draait op de nieuwe NUC |
| [ ] | M1.8 Testen met de CTO: arm-en en disarm-en via de Crestron, tag op beide deuren, exitknop; events komen binnen | alles werkt |
| [ ] | M1.9 Nameting (Inventory met label NA-MIGRATIE en de gebruikersexport, in een eigen map) en vergelijken met NA-V7; Create copy van de nieuwe NUC naar kantoor | de verhuizing is aantoonbaar compleet |

**Terugvallen:** werkt het niet vóór het arm-en, dan de nieuwe NUC terug naar `.120` met de Net2-diensten uit, de oude NUC
terug op `.80`, diensten aan, nodes weer aanvinken (zoals U5). Daarom de oude NUC in M1.3 niet wissen.

### MFA bij de installatie van v7 op de nieuwe NUC

**Besluit Losseny, 14 december 2026:** *"mfa voor nu uitzetten toch dat mag de cto wel regelen"*: MFA bij de installatie van
v7 op de nieuwe NUC uitgelaten. **Aanvulling:** v7 vroeg bij het eerste inloggen wel een e-mailadres voor een eenmalige 2FA
(Dennie); hoe dat zich verhoudt tot "MFA uit": [onbekend]. Welke MFA precies: *waarschijnlijk* voor het inloggen van operators in Net2 (aanname Claude,
geen foto van het scherm). Gelijk aan de oude NUC, waar na de update zonder MFA werd ingelogd. **Na de verhuizing aan de
CTO voorleggen** (beveiligingskeuze van de klant); nakijken of MFA later in Net2 aan te zetten is.

### Entry bij de verhuizing

**Niets te migreren** (Claude, 14 december 2026, uit de antwoorden van de trainer, 10 december 2026: *"The Entry
configuration utility stores nothing, so there is nothing to export; Entry keeps working"* en *"In principe hoeft het niet
opnieuw gekoppeld te worden"*). De instellingen staan op de panelen. De Entry Configuration Utility 4.3 op de nieuwe NUC is
~~**optioneel**~~ **geïnstalleerd** op 15 december 2026 (besluit Losseny; ziet het paneel in gebruik, SIP Registered,
firmware 4.02.16916). Eén pc tegelijk ingelogd. Terugval als er toch iets wegvalt: de foto's van
B0 en het geëxporteerde adresboek (11 december 2026). Volgorde (gezegd door Losseny, 14 december 2026): eerst Net2, dan
Entry.

**WhatsApp aan de CTO, 14 december 2026** (opgesteld door Claude, aangepast op aanwijzing van Losseny, verstuurd door
Losseny):

> Thanks a lot for your help today! The Paxton update is done and everything is working on the new version. Paxton is also already installed on the new NUC.
>
> What's left is the switch itself: a fresh backup, move the doors over to the new NUC and test together like today. During the switch the doors keep working with tags, only the Crestron arm/disarm is off until it's done.
>
> Would tomorrow around the same time as today work?

### Fase M2: daarna

- Het reservepaneel bijwerken vanaf de oude NUC (gezegd door Losseny, 14 december 2026). Daarvoor moet de oude NUC in VLAN
  33 blijven (Entry via IPv6), met een ander adres dan `.80`, en de Net2-diensten uit.
- De oude NUC opruimen of uitzetten (Dennie, 9 december 2026: *"Dan zet je die oude ff uit"*), pas na het reservepaneel.

### Open vragen

| # | Vraag | Aan wie |
|---|---|---|
| ~~MV-1~~ | **Beantwoord 14 december 2026: ja, v7 installeert en start op de nieuwe NUC (M0.4).** Draait v7 op Windows 11 24H2 (M0.1)? **Nagekeken** (Claude via een hulpagent, 14 december 2026): niet eenduidig. De Nederlandse pagina ([software-compatibiliteit](https://www.paxton-access.com/nl/technische-support/software-compatibiliteit/)) zegt in de tekst dat "de huidige versie" werkt op Windows 10 64-bit en **Windows 11** (Home, Pro, Enterprise) en Server 2016 tot 2025, maar in de tabel staat bij **"v7 (SQL 2022)"** alleen Windows 10 (64-bit) aangevinkt. De Engelse pagina ([compatibility and support](https://www.paxton-access.com/systems/net2/access-control-software/net2-software-compatibility-and-support/)) noemt Windows 11 22H2, 23H2 en 25H2, **niet 24H2**, en niet per Net2-versie. v7 gebruikt SQL 2022 Express ("Het is niet mogelijk om een andere versie van SQL te gebruiken"); PowerShell 2.0 wordt nergens genoemd. ~~Open: navragen bij Paxton-support (PX-8)~~ **Besluit Losseny, 14 december 2026:** *"v7 werkt met windows 11 anders zoeken we het uit door het te installeren en dan zien we wel"*: M0.4 gewoon uitvoeren; lukt de installatie niet, dan alsnog Paxton (PX-8 in de wacht) | Losseny |
| ~~MV-2~~ | Zijn er andere pc's met de Net2-client? **Nee**, alleen op de oude NUC (gezegd door Losseny, 14 december 2026: *"het is alleen op de oude nuc"*) | Losseny |
| MV-3 | Wat gebeurt er met de oude NUC na M1: ander adres in VLAN 33 (nodig voor het reservepaneel) of uit? | Losseny, eventueel Dennie |
| MV-4 | Werkt Import copy van een v7-kopie in een verse v7-installatie zonder meer (zelfde versie, APN-1071)? | *waarschijnlijk* ja; bij twijfel Paxton-support |
| MV-5 | Moet Milestone of de Crestron iets weten van het adres van de Net2-server? De Crestron schakelt via de ingangen van de IO-boards (hardware), *waarschijnlijk* niet | de CTO |
