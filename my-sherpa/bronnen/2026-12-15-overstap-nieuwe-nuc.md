# Bron: overstap van Net2 v7 naar de nieuwe NUC, MY Sherpa, 15 december 2026 (verloop per stap)

- **Wat het is:** het verloop van fase M1 van het plan (§2t in [../my-sherpa.md](../my-sherpa.md)), per stap aangevuld.
- **Gedaan door:** Losseny, via TeamViewer vanaf de kantoor-pc, dinsdag 15 december 2026, vanaf ongeveer 13:30; aan boord
  de CTO, later de chief engineer (de CTO ging naar een training). Vastgelegd door Claude.
- **Besluit Losseny, 15 december 2026:** *"proefimport is niet nodig laten we gelijk gewoon de import doen"*; wel de
  firewallregel vooraf (voorstel Claude).
- **Schermafdruk:** [2026-12-15-overstap/nieuwe-nuc-nodes-1430.jpg](2026-12-15-overstap/nieuwe-nuc-nodes-1430.jpg) (14:30,
  nieuwe NUC). Geen TeamViewer-ID in beeld.

## Verloop

| Stap | Wat | Uitkomst | Bron |
|---|---|---|---|
| Veilig | Nieuwe NUC: firewallregel "DZT blokkeer ACU tot overstap" (uitgaand naar `.85` en `.86` blokkeren) | Enabled True, Outbound, Block, Profile Any; `Test-NetConnection 10.1.33.85 -Port 10001`: **TcpTestSucceeded False** | uitvoer geplakt door Losseny |
| M1.1 | Oude NUC: Create copy (v7) | `Net2Database-v7-2026-12-15.zip` (naam voorgesteld door Claude; gebruikte naam [onbekend]), **47,09 MB**, even groot op de oude NUC, de nieuwe NUC en kantoor | gezegd door Losseny: *"overal even groot"* |
| M1.5 | Nieuwe NUC: Import copy | klaar; 44 gebruikers, 14 Triggers and Actions, v7 7.0.16916.3243 | gezegd door Losseny: *"alles klopt"* |
| M1.2 | Oude NUC: beide nodes uitgevinkt, Apply, herstart | beide deuren rood kruis op de oude NUC | gezegd door Losseny |
| M1.3 | Oude NUC: Net2 Service en Net2 Client Service **gestopt en uitgeschakeld**; SQL blijft | gedaan | gezegd door Losseny: *"diensten staan uit"* |
| M1.4 | Vrij adres gezocht met ping en `arp -a` (voorstel Claude); **oude NUC naar `10.1.33.121`**, daarna **nieuwe NUC naar `10.1.33.80`** (masker /24, gateway `.254`, DNS `10.1.12.10` en `.11`) | beide op hun nieuwe adres, TeamViewer weer verbonden | gezegd door Losseny: *"121 is vrij"*, *"beide nuc's staan op hun nieuwe adres"* |
| M1.6 | Nieuwe NUC: firewallregel weg, diensten op Automatisch, nodes `.85` en `.86` aangevinkt, Apply, herstart | `.85`: Up to date, firmware **6.01**; `.86` eerst "Unknown", daarna **Up to date**. Net2 Access Control meldde "Connection to server lost" door de herstart (verwacht) | schermafdruk 14:30; Losseny |
| M1.7 | Net2 Access Control op de nieuwe NUC | **beide deuren groen vinkje** | gezegd door Losseny |
| M1.8 | Testen aan boord | de CTO zit in een training; de **chief engineer** test (bericht hieronder). Uitkomst: [onbekend] | |

**WhatsApp aan de chief engineer** (opgesteld door Claude, verstuurd door Losseny):

> Hi! I've just moved the door access system (Paxton) to the new server, and both crew doors are back online. Could you help me test? Please arm the system with the Crestron and check both crew doors lock, then try a tag on each door and the exit buttons, and disarm again to check the doors open freely. Let me know what you see.

**Niet vastgelegd vóór de overstap:** of de SQL-dienst op de nieuwe NUC op Automatisch staat (gevraagd in M1.6, niet apart
bevestigd).
