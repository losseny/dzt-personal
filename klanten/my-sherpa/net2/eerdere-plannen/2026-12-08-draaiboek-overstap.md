# MY Sherpa, eerder plan: draaiboek overstap

> **Status:** vervangen (niet meer uitvoeren). De laatste plannen: [update naar v7](../plan-update-naar-v7.md) en
> [verhuizing naar de nieuwe NUC](../plan-verhuizing-nieuwe-nuc.md).
>
> Afgesplitst van [my-sherpa.md](../../my-sherpa.md) op 16 december 2026; daar staat welk §-nummer in welk bestand
> staat. De tekst hieronder is ongewijzigd.

## 2j. Draaiboek overstap Net2 naar de nieuwe NUC (stand 8 december 2026)

*Opgesteld door Claude op verzoek van Losseny ("ik wil nu een volledig plan opstellen"), 8 december 2026.* Gebaseerd op de
verkenningen (§2h, §2i), de procedure van Paxton APN-1071 (§2f) en de besluiten van Losseny en Dennie. **Voorstel, tot
Losseny het vaststelt.** Vervangt §2e.

### Uitgangspunten (besloten)
- **Eerst een back-up, vóór elke handeling** (besluit Losseny, 6 december 2026).
- **Zelfde versie op de nieuwe NUC, database importeren, pas daarna eventueel upgraden** (§2g; klopt met APN-1071).
- **Overstap op een avond**, niet op vrijdag (Dennie, B28). Een avond in Nederland is middag aan boord.
- **Nooit twee servers tegelijk** met de controllers (APN-1071: eerst uitvinken op de oude).
- **De oude NUC blijft ongewijzigd bewaard** als terugvaloptie.
- Uitvoering: Losseny en Jona; Dennie leiding (B28). Aan boord iemand die een deur test en kan herstarten.

### Wat we weten
| | Oude NUC (§2h) | Nieuwe NUC (§2i) |
|---|---|---|
| Naam | MY815-Paxton | [onbekend] |
| Windows | 11 Pro 26H2 | 11 Pro 24H2, 64-bits |
| Adres | `10.1.33.80`/24 vast, gateway `.254`, DNS `10.1.12.10` en `.11` | `10.1.33.120` vast, gateway `.254` |
| Net2 | 6.00.7619.6120, **Lite**, 42 gebruikers, 2 deuren | niets geïnstalleerd |
| Controllers | `.85` en `.86` (Net2 plus), online | bereikbaar met ping |
| Let op | SQL Server (NET2) staat op handmatig starten | 441 GB vrij; internet werkt |

### Open punten die het plan kunnen stoppen
| # | Punt | Waarom belangrijk | Hoe oplossen |
|---|---|---|---|
| O-1 | **Installatieprogramma van Net2 6.00.7619** | APN-1071 eist dezelfde versie; een oude versie staat waarschijnlijk niet op de site van Paxton | Zoeken op de oude NUC (Downloads, `C:\Net2 Access Control`, installatiebestanden); anders Paxton-support of de leverancier |
| O-2 | **Draait Net2 6.00 op Windows 11 24H2?** | De compatibiliteitspagina van Paxton (§2f) geldt voor de huidige versie, niet voor V6 | Vragen bij Paxton-support; of na de import direct upgraden (zie fase 3) |
| O-3 | **"Deuren staan op open"** in Net2 (§2h) | Moet je weten vóór de overstap: open door een tijdzone, of een probleem? | Nakijken in Net2 (deureigenschappen, tijdzones) of vragen aan boord |
| O-4 | Hostnaam van de nieuwe NUC | Voor de documentatie | `ipconfig /all` |

### Fase 1: voorbereiden (overdag, geen invloed op de deuren)
1. **O-1 en O-3 oplossen.** Zonder het installatieprogramma van 6.00.7619 gaat het plan niet verder.
2. **Afspraak met de boot** (WhatsApp-groep): een avond (Nederlandse tijd) waarop iemand aan boord bij beide deuren met een
   tag kan testen en de NUC's kan herstarten. De bemanning laten weten dat Net2 tijdens de overstap even niet beheerd kan
   worden; de deuren werken *waarschijnlijk* door op wat de controllers al weten (§2f).
3. **Net2 6.00.7619 installeren op de nieuwe NUC** en één keer starten. **Niets importeren en geen controllers toevoegen**
   (tab TCP/IP Nodes blijft leeg). Nagaan dat de diensten van Net2 en SQL Server (NET2) op **automatisch** starten staan.
4. **Ga of geen ga** (op de dag van de overstap, eind van de middag), alleen door als: O-1 opgelost, Net2 staat op de
   nieuwe NUC, iemand aan boord is beschikbaar, Jona doet mee, en TeamViewer werkt naar beide NUC's.

### Fase 2: de overstap (avond)
| Stap | Waar | Wat |
|---|---|---|
| 2.1 | Oude NUC | **Back-up:** Server Configuration Utility > Database > **Create copy** (`Net2Database.zip`; herstart de Net2-diensten). Kopie naar de nieuwe NUC én een kopie buiten het schip (DZT) |
| 2.2 | Oude NUC | Tab **TCP/IP Nodes**: `.85` en `.86` **uitvinken**. Net2 en de Net2-server sluiten |
| 2.3 | Nieuwe NUC | Net2 en de Net2-server sluiten. `Net2Database.zip` in `C:\Net2 Access Control`. Server Configuration Utility > Database > **Import copy** |
| 2.4 | Oude NUC | Adres van `.80` naar een tijdelijk vrij adres (vooraf met ping nagaan dat het vrij is). TeamViewer komt via internet terug |
| 2.5 | Nieuwe NUC | Adres van `.120` naar **`10.1.33.80`**/24, gateway `10.1.33.254`, DNS `10.1.12.10` en `10.1.12.11` |
| 2.6 | Nieuwe NUC | Net2 starten; nagaan: 42 gebruikers, 2 deuren. Tab TCP/IP Nodes: `.85` en `.86` toevoegen (Detect of Add) en aanvinken. Staan de controllers online? |
| 2.7 | Aan boord | **Test:** met een tag aan beide deuren; de gebeurtenis verschijnt in Net2. Daarna een testtag toevoegen en weer intrekken, en kijken of dat aankomt |
| 2.8 | | **Terugdraaien** als de controllers na 30 minuten niet online zijn of de test mislukt: nieuwe NUC terug naar `.120` en Net2 stoppen; oude NUC terug naar `.80`, eerst **SQL Server (NET2) starten** (staat op handmatig), dan Net2, `.85` en `.86` weer aanvinken; test herhalen |

### Fase 3: afronden (volgende werkdag)
1. **Oude NUC bewaren**: Net2 uit, op het tijdelijke adres of van het netwerk, **niets wissen**. Hoe lang, en wat daarna:
   vragen aan de CTO (*voorstel*: twee weken).
2. **Vastleggen**: wat er gedaan is in SER-849, de IT-documentatie bijwerken (nieuwe NUC op `.80`, controllers, versies),
   uren boeken, Dennie op de hoogte.
3. **Later, apart**: Net2 bijwerken naar een nieuwere versie (afhankelijk van O-2); de oude NUC afvoeren.

### Wie doet wat
| Wie | Rol |
|---|---|
| Losseny | Regie, oude NUC (back-up, uitvinken, adres), vastleggen |
| Jona | Nieuwe NUC (installatie, import, adres, controllers) |
| Bemanning (via de groep) | Deuren testen met een tag; herstarten als de verbinding wegvalt |
| Dennie | Op de hoogte; keuze als er iets misgaat |
