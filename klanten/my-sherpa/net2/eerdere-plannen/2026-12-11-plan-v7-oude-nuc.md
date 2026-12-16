# MY Sherpa, eerder plan: oude NUC naar v7

> **Status:** vervangen (niet meer uitvoeren). De laatste plannen: [update naar v7](../plan-update-naar-v7.md) en
> [verhuizing naar de nieuwe NUC](../plan-verhuizing-nieuwe-nuc.md).
>
> Afgesplitst van [my-sherpa.md](../../my-sherpa.md) op 16 december 2026; daar staat welk §-nummer in welk bestand
> staat. De tekst hieronder is ongewijzigd.

## 2n. Plan voor vrijdag 11 december 2026: de oude NUC bijwerken naar v7

**Vervangen op 11 december 2026 door §2p** (6.09 in plaats van v7; iemand aan boord om 13:30 in plaats van 15:00). Zie ook §2o. Hieronder het plan zoals het op 10 december 2026 was.

*Besluit Losseny, 10 december 2026:* "morgen toch updaten laten we de plan bijwerken". *Opgesteld door Claude*, op basis van
de trainer (§2m), het stappenplan van Paxton
([../../../../intern/tools/paxton/bronnen/2026-12-10-paxton-software-updates-pagina-en-stappenplan.md](../../../../intern/tools/paxton/bronnen/2026-12-10-paxton-software-updates-pagina-en-stappenplan.md))
en het runbook van Dennie (§2k). Akkoord Dennie op de route: 10 december 2026 (§2m). **Voorstel van Claude:** op 11 december
2026 alleen de **update op de oude NUC**; de **verhuizing naar de nieuwe NUC later**, omdat er voor CrewBoard geen
installatiebestand is en het overzetten daarvan nog niet geregeld is. Na de update draait de Sherpa al op v7, op dezelfde
NUC, met CrewBoard op zijn plek.

### Voorwaarden: ga of geen ga (rond 14:00)
| # | Voorwaarde | Hoe | Zonder |
|---|---|---|---|
| G1 | **Het updatepad is bevestigd** (welke tussenversies van 6.00.7619 naar v7) | Antwoord van Paxton-support; vanaf 08:30 mail nakijken, om 10:00 nog niets: bellen (+31 76 3333 999) | **Geen update**, alleen voorbereiden |
| G2 | **De installatiebestanden zijn binnen** (tussenversies en v7) | Links van support of het Paxton Portal (installateurscode van DZT: [onbekend], vragen aan Dennie) | Geen update |
| G3 | **Iemand aan boord** tijdens de update, bij de deuren; belangrijke deuren kunnen mechanisch open | WhatsApp-groep, 's ochtends vragen; de boot ligt aan de oostkust (6 uur vroeger), dus vanaf 15:00 Nederlandse tijd | Geen update |
| G4 | **De boot weet** dat het systeem even "degraded" is (SH-13) | Zelfde bericht | — |
| G5 | **Vastgelegd:** de Triggers and Actions (SH-11), de schermafdrukken van A3, de werking van Entry en disarming (SH-12) | Ochtend | Geen update |
| G6 | **Het risico voor CrewBoard is geaccepteerd:** of CrewBoard met v7 werkt, is [onbekend] (Paxton: integraties kunnen na een update stoppen) | Losseny besluit, eventueel met Dennie; anders eerst het antwoord van Paxton op vraag 4 afwachten | Geen update |

### Ochtend: voorbereiden (raakt de deuren niet)
1. Paxton-support nakijken of bellen (G1); de installatiebestanden downloaden (G2).
2. Bericht in de WhatsApp-groep: het moment, iemand bij de deuren, "degraded" (G3, G4).
3. Op de oude NUC: de Triggers and Actions per regel openklikken en vastleggen (SH-11); de rest van A3 (About, deuren,
   toegangsniveaus, tijdzones, operators, controllers, CrewBoard Manager); in Entry kijken of er iets met disarming is (SH-12).

### De update op de oude NUC

*Bijgesteld op 10 december 2026* (Losseny: "ik wil de update morgen echt gedaan hebben"): **U1 tot en met U4 al vanaf
ongeveer 11:00**, zodra het updatepad en de bestanden er zijn; die stappen raken de deuren niet (controllers uitgevinkt,
deuren werken offline door; wel geen events en CrewBoard staat stil, "degraded"). Alleen **U5 tot en met U7 om 15:00**
(09:00 aan boord), met de bemanning bij de deuren. Terugvallen tijdens U3 of U4 kan zonder iemand aan boord.

| Stap | Wat | Klaar als |
|---|---|---|
| U1 | **De dienst Net2 CrewBoard stoppen.** Dan **Create copy** (6.00). Daarna nakijken dat SQL Server (NET2) en de Net2-diensten weer draaien (SQL staat op handmatig: zo nodig zelf starten). De zip en `C:\DZT\Net2Migrate` naar de kantoorserver kopiëren | de kopie staat ook buiten het schip. **Mislukt de kopie: stoppen** (Paxton) |
| U2 | Configuration Utility: "Activeer installateursmode" aan (tabblad Algemeen); op het tabblad TCP/IP `.85` en `.86` uitvinken, "Uitvoeren". In de client nakijken dat beide deuren offline staan | rode kruizen bij beide deuren; de deuren werken offline door |
| U3 | De tussenversies na elkaar installeren, als Administrator, over de bestaande versie heen. Na elke stap: Net2 start, 43 gebruikers, 2 deuren | elke tussenversie draait |
| U4 | Net2 v7 installeren (de installer kan om een operator met System Engineer-rechten en om herstarts vragen; SQL gaat naar 2017 en 2022 Express). Daarna: Help > About toont v7; gebruikers, deuren en Triggers and Actions staan er | v7 draait met alle gegevens |
| U5 | **Eén deur tegelijk weer aanvinken**, eerst de minst belangrijke, met de bemanning bij die deur (deur even open). De controller krijgt nieuwe firmware; **niet onderbreken** (niet herstarten, de stroom niet uitzetten). Daarna de tweede deur | beide deuren online |
| U6 | Testen: per deur een tag, events komen binnen; de dienst Net2 CrewBoard weer starten en aan boord vragen of CrewBoard werkt | alles werkt |
| U7 | SQL Server op automatisch zetten; de nachtelijke back-up nakijken; een nieuwe Create copy van v7 maken en buiten het schip bewaren | |

### Terugvallen
- **Mislukt U3 of U4:** Net2 verwijderen, 6.00.7619 opnieuw installeren (het installatiebestand hebben we; 6.00 installeert
  op Windows 10) en de kopie van U1 importeren; de controllers weer aanvinken.
- **Na U5 (nieuwe firmware):** of 6.00 de controllers dan nog aanstuurt, is [onbekend] (vraag 5 aan Paxton). Daarom U5
  pas als U4 helemaal goed is.

### Daarna (later, apart): de verhuizing naar de nieuwe NUC
Dezelfde v7 op de nieuwe NUC (Windows 11; of v7 daar ondersteund wordt, vraag 2 aan Paxton), Create copy en importeren,
CrewBoard overzetten (installatiebestand of map en dienst: uitzoeken), dan de deuren één voor één (fasen D en E van §2l).
