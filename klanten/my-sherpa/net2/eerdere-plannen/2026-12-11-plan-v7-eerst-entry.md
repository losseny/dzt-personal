# MY Sherpa, eerder plan: v7, eerst Entry

> **Status:** vervangen (niet meer uitvoeren). De laatste plannen: [update naar v7](../plan-update-naar-v7.md) en
> [verhuizing naar de nieuwe NUC](../plan-verhuizing-nieuwe-nuc.md).
>
> Afgesplitst van [my-sherpa.md](../../my-sherpa.md) op 16 december 2026; daar staat welk §-nummer in welk bestand
> staat. De tekst hieronder is ongewijzigd.

## 2r. Het geldende plan voor 11 december 2026 (v7, eerst Entry), stand rond 13:50

**Vervangen rond 17:15 door §2s.** Hieronder de geschiedenis en de details per stap.

*Opgesteld door Claude op verzoek van Losseny ("laten we weer kijken naar de hele plan", "ja zet het in het dossier").
**Dit is het geldende plan**; §2p en §2q blijven staan als geschiedenis en als bron. Bronnen: §2q (besluit v7, de CTO,
Paxton 13:19), §2p (K- en U-stappen), het runbook van Dennie (fase 6).*

### Fase A: klaarzetten

| | Stap | Wat je doet | Stand |
|---|---|---|---|
| [x] | K1 | Bericht aan de boot | verstuurd; de CTO kan aanwezig zijn |
| [x] | Code | De CTO test de code op een Entry-buitenpost en leest per toestel de firmware af | **werkt** (via het tandwiel, 14:18); paneel in gebruik op **2.18.6912** ([bron](../../bronnen/2026-12-11-whatsapp-entry-panelen-cto-en-dennie.md)); reservepaneel: wordt aangesloten (14:20), firmware [onbekend] |
| [ ] | Downloads | Net2 v7 (www.paxton.info/1438) en de Entry-utilities 2.19, 2.21, 3.0 SR5, 3.1 SR1 en de nieuwste (links in de mail van Paxton van 09:36) | **deels** (nagekeken door Claude, 14:05): Net2 6.07.13622 klopt met de SHA1-checksums van Paxton (de twee Redist-bestanden op de Mac uitgepakt als `Redist\...` in de naam: op de NUC in een submap `Redist` zetten); Net2 v7 7.00.16916.3243 compleet; Entry 2.19, 2.21, 3.0 SR5 compleet (Windows); **Entry 3.1 SR1 en 4.3 (de nieuwste) niet goed**: afgebroken download van de Mac-versie; opnieuw downloaden als Windows-versie |
| [ ] | Overzetten | De bestanden via TeamViewer naar de oude NUC | **loopt** (gezegd door Losseny, rond 14:35): op de kantoor-pc in `Documenten\net2\Net2Install` (6.07.13622.4566, 6.09.15829.4760, 7.00.16916.3243) en `Documenten\net2\EntryInstall` (2.19, 2.21, 3.0 SR5, 3.1 SR1, 4.3); naar de oude NUC in `C:\Users\admin\Downloads\DZT`. Daarna nakijken: handtekening Valid, Redist-submap bij 6.07 |
| [ ] | E0 | Op de oude NUC: welke apparaten via IPv6; hoeveel Entry-toestellen. Inloggen in de utility pas met de code | **deels**: twee panelen van hetzelfde type (één in gebruik, één reserve), geen binnenposten; paneel in gebruik op 10.1.33.122 (VLAN 33). Open: inloggen in de utility met de code |
| [ ] | K3 | Operator voor Net2 met System Engineer- of Supervisor-rechten | open; de CTO: "unsure about the net2 software inside the server" |
| [ ] | K4 | Nulmeting (Inventory, gebruikersexport) | open |
| [ ] | K5 | Schermafdrukken: Triggers and Actions, Configuration Utility | open |
| [ ] | K6 | CrewBoard | opnieuw bekijken: niet in gebruik (de CTO) en werkt niet met v7; wat er met de dienst gebeurt: niet besloten |
| [ ] | K7 | Entry en disarming nakijken | open |
| [ ] | K8 | Kopiëren van de NUC naar kantoor | open |
| [ ] | Dennie | Laten weten dat het v7 wordt (zijn akkoord van 11:56 was op 6.09) | open |

**Stand van fase A, 11 december 2026, rond 16:50** (lijst van Claude; gezegd door Losseny: "misschien is klaarzetten nog niet
helemaal klaar"):

| | Stap | Stand |
|---|---|---|
| [x] | K1, bericht aan de boot | gedaan |
| [x] | Code van Entry | werkt (de code van zes cijfers) |
| [x] | Downloads en overzetten | gedaan; alles Valid, Redist goed |
| [x] | E0 en B0 | gedaan |
| [x] | K3, wachtwoord Net2-operator "System engineer" | **gedaan** (gezegd door Losseny: "ik heb de wachtwoord al"); in de kluis, niet hier |
| [x] | K4, nulmeting | **gedaan** ([bron](../../bronnen/2026-12-11-nulmeting-voor-v7.md)): 44 gebruikers, 42 kaarten, 2 ACU's; zelfde registerfout als 9 december; **JSON voor Compare ontbreekt** (Test-Path False), CSV's van ACU's en gebruikers er wel: na v7 met de hand vergelijken; execution policy weer standaard. Voor later: de registerfout melden aan Dennie (stond al open sinds 9 december; of gemeld: [onbekend]) |
| [ ] | K5, schermafdrukken Triggers and Actions en Server Configuration Utility | niet gemeld |
| [ ] | K6, CrewBoard | dienst stoppen vóór U1; uitschakelen of niet: niet besloten |
| [ ] | K7, Entry en disarming | niet nagekeken |
| [ ] | K8, kopiëren naar kantoor | niet gemeld |
| [ ] | Dennie laten weten dat het v7 wordt | niet gemeld |
| [ ] | De CTO vragen hoe lang hij beschikbaar is (voor U5) | niet gevraagd |

### Fase B: Entry bijwerken (zodra de code werkt, met de CTO bij de toestellen)

1. Per toestel de firmware weten: dat bepaalt bij welke stap je begint. **Paneel in gebruik: 2.18.6912**, dus vijf stappen:
   2.19, 2.21, 3.0 SR5, 3.1 SR1, de nieuwste. **Reservepaneel: ook 2.18.6912** (14:31), maar met hetzelfde vaste adres
   (10.1.33.122): adresconflict. Beide bijwerken (besluit Dennie, 14:16). **Besluit Losseny:** eerst het paneel in gebruik, het
   reservepaneel daarna; tot dan het reservepaneel los (voorstel Claude). **De CTO, na 14:31:** reservepaneel losgekoppeld;
   paneel in gebruik bevestigd op 10.1.33.122, SIP registered. Manier voor het reservepaneel nog te kiezen. Na elke
   stap nakijken: SIP-status "registered" en bellen werkt.
2. De instellingen van elk toestel vastleggen. **Paneel in gebruik: gedaan** (B0, rond 15:35; [bron](../../bronnen/2026-12-11-entry-instellingen-voor.md)): ingelogd in de utility 2.18 (site "Default", de code van zes cijfers; die van vier cijfers werkt niet), paneel SHERPA [7356108] zichtbaar, zeven tabbladen vastgelegd, niets gewijzigd. Open: welke SIP-server het paneel gebruikt; welke controller bij "Control unit serial number" hoort; het bestand van het welkomstbeeld.
   **Stand:** B1 (2.18 naar 2.19) **gelukt** om 15:53 ([bron](../../bronnen/2026-12-11-entry-b1.md)): paneel op 2.19.8012, 10.1.33.122, SIP registered. ~~Open voor B1: test oproep en tag, instellingen vergelijken met B0.~~ Gedaan en klopt (Losseny); **B1 klaar**. **B2 (2.21), B3 (3.0 SR5) en B4 (3.1 SR1) klaar** ([bron](../../bronnen/2026-12-11-entry-b2-b4.md)); bij B4 kwam de melding pas later binnen; instellingen kloppen (Losseny). ~~Volgende: B5, de nieuwste (4.3).~~ **B5 (4.3) klaar**: paneel op 4.02.16916, SIP registered, utility "All devices are up to date", de CTO: alles werkt. Daarmee voldoet het paneel in gebruik aan de eis van Paxton (minimaal 3.0 SR4). **Volgende: fase C (Net2).** Mogelijk blokkerend: het wachtwoord van de Net2-operator "System engineer" (K3), [onbekend]. **Reservepaneel:** Paxton antwoordde om 16:42 (PX-7): bijwerken vanaf de **nieuwe NUC** kan (hetzelfde VLAN), met de utility op de oude NUC dicht (één pc tegelijk ingelogd); bij Details... **alleen het reservepaneel (7540789) aanvinken, nooit SHERPA [7356108]** (downgrade kan het paneel kapotmaken); tijdens de update IPv4 op het reservepaneel uit of een ander vrij adres (nooit twee keer 10.1.33.122); daarna terug op .122 en los als reserve (voorstel Claude). Nog niet gepland; het paneel in gebruik blijft in dienst (vraag van de CTO, rond 16:00). SIP-server op siteniveau: 10.1.44.20:5060 ([B0](../../bronnen/2026-12-11-entry-instellingen-voor.md)).
3. Per stap: de utility van die versie installeren op de oude NUC, inloggen met de code, alle toestellen bijwerken (één
   tegelijk, de CTO kijkt na), dan pas de volgende stap. Pad: 2.19, 2.21, 3.0 SR5, 3.1 SR1, de nieuwste (Paxton, 09:36 en 13:19).
4. Mislukt een toestel: opnieuw proberen; anders een factory reset en opnieuw instellen (Paxton, 12:06).

### Fase C: Net2 bijwerken (na fase B)

| Stap | Wat je doet |
|---|---|
| U1 | Create copy (6.00), nakijken dat SQL en Net2 weer draaien, de kopie van het schip af |
| U2 | De twee deuren (`.85`, `.86`) uitvinken in de Configuration Utility |
| U3 | 6.07.13622 installeren, nakijken (gebruikers, deuren) |
| U4 | **v7** installeren (de installer vraagt om de operator en herstarts; SQL naar 2022) |
| U5 | Met de CTO de deuren één voor één weer aanvinken (nieuwe firmware, niet onderbreken) |
| U6 | Per deur een tag testen (CrewBoard testen hoeft niet meer) |
| U7 | SQL op automatisch; nieuwe Create copy van v7 |

**Terugvallen:** mislukt U3 of U4, dan 6.00 terugzetten met de kopie van U1.

### Risico's
- TeamViewer valt weg, vooral bij de herstarts in U4 en bij de Entry-updates. Of de nieuwe NUC als springplank kan (Remote
  Desktop naar de oude): niet nagekeken.
- De code werkt niet: dan eerst Paxton vragen of een reset met het zwarte knopje de instellingen laat staan.

### Nog onbekend
~~Of de code werkt; hoeveel Entry-toestellen er zijn~~ (beantwoord 14:18, zie fase A). Nog onbekend: de firmware van het
reservepaneel; of de code ook werkt voor de utility; de operator voor Net2 (K3); wat er met de CrewBoard-dienst gebeurt; hoe
lang de CTO beschikbaar is; welke SIP-server het paneel gebruikt.
