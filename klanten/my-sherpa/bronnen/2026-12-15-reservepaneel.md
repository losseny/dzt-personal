# Bron: het reservepaneel van Entry bijgewerkt, MY Sherpa, 15 december 2026

- **Wat het is:** het bijwerken van het reservepaneel (touchscreen, serienummer **7540789**) van firmware 2.18 naar 4.02.16916,
  vanaf de oude NUC (MY815-PAXTON, nu `10.1.33.121`); daarna de tests aan boord.
- **Gedaan door:** Losseny, via TeamViewer, dinsdag 15 december 2026, ongeveer 15:30 tot 16:30; aan boord de chief engineer
  (wisselde de panelen en testte). Vastgelegd door Claude. Berichten van de chief engineer geplakt door Losseny.
- **Werkwijze** (zie [2026-12-15-overstap-nieuwe-nuc.md](2026-12-15-overstap-nieuwe-nuc.md), laatste deel): optie 1 van
  Paxton (PX-7): op de oude NUC de utility 4.3 verwijderen, 2.19 installeren, dan stap voor stap omhoog; het reservepaneel op
  de aansluiting van het paneel in gebruik (zelfde IP-adres `.122`, dus wisselen); de utility op de nieuwe NUC dicht (één pc
  tegelijk). Gevolgd: [../../../intern/tools/paxton/werkinstructie-entry-firmware-bijwerken.md](../../../intern/tools/paxton/werkinstructie-entry-firmware-bijwerken.md).
- **Schermafdrukken** (oude NUC; op de achtergrond staat het bestand "Paxton Password" op het bureaublad, niet geopend):
  [information 15:58](2026-12-15-overstap/reservepaneel-information-1558.jpg),
  [operation 16:08](2026-12-15-overstap/reservepaneel-operation-1608.jpg).

## Verloop

| Stap | Wat | Uitkomst | Bron |
|---|---|---|---|
| Voorbereiding | Utility op de nieuwe NUC gesloten; op de oude NUC 2.19 geïnstalleerd | | gezegd door Losseny: *"utility op nieuwe nuc is dicht, 2.19 staat er ook op"* |
| Wissel | De chief engineer verving het paneel in gebruik door het reservepaneel op dezelfde aansluiting | de utility zag alleen **SHERPA [7540789]**: Touchscreen, naam en groep SHERPA | schermafdruk 15:58 |
| Test 2.18/2.19 | De chief engineer: *"Phone works. Will arm and test unlock."* en daarna *"Does not unlock doors."* | bellen werkt, ontgrendelen niet | WhatsApp |
| Operation | Reader 1, Control unit serial number **4876790** (controller `.85`, Crew Door MD), call timeout 60 s, door open time 7 s, group search mode aan; **gelijk aan het paneel in gebruik** (B0, 11 december 2026) | de instellingen zijn niet de oorzaak | schermafdruk 16:08 |
| 2.19, 2.21, 3.0 SR5, 3.1 SR1, 4.3 | Per stap de utility van die versie; alleen 7540789 aangevinkt | elke stap klaar | gezegd door Losseny |
| Test na 4.3 | De chief engineer: *"Test complete all ok."* | ontgrendelen werkt | WhatsApp |
| Terug | *"Original phone reconnected."* | het paneel in gebruik zit weer op de aansluiting | WhatsApp |

**Gevonden** (Claude, 15 december 2026): het reservepaneel belde op 2.19 wel maar ontgrendelde de deur niet; na 4.3 wel.
*Waarschijnlijk* is dat de eis van Paxton-support (11 december 2026): bij Net2 6.09 en nieuwer (ook v7) Entry minimaal op
**3.0 SR4**. Het bellen gaat via SIP en werkt los van Net2; het ontgrendelen loopt via de controller van Net2. Niet apart
getest op 3.0 SR5 (de test kwam pas na 4.3).

**Berichten aan de groep** (opgesteld door Claude, verstuurd door Losseny):

> Thanks for testing. The reserve panel is still on old firmware, which probably doesn't work with the new door system yet. I'm updating it now, it will restart a few times. I'll ask you to test the unlock again when it's done.

> Ready on my side. Could you swap them now? Unplug the current door phone and plug in the reserve panel in the same spot. Let me know when it's plugged in.

**Nagekeken na het terugwisselen:** op de nieuwe NUC staat SHERPA [7356108] weer op **Registered** (gezegd door Losseny,
15 december 2026: *"ja staat weer op registered"*).

**Nog open:** of de utility op de oude NUC gesloten is: [onbekend]; de
versie 4.02.16916 van het reservepaneel niet met een schermafdruk bevestigd; of het paneel in gebruik na het terugwisselen
bellen en ontgrendelen nog doet (*"all ok"* van de chief engineer ging *waarschijnlijk* over het reservepaneel).
