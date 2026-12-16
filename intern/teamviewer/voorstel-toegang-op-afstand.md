# Intern: voorstel voor betrouwbaardere toegang op afstand (naast TeamViewer)

**Stand:** 11 december 2026; **voorstel, geen besluit.** Het besluit ligt bij Dennie (keuze, kosten, afspraken met klanten).
**Opgesteld door:** Claude, op verzoek van Losseny (11 december 2026: *"heb je geen goede ideeen voor de teamviewer probleem
in het algebemeen"*, *"mijn vraag was meer of er betrouweder manieren zijn voor remote acces"*, *"1 en 2 lijken me best goed"*,
*"ja leg het vast"*).

**Waarom dit bestand bestaat:** TeamViewer valt bij klanten vaker weg en de oorzaak is nooit onderzocht (gezegd door Losseny,
11 december 2026). Op 11 december 2026 had Losseny geen toegang tot de oude NUC van de MY Sherpa tot de CTO aan boord was,
midden in de voorbereiding van de update van Net2 en Entry ([../../klanten/my-sherpa/net2/eerdere-plannen/2026-12-11-plan-6-09.md](../../klanten/my-sherpa/net2/eerdere-plannen/2026-12-11-plan-6-09.md) §2p).
Eerder: "toegang geblokkeerd" op beide NUC's van de Sherpa op 7 december 2026 (§2g daar) en de ronde TV-2026-1017
([teamviewer.md](teamviewer.md)).

Alles hieronder is **algemene kennis, niet gecontroleerd** voor de klanten van DZT.

## 1. Wat TeamViewer goed doet en waar het tekortschiet

| Voordeel | Nadeel |
|---|---|
| Geen aanpassing in het netwerk van de klant (verbinding naar buiten, geen poorten, geen VPN); de IT-partij hoeft meestal niets goed te keuren | Eén weg: valt TeamViewer weg, dan is er geen toegang |
| Toegang tot één computer, niet tot het hele netwerk; klanten vinden dat vaak veiliger | Afhankelijk van de servers, versies en blokkades van TeamViewer (zoals na TV-2026-1017) |
| Makkelijk voor de klant (ID en code, meekijken) | Alleen op die ene computer; werk dat "in hetzelfde netwerk" moet (zoals Paxton Entry: lokaal, zelfde VLAN, IPv6) lukt alleen als die computer in het goede netwerk zit |
| Je ziet het scherm: handig voor programma's met alleen een grafische interface (Net2, Entry Configuration Utility) | |

## 2. Het voorstel (opties 1 en 2; Losseny: "lijken me best goed")

1. **Mesh-VPN naar het netwerk van de klant** (bijvoorbeeld Tailscale, ZeroTier, WireGuard): een programma op één computer aan
   boord; daarna werkt DZT alsof het in het netwerk zit (Remote Desktop, webpagina's van apparaten, PowerShell). Gemaakt voor
   lastige verbindingen (satelliet, 4G); maakt zelf opnieuw verbinding.
2. **Een vaste springplank per klant:** één computer in het netwerk van de klant die altijd aanstaat, met de VPN (of
   TeamViewer). Daarvandaan de andere apparaten. Bij de Sherpa noemt de IT-documentatie de Milestone-server (10.1.33.15) en de
   CCTV-NUC's (10.1.33.70 tot .72) al als springplank.

**Opzet** (voorstel): voor Care-klanten, waar DZT vaak moet inloggen, de springplank met VPN als hoofdweg; TeamViewer als
tweede weg of voor sessies waarbij de klant meekijkt.

**Niet gekozen, ter informatie:** een RMM-agent (bijvoorbeeld NinjaOne, Datto RMM, N-able) waarmee je zonder schermsessie
diensten herstart of scripts draait; een reservelijn (4G-router met VPN; Intel vPro/AMT als een computer dat heeft). Een ander
schermprogramma (AnyDesk, Splashtop) heeft hetzelfde zwakke punt als TeamViewer.

## 3. Waar rekening mee te houden

- **Toestemming:** op een schip beheert vaak een eigen IT-partij het netwerk (bij de Sherpa: Yacht Living Solutions). Een VPN
  of springplank vraagt hun akkoord, per klant.
- **Dennie** schreef op 8 december 2026 "geen vaste tweede ingang per klant"; dat ging over de TeamViewer-update
  ([mail/2026-12-08-teamviewer-regie-dennie-en-edwin.md](mail/2026-12-08-teamviewer-regie-dennie-en-edwin.md)). Of dat ook
  als algemene werkwijze geldt: [onbekend], vragen aan Dennie.
- **Kosten en licenties:** [onbekend]; niet uitgezocht.
- **Verwant:** het idee dat Neryx bewaakt of TeamViewer werkt ([../../development/neryx/taken.md](../../development/neryx/taken.md), "Ideeën voor later").

## 4. Open vragen

| # | Vraag | Aan wie |
|---|---|---|
| TA-1 | Wat gebeurt er als TeamViewer wegvalt: apparaat offline in de lijst, online maar geblokkeerd, of weggevallen tijdens een sessie? Per keer noteren | Losseny en het team |
| TA-2 | Bij welke klanten valt het vooral weg (schepen, land)? | Losseny |
| TA-3 | Zijn de computers gekoppeld aan een TeamViewer-bedrijfsaccount van DZT, of loggen we in met ID en wachtwoord? | Losseny of Dennie |
| TA-4 | Wil Dennie een VPN met springplank als hoofdweg voor Care-klanten? | Dennie |

## Logboek

- **11 december 2026** (Losseny: "ja leg het vast"; Claude schreef): eerste versie.
