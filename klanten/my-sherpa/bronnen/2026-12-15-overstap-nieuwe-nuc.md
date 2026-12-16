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
| M1.8 | Testen aan boord door de **chief engineer** (de CTO zat in een training) | **Geslaagd:** arm-en met de Crestron sluit beide deuren; 3 kaartlezers en 2 exitknoppen werken; alarmen werken. Disarm-en: deuren weer open; tweede test *"Looks good"* | WhatsApp, geplakt door Losseny (hieronder) |

**WhatsApp aan de chief engineer** (opgesteld door Claude, verstuurd door Losseny):

> Hi! I've just moved the door access system (Paxton) to the new server, and both crew doors are back online. Could you help me test? Please arm the system with the Crestron and check both crew doors lock, then try a tag on each door and the exit buttons, and disarm again to check the doors open freely. Let me know what you see.

**Antwoorden van de chief engineer** (WhatsApp, geplakt door Losseny, 15 december 2026, letterlijk):

- *"Main deck door in and out ok. Waiting now for lower deck."*
- *"Yes. That is what I am testing now. The system is armed. Both doors locked. I have tested the exit button and card on one door. Now working on the second door."*
- *"3 card readers and 2 exit buttons working. Just going to test the actual alarms."*
- *"Entry and exit functioning. Alarms functioning."*

**Losseny aan de chief engineer daarna** (concept van Claude, verstuurd door Losseny): *"Perfect, thanks a lot for testing!
Could you confirm the system is disarmed again and the doors are open freely like this morning?"* Antwoorden:

- *"System is disarmed and doors have unlocked. I will test again in about 5 minutes. We have a class going on onboard and the alarms were beeping."*
- *"Looks good from the tests done."*

Daarmee is ook het disarm-en (regel 2) op de nieuwe server getest.

**M1.9:** Create copy op de nieuwe NUC gemaakt (gezegd door Losseny: *"heb ook de back up gedaan"*); naam, grootte en of hij
op kantoor staat: [onbekend].

**SQL-dienst op de nieuwe NUC:** op Automatisch (gezegd door Losseny: *"sql staat op automatisch"*).

**Gevonden** (Claude): de chief engineer telt **3 kaartlezers**; in de instellingen van 14 december 2026 stond per deur één
lezer "(In)". De derde is *waarschijnlijk* een lezer "(Out)" (Reader 2) aan één deur; nakijken in Net2.

**Uitkomst M1: de overstap is gelukt.** Net2 v7 draait op de nieuwe NUC (PAXTON-SERVER, `10.1.33.80`); de oude NUC
(MY815-PAXTON) staat op `10.1.33.121` met de Net2-diensten uitgeschakeld.

**De CTO:** geen apart bericht nodig; hij zit in de WhatsApp-groep en ziet de voortgang (gezegd door Losseny, 15 december
2026: *"cto zit in de groep dus hij ziet de voortgang ook"*).

**Nameting op de nieuwe NUC:** **wel doen** (besluit Losseny, 15 december 2026: *"nameting wel doen"*). Label NA-MIGRATIE,
vergelijken met NA-V7 ([2026-12-14-nameting-na-v7.md](2026-12-14-nameting-na-v7.md)). **Uitkomst: compleet** (44 gebruikers,
42 kaarten, 2 ACU's, export gelijk, events mee): [2026-12-15-nameting-na-migratie.md](2026-12-15-nameting-na-migratie.md).

## Afsluitend bericht in de WhatsApp-groep (15 december 2026)

Opgesteld door Claude, op aanwijzing van Losseny ingekort (*"iets korter en krachtiger"*), verstuurd door Losseny:

> Hi all, Paxton now runs on the new NUC with the latest version. Everything is tested and working. The old NUC no longer controls the doors. Next up is the spare intercom panel. Thanks for the help!

## Entry Configuration Utility op de nieuwe NUC (15 december 2026)

**Besluit Losseny, 15 december 2026:** *"ja ik wil het nu doen"* (voorstel Claude was: na het reservepaneel). Utility 4.3
geïnstalleerd op de nieuwe NUC; ingelogd op site Default met de engineer code (in de kluis).

| Wat | Gezien | Bron |
|---|---|---|
| Paneel | **SHERPA [7356108]** (het paneel in gebruik) | [schermafdruk 15:26](2026-12-15-overstap/entry-utility-sip-1526.jpg) |
| SIP | Panel extension 222, Status **Registered**; het wachtwoordveld is leeg | idem |
| Netwerk | IPv6 link-local actief; IPv4 vast `10.1.33.122`/24, gateway `.254`, DNS `10.1.12.10` en `.11`, "Address assigned ok" | [schermafdruk 15:27](2026-12-15-overstap/entry-utility-netwerk-1527.jpg) |
| Firmware, site-instellingen (SIP-account, adresboek) | 4.02.16916; SIP-account en adresboek aanwezig | gezegd door Losseny: *"klopt"* |

**Regel vanaf nu** (Paxton, één pc tegelijk): de utility niet tegelijk openen op de oude en de nieuwe NUC; op de nieuwe NUC
sluiten vóór het reservepaneel vanaf de oude NUC wordt bijgewerkt.

## WhatsApp-groep 15:17 tot 15:29 en het reservepaneel

Schermafdruk van Losseny ([whatsapp-1517-1529.jpg](2026-12-15-overstap/whatsapp-1517-1529.jpg)), letterlijk:

- Losseny, 15:17: *"oke! Paxton now runs on the new NUC with the latest version. Everything is tested and working. The old NUC no longer controls the doors."*
- CTO-Yacht Sherpa, 15:19: *"Nice so we can decommission the old Nuc now?"*
- Losseny, 15:23: *"The net2 migration on the new nuc is complete. Now only entry for the panels. Oh remebered i still need to upgrade the reserve panel and that can be done on the old nuc. The last step"*
- SherpaChiefEngineer, 15:27: *"The reserve door phone panel? Do you need me to plug that in?"*
- Losseny, 15:28: *"Not yet. After i finish the the entry migration"*
- SherpaChiefEngineer, 15:29: *"Copy. I will standby. When you do ask me to plug it in can i just plug it in where the current door phone is plugged?"*

**Antwoord van Losseny** (opgesteld door Claude, verstuurd door Losseny):

> Yes, that's the best way. Unplug the current door phone and plug the reserve panel in the same spot, they have the same IP address so they can't be connected at the same time. While it's swapped, the door intercom won't work. I'll let you know when I'm ready, then afterwards we swap them back.

**Werkwijze reservepaneel** (voorstel Claude, 15 december 2026): wisselen op dezelfde aansluiting (geen adresconflict, zeker
in VLAN 33); de intercom bij de deur werkt dan niet tot het terugwisselen; duur [onbekend]. Eerst aan onze kant klaarzetten:
de utility op de nieuwe NUC sluiten; op de oude NUC (`.121`) de utility 4.3 verwijderen en 2.19 installeren (optie 1 van
Paxton, PX-7); pas dan de chief engineer vragen te wisselen. De oude NUC blijft daarvoor nodig: nog niet uitzetten
(vraag van de CTO, 15:19).

## De oude NUC: wat er met de rest gebeurt (15 december 2026)

- **Gevraagd** door de CTO (groep, 15:19): *"Nice so we can decommission the old Nuc now?"*
- **Gevraagd** door Dennie aan Losseny (doorgegeven door Losseny, 15 december 2026): eerst navragen wat de klant wil met de
  tools en software die nog op de oude NUC staan.
- **Gevonden** (Claude, uit de schermafdrukken van 15 december 2026): op het bureaublad van de oude NUC staan naast Paxton
  onder meer programma's voor AMX, Crestron, Milestone, FLIR, Geolux, Synology en Veeam, en mappen met bestanden (onder
  andere Alarm Logs en Net2Files). Wat er verder op de schijf staat: [onbekend].
- **Bericht in de groep** (opgesteld door Claude, op aanwijzing van Losseny zonder losse namen; verstuurd door Losseny):

> Before switching off the old NUC: there's other software and files on it besides Paxton. What would you like us to do with those? Move them to the new NUC, keep them on the old one, or are they no longer needed?

**Antwoord van de chief engineer** (groep, geplakt door Losseny, 15 december 2026, letterlijk): *"Standby on shutting it down. I will talk to @CTO-Yacht Sherpa Stewart about it when he has lunch in an hour. Think he should be able to sort it out from here."* De oude NUC dus **voorlopig niet uitzetten**; de CTO beslist. **Voorstel Claude:** de oude NUC daarna uitzetten en een paar weken bewaren; pas daarna de map
`C:\DZT\` en de gebruikersexporten (namen en kaartnummers) verwijderen en de NUC afvoeren. Niet besloten.

