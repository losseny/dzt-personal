# MY Sherpa, eerder plan: plan van aanpak met uitkomsten A1 en C1

> **Status:** vervangen (niet meer uitvoeren). De laatste plannen: [update naar v7](../plan-update-naar-v7.md) en
> [verhuizing naar de nieuwe NUC](../plan-verhuizing-nieuwe-nuc.md).
>
> Afgesplitst van [my-sherpa.md](../../my-sherpa.md) op 16 december 2026; daar staat welk §-nummer in welk bestand
> staat. De tekst hieronder is ongewijzigd.

## 2l. Plan van aanpak: van verkennen tot configureren (9 december 2026)

*Opgesteld door Claude op verzoek van Losseny ("laten we nu een duidelijk plan maken. van het verkennen tot het installen
tot het configeren"), 9 december 2026.* Volgt het runbook van Dennie (§2k,
[../../bronnen/2026-12-09-runbook-net2-migratie-nieuwe-nuc.md](../../bronnen/2026-12-09-runbook-net2-migratie-nieuwe-nuc.md); de
fasenummers van het runbook staan tussen haakjes). **Voorstel; de datums zijn een voorstel tot Losseny en de boot ze
vastleggen.** Het runbook en de scripts zijn nog niet in het veld getest (Dennie).

**Al gedaan:** verkenning oude NUC (7 december 2026, §2h), verkenning nieuwe NUC (8 december 2026, §2i), TeamViewer-map
MY-815-SHERPA (9 december 2026), runbook en scripts ontvangen en de scripts gelezen (9 december 2026).

### Fase A: verkennen en nulmeting (alleen kijken; 9 en 11 december 2026)
| # | Waar | Wat | Klaar als |
|---|---|---|---|
| A1 | Oude NUC | Diensten nakijken (alles Running, ook SQL Server (NET2)); daarna `DZT-Net2Migrate -Phase Inventory -Label OUD` en `DZT-Net2UserExport -AsSystem -OutFolder C:\DZT\Net2Migrate` (runbook 1.1, 1.2) | `inventory-OUD.json` en het log; 42 gebruikers, 2 ACU's |
| A2 | | Uitvoer van Inventory naar Dennie; hij loopt hem na (zijn verzoek) | akkoord Dennie |
| A3 | Oude NUC | Schermafdrukken: alle tabbladen Server Configuration Utility, Help > About, per deur (instellingen, open tijd, rooster, status "open"), toegangsniveaus, tijdzones, afdelingen, operators, controllers met serienummers (runbook 1.3) | map `C:\DZT\Net2Migrate\screenshots` compleet |
| A4 | Oude NUC | O-1: installatiebestand Net2 6.00.7619.6120 zoeken; TeamViewer-versie (SER-887) | gevonden, of niet |
| A5 | Nieuwe NUC | Hostnaam (O-4); switchpoort [onbekend]; Windows-updates en tijdzone | vastgelegd |

**Aandachtspunten uit het lezen van de scripts** (Gevonden, Claude, 9 december 2026, commit `a3c825e`):
- `DZT-Net2UserExport` schrijft standaard naar `C:\Backup`; het runbook en de fase Package verwachten `C:\DZT\Net2Migrate`.
  Daarom `-OutFolder C:\DZT\Net2Migrate` opgeven.
- *Waarschijnlijk* (niet getest): Inventory kan stoppen bij de export van de registersleutel `HKLM\SOFTWARE\Paxton Access`
  (bestaat *waarschijnlijk* niet op 64-bits Windows) door `2>$null` met `$ErrorActionPreference = 'Stop'` in Windows
  PowerShell 5.1. Die stap komt vóór het wegschrijven van de JSON. Herkenbaar aan `FOUT:` in het log; dan het log naar
  Dennie.
- De gebruikersexport bevat namen en kaartnummers: op de NUC laten, niet rondsturen.

### Uitkomst A1 (9 december 2026, rond 16:45)

*Bron:* [../../bronnen/2026-12-09-inventaris-oude-nuc-script-en-crewboard.md](../../bronnen/2026-12-09-inventaris-oude-nuc-script-en-crewboard.md).
Gevonden door Claude uit de uitvoer die Losseny plakte.

- **Inventory is gestopt bij de registerexport** (`FOUT: ERROR: The system was unable to find the specified registry key
  or value.`), zoals verwacht; **`inventory-OUD.json` is daardoor niet geschreven.** Het log zelf is compleet tot die
  stap. Melden aan Dennie, met een voorstel voor de fix (de registerexport alleen doen als de sleutel bestaat, of de
  melding van `reg.exe` niet als fout laten tellen).
- **Windows 10 Pro 22H2** (build 19045), niet Windows 11 26H2 zoals in §2h stond. ~~Windows 11 Pro 26H2~~ (gecorrigeerd
  9 december 2026, Claude, uit de inventaris; build 19045 is Windows 10).
- **Hostnaam `MY815-PAXTON`** [gecontroleerd]; het runbook noemde `MY815-Paxton001`.
- **Gebruikers 43 (alle actief), kaarten 41** volgens de database; in de Net2-client 42 (§2h). *Waarschijnlijk* telt de
  database een gebruiker mee die de client niet toont; nagaan met de gebruikersexport.
- **ACU's via TCP/IP: 2.** SQL Server 2012 Express (11.0.7507.2). Databases klein (Net2 17 MB, Net2Events 202 MB); de map
  `C:\Net2 Access Control` is 2,6 GB.
- ~~Zie de correctie in "Zijstap C1": Milestone komt *waarschijnlijk* mee met de installer van Net2.~~ (9 december 2026, Claude)
- **Milestone-software op de NUC:** XProtect Management Client 2022 R3, de Mobile Administrator Plug-in en "Milestone SDK
  3.5 Redistributable Paxton". *Waarschijnlijk* een koppeling tussen Milestone en Net2 (Paxton-plug-in); in §2h stond "geen
  Milestone-koppeling". **Nagaan** in Milestone (server `.15`) of daar een Net2-koppeling naar `.80` staat. Blijft de nieuwe
  NUC op `.80`, dan werkt die *waarschijnlijk* door.
- **Net2 CrewBoard Service** (`C:\Program Files (x86)\IntoAccess\Net2CrewBoard\`, product "Net2YachtCloud" 1.0.2.0,
  bestanden van 2018, configuratie gewijzigd 30 maart 2023): een koppeling van IntoAccess die via de OEM-bibliotheek van
  Paxton met Net2 praat ("Crewboard caller"). *Waarschijnlijk* stuurt hij gegevens uit Net2 naar CrewBoard van YachtCloud
  (aan- en afmelden van de bemanning); niet nagekeken. **Moet mee naar de nieuwe NUC** (map, dienst, configuratie), of
  opnieuw worden geïnstalleerd. Wie IntoAccess is en of er een installatiebestand is: [onbekend]. Vragen aan de boot en
  Dennie.
- **Gebruikersexport** gelukt: 49 rijen in `dbo.Users` (export telt alle rijen; Inventory alleen `UserID > 0`: 43; de
  client toonde 42), 39 met een kaart, 31 met een event in de laatste 90 dagen, 13 al meer dan 12 maanden niets of nooit
  (opruimen kan later, niet nu). *Waarschijnlijk* zijn de extra rijen systeemgebruikers. Compare gebruikt op beide NUC's
  hetzelfde script, dus de aantallen blijven vergelijkbaar. De CSV blijft op de NUC.
- **De klok van de oude NUC staat op de Amerikaanse oostkust** (het schema-bestand heet `...-1054` terwijl het in
  Nederland 16:54 was). De nieuwe NUC moet dezelfde tijdzone krijgen (E4).
- **De koppelingen (Milestone, CrewBoard) zijn nieuw voor het plan:** ze horen bij punt 3 van de lijst van Dennie
  ("integraties op de server"). Toevoegen aan fase B (navragen), C (installeren) en E (testen).

### Zijstap C1 op 9 december 2026: installatie op de nieuwe NUC mislukt (O-2)

*Bron:* de logs van de installer die Losseny naar zijn Mac haalde (`Net2_Access_Control_20261209115336.log`) en de
samenvatting van de SQL-installatie (`Summary.txt`), geplakt in de sessie. Gevonden door Claude, 9 december 2026.

- **O-1 opgelost:** het installatiebestand van Net2 6.00.7619.6120 stond op de oude NUC (`C:\Net2V6007619\...`; gezegd door
  Losseny). Gekopieerd naar de nieuwe NUC; de SHA256-hash klopt (Losseny).
- **O-4 opgelost:** de hostnaam van de nieuwe NUC is `PAXTON-SERVER`. De regio staat op **Australia** (letten op tijdzone
  en datumnotatie, E4).
- **O-2: Net2 6.00 installeert niet op Windows 11 24H2.** De installer begint aan SQL Server 2012 Express SP4 (32-bits);
  die stopt met `0x85940001`: *"Error while enabling Windows feature : MicrosoftWindowsPowerShellV2, Error Code :
  -2146498548"*. *Waarschijnlijk* bestaat PowerShell 2.0 niet meer in 24H2 (algemene kennis, niet nagekeken). De installer
  draaide alles terug: **Net2 en SQL staan er niet op**; alleen de Visual C++-runtime en de Log Collector bleven achter.
- **Correctie:** de installer van Net2 installeert standaard ook onderdelen voor **Milestone en Pelco**. "Milestone SDK
  3.5 Redistributable Paxton" op de oude NUC komt dus *waarschijnlijk* van de installatie van Net2, niet van een echte
  koppeling met Milestone. Nakijken op de Milestone-server blijft nuttig, maar minder dringend.
- **Opties** (*voorstel* Claude; besluit bij Dennie, eventueel na advies van Paxton): **A** eerst een nieuwere SQL Server
  Express (bijvoorbeeld 2019) met instance NET2, daarna Net2 6.00.7619 (zelfde versie; of Net2 6.00 met een nieuwere SQL
  werkt: [onbekend], vragen aan Paxton); **B** direct Net2 v7 met SQL 2022 en de V6-back-up importeren (werkt CrewBoard uit
  2018 met v7? [onbekend]); **C** eerst de oude NUC upgraden (runbook optie 2); **D** de nieuwe NUC met een oudere Windows.
  Voorkeur Claude: A, als Paxton het bevestigt. **Tot het besluit niets meer installeren.**
- **Besluit Dennie, 9 december 2026 (WhatsApp aan Losseny, letterlijk doorgegeven door Losseny):** *"Tja kijken of je
  dan maar de settings enzo kan overnemen + export data En import Op nieuwe versie Dan zet je die oude ff uit (Wanneer je
  dingen gaat omzetten en toevoegen)"*. Gelezen door Claude als: op de nieuwe NUC **meteen Net2 v7**, instellingen met de
  hand overnemen van de schermafdrukken, gegevens exporteren en in v7 importeren, de oude NUC uitzetten bij het omzetten.
  **Route A vervalt** (SQL 2019 was nog niet geïnstalleerd). Of "export data" de database (Create copy) of de CSV
  bedoelt: [onbekend]; *voorstel* Claude: eerst Import copy in v7 proberen, anders de gebruikers via de CSV.
  Aandachtspunten: werkt CrewBoard (IntoAccess, 2018) met v7 [onbekend, grootste risico]; blijft Lite gratis in v7
  [onbekend]; de geschiedenis van de events gaat bij de CSV-route niet mee; Compare werkt maar half (versies verschillen
  bewust). Nieuwe volgorde (*voorstel*): A3 afmaken; Net2 v7 op de nieuwe NUC (geen nodes, diensten op Handmatig);
  vragen aan Paxton op 10 december 2026; op de overstapavond import, instellingen, CrewBoard opnieuw, oude NUC uit,
  controllers koppelen, per deur testen.
- ~~**Besluit Losseny, 9 december 2026: route A** ("laten we A doen"), nog zonder bevestiging van Paxton of Dennie. Laag
  risico: de nieuwe NUC draait nog niets. Aandachtspunt (Gevonden, Claude, uit het log): de installer van Net2 is 32-bits en
  zoekt de SQL-instance in `SOFTWARE\Microsoft\Microsoft SQL Server\Instance Names\SQL`, *waarschijnlijk* in het 32-bits
  deel van het register; een 64-bits SQL 2019 staat daar *waarschijnlijk* niet. Dan met de hand een sleutel in
  `WOW6432Node` toevoegen. Eerst gewoon proberen.~~ (vervallen 9 december 2026: besluit Dennie hierboven)

### Fase B: afstemmen en beslissen (10 tot en met 11 december 2026)
| # | Met wie | Wat |
|---|---|---|
| B1 | Paxton (training 10 december 2026) | O-1: waar is 6.00.7619 te krijgen; O-2: draait 6.00 op Windows 11 24H2; blijft Lite Lite onder v7; kan 6.00 direct naar 7.0 |
| B2 | Dennie | Lukt O-1 niet: kiezen uit de drie opties van het runbook (Paxton levert; eerst in-place upgraden; schoon installeren en de 42 gebruikers opnieuw invoeren) |
| B3 | De boot (WhatsApp-groep) | Wat betekent "deuren op open" (O-3), gewenste toestand na de overstap; bestaat controller MEC (type, adres); andere werkplekken met de Net2-client; bevestigen dat de nieuwe NUC de oude vervangt; een **avond** in week 51 met iemand aan boord bij de deuren en bij de NUC of switch |
| B4 | Jona | Dezelfde avond beschikbaar |

**Poort A/B:** alleen verder als Dennie de inventaris goedkeurt, de installatieroute vaststaat en er een avond is afgesproken.

### Fase C: installeren op de nieuwe NUC (overdag vóór de avond; geen invloed op de deuren)
| # | Wat | Klaar als |
|---|---|---|
| C1 | Net2 6.00.7619.6120 Lite installeren als Administrator, SQL Express met instance NET2 (runbook 2.1). **Geen** TCP/IP-nodes detecteren | Help > About toont 6.00.7619.6120 Lite |
| C2 | SQL en de Net2-diensten op automatisch met herstelacties, Defender-uitzonderingen, slaapstand uit (runbook 2.2) | diensten draaien na een herstart vanzelf |
| C3 | Scripts in `C:\DZT\` | aanwezig |

### Fase D: de overstap (de afgesproken avond, met Jona en iemand aan boord)
| # | Waar | Wat (runbook) |
|---|---|---|
| D1 | | Bevriezen: vanaf nu geen wijzigingen in Net2; TeamViewer naar beide NUC's open (4.0) |
| D2 | Oude NUC | Net2-clients sluiten; **Create copy**; daarna direct nakijken dat SQL en Net2 weer draaien, anders starten; een event zien binnenkomen (1.4) |
| D3 | Oude NUC | `-Phase Package` eerst zonder, dan met `-Execute`; pakket naar de nieuwe NUC en een kopie buiten het schip (1.5) |
| D4 | Nieuwe NUC | Import copy; controleren: 42 gebruikers, 2 deuren, toegangsniveaus, tijdzones, operators (2.3) |
| D5 | Nieuwe NUC | `-Phase Inventory -Label NIEUW` en `-Phase Compare`: **GO of NO-GO** (3). Bij NO-GO stoppen; de oude NUC draait gewoon door |
| D6 | Oude NUC | TCP/IP-nodes uitvinken, Net2-diensten stoppen en op Disabled, adres naar `.81` (eerst pingen dat het vrij is) (4.1) |
| D7 | Nieuwe NUC | Adres naar `10.1.33.80`, DNS van de oude NUC overnemen (4.2) |

### Fase E: configureren en testen (dezelfde avond)
| # | Wat (runbook) |
|---|---|
| E1 | TCP/IP-nodes detecteren, `.85` en `.86` aanvinken; ACU's in een ander subnet en Wiegand overnemen van de schermafdrukken; Net2-server herstarten; `-Phase PingAcus` (4.3) |
| E2 | Per deur met de bemanning: bekende kaart opent en geeft een event; kaart zonder rechten wordt geweigerd; exit-knop en deurcontact; testgebruiker aanmaken, testen, verwijderen; deurstatus zoals afgesproken in B3 (5) |
| E3 | Gecontroleerde herstart van de nieuwe NUC: SQL, Net2 en de controllers komen vanzelf terug (5) |
| E4 | Automatische back-up van Net2 instellen (dagelijks, `C:\Net2 Access Control\Backup`), eerste back-up handmatig; tijd en tijdzone; andere Net2-clients naar `.80` (5) |

**Terugvallen** (binnen 15 minuten, tot de vrijgave): als een controller niet online komt, een deurtest faalt of Compare
NO-GO geeft. Stappen in het runbook, "Terugvalplan".

### Fase F: vrijgeven en opleveren (de werkdag erna)
- Vrijgave melden aan de boot; oude NUC uit of op `.81` zonder Net2-diensten, **niet wissen** (minstens 2 weken).
- Opleveringsdossier in SER-849: inventarissen, Compare, PingAcus, schermafdrukken, testresultaten per deur (de
  gebruikersexport niet in het ticket). Netwerkgegevens bijwerken. Uren boeken. Dennie op de hoogte.
- Afwijkingen van het runbook en problemen met de scripts aan Dennie melden; werkte het, dan het kennisartikel op getest.

### Fase G: later, apart
Upgrade naar Net2 v7 op een eigen avond, alleen als de klant het wil (runbook fase 6). Daarna pas de oude NUC afvoeren.

### Wie doet wat
| Wie | Rol |
|---|---|
| Losseny | Regie; fase A; afstemmen met de boot en Paxton; oude NUC op de avond |
| Jona | Nieuwe NUC: installatie, import, adres, controllers |
| Dennie | Inventaris nalopen; keuze bij O-1; bereikbaar op de avond |
| Bemanning | Deuren testen; herstarten als de verbinding wegvalt |
