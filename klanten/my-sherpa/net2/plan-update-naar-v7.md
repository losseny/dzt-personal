# MY Sherpa, Net2: plan voor Entry en de update naar v7

> **Status:** uitgevoerd: Net2 op v7 op 14 december 2026, het reservepaneel op 15 december 2026 ([logboek](../logboek.md)).
>
> Afgesplitst van [my-sherpa.md](../my-sherpa.md) op 16 december 2026; daar staat welk §-nummer in welk bestand
> staat. De tekst hieronder is ongewijzigd.

## 2s. Het geldende plan, stand 11 december 2026 rond 17:15 (Entry klaar voor het paneel in gebruik, Net2 nog te doen)

*Opgesteld door Claude op verzoek van Losseny ("geef me de volledige plan nu", "ja zet het in het dossier"). **Dit is het
geldende plan**; §2r blijft staan als geschiedenis en voor de details per stap. Bronnen: §2r, de bronnen van 11 december 2026
in `bronnen/`, de antwoorden van Paxton (zie [../../../intern/tools/paxton/paxton.md](../../../intern/tools/paxton/paxton.md)).*

### Fase A: klaarzetten

| | Stap | Stand |
|---|---|---|
| [x] | K1: bericht aan de boot | gedaan |
| [x] | Code van Entry | werkt (de code van zes cijfers; in de kluis) |
| [x] | Downloads en overzetten | gedaan; alles Valid, Redist goed |
| [x] | K3: wachtwoord "System engineer" | gedaan (in de kluis) |
| [x] | K4: nulmeting VOOR-V7 | gedaan: 44 gebruikers, 42 kaarten, 2 ACU's; JSON ontbreekt, CSV's er wel ([bron](../bronnen/2026-12-11-nulmeting-voor-v7.md)) |
| [x] | K5: schermafdrukken Server Configuration Utility (alle tabbladen) en Triggers and Actions (elke regel) | **gedaan** 14 december 2026, 14:37 tot 14:55 (117 foto's, [bron](../bronnen/2026-12-14-net2-voor-k5.md)): 10 tabbladen, 14 regels; aangevuld 15:17 tot 15:22 (regel 8 en 11: B3 output 1 aan of uit; tweede node .86, serienummer 5354730; beide nodes vast IP, gateway .254). **Compleet** |
| [x] | K7: Entry en disarming nakijken (gaat mee met K5) | **gedaan**: geen Entry-koppeling in Net2; arm/disarm en brandalarm lopen via Triggers and Actions (Crestron, regels 1, 2, 9, 10, 13, 14) |
| [x] | K8: kopie oude NUC naar kantoor testen | **gedaan** 14 december 2026: testbestand via TeamViewer op de kantoor-pc ([bron](../bronnen/2026-12-14-k6-k8.md)) |
| [x] | K6: CrewBoard alleen stoppen, of ook uitschakelen | **besluit Losseny, 14 december 2026: uitschakelen.** Gedaan om 15:39: map gekopieerd naar `C:\DZT\`, dienst gestopt en op Disabled ([bron](../bronnen/2026-12-14-k6-k8.md)). Daarmee is ook het stoppen van CrewBoard in U1 gedaan |
| [x] | De CTO vragen hoe lang hij beschikbaar is (voor U5) | **gezegd door Losseny, 14 december 2026:** "cto weet ervan, hij is er tot laat vandaag" |
| [x] | Dennie laten weten dat het v7 wordt | gedaan (gezegd door Losseny, 14 december 2026: "dennie weet er al van") |

### Fase B: Entry

| | Wat | Stand |
|---|---|---|
| [x] | Paneel in gebruik: 2.18 > 2.19 > 2.21 > 3.0 SR5 > 3.1 SR1 > 4.3 | klaar: firmware 4.02.16916, SIP registered, alles werkt (de CTO) |
| [ ] | Reservepaneel (7540789, op 2.18) | later: vanaf de nieuwe NUC; utility op de oude NUC dicht; alleen het reservepaneel aanvinken; nooit downgraden; niet op .122 terwijl het andere paneel aangesloten is (Paxton, 16:42) |

### Fase C: Net2 van 6.00 naar 6.07.13622 en dan naar v7 (na fase A)

**Voorstel Losseny, 11 december 2026, vrijdagavond:** *"ik denk dat ik de update van net 2 maandag wil doen, want is nu vrijdag
avond als er nu iets mis gaat is er niet genoeg tijd"*. Fase C dus op **maandag 14 december 2026**, als de CTO akkoord is.
Gevraagd aan de CTO (WhatsApp, opgesteld door Claude; of verstuurd: [onbekend]):

> Thanks a lot for your help today! The intercom update is done and everything works. Would you be okay with us doing the door software (Net2) update on Monday instead of today? Then we have enough time if something comes up.

**Antwoord van de CTO** (WhatsApp, geplakt door Losseny): *"Sure yeah no worries. same time in the morning?"* **Besluit:**
fase C op **maandag 14 december 2026, de CTO aan boord om 07:30 hun tijd = 13:30 Nederlandse tijd** (zelfde tijd als 11 december).
Antwoord van Losseny (opgesteld door Claude, met de weekendwens van Losseny; verstuurd: [onbekend]):

> Yes, same time works great. Thanks, and have a great weekend!

**Voor maandag** (voorstel Claude): vóór 13:30 wat zonder de CTO kan (fase A, U1 tot en met U4); om 13:30 U5 en U6 met de CTO
bij de deuren; daarna U7. Of U1 tot en met U4 vóór 13:30 af zijn: [onbekend] (duur niet gemeten). Tot maandag: Entry op 4.02.16916 met Net2 6.00 (de CTO: alles werkt); reservepaneel los;
installatiebestanden staan klaar. K5, K7, K8 en K6 kunnen zonder risico vóór maandag.

| Stap | Wat je doet | Klaar als |
|---|---|---|
| U1 | De dienst CrewBoard stoppen. Create copy (6.00). Nakijken dat SQL Server (NET2) en de Net2-diensten weer draaien (SQL staat op handmatig: zo nodig zelf starten). De kopie naar kantoor. Mislukt de kopie: stoppen | de kopie staat buiten het schip |
| U2 | Server Configuration Utility: installateursmode aan, `.85` en `.86` uitvinken, "Uitvoeren"; in de client beide deuren offline | de deuren werken los door |
| U3 | 6.07.13622 installeren als administrator (`...\Net2Install\6.07.13622.4566\Setup.exe`); daarna: Net2 start, 44 gebruikers, 2 deuren | tussenstap draait |
| U4 | v7 installeren (`...\Net2Install\7.00.16916.3243\Net2Setup.exe`); de installer vraagt de operator System engineer en herstarts; SQL naar 2022, niet onderbreken; Help > About toont v7 | v7 draait met alle gegevens |
| U5 | Met de CTO bij de deuren: de deuren één voor één weer aanvinken, de minst belangrijke eerst; nieuwe firmware, niet onderbreken | beide deuren online |
| U6 | Per deur een tag; events komen binnen (CrewBoard testen hoeft niet) | alles werkt |
| U7 | SQL Server (NET2) op automatisch; nachtelijke back-up nakijken; nieuwe Create copy van v7 naar kantoor | nieuwe back-up |

**Terugvallen:** mislukt U3 of U4, dan Net2 verwijderen, 6.00.7619 opnieuw installeren en de kopie van U1 importeren. Na U5
niet zomaar meer (nieuwe firmware op de controllers). **Risico:** TeamViewer kan wegvallen bij de herstarts in U4.

### Fase D: afronden (na fase C)

1. Inventory en gebruikersexport met het label NA-V7; met de hand vergelijken met VOOR-V7 (JSON ontbreekt).
2. Vastleggen in dzt-personal, met foto's en uitkomst.
3. Dennie melden hoe het ging.
4. De werkwijze als handleiding op het portaal (taak uit de stand-up van 11 december 2026).
5. De execution policy na de scripts weer standaard (nakijken met `Get-ExecutionPolicy -List`).

### Later, apart

- Het reservepaneel bijwerken: ~~vanaf de nieuwe NUC~~ **na de migratie vanaf de oude NUC** (gezegd door Losseny, 14 december
  2026: *"de reservepaneel updaten kan ook met oude nuc als de migratie is gedaan"*). Dat is optie 1 van Paxton (16:42, PX-7):
  de utility 4.3 verwijderen, 2.19 opnieuw installeren, dan stap voor stap omhoog. Vanaf de nieuwe NUC kan ook (optie 2).
  Altijd: één pc tegelijk ingelogd, alleen het reservepaneel aanvinken, nooit downgraden, niet op .122 zolang het andere
  paneel is aangesloten.
- De verhuizing naar de nieuwe NUC (v7 op Windows 11: Paxton bevestigde Windows 11 alleen voor 6.09; eerst nakijken).
- De registerfout in DZT-Net2Migrate melden aan Dennie.
- De Paxton Entry App (aan, niet ingesteld): vragen of de klant die wil.
