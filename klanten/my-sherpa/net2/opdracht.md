# MY Sherpa, Net2: de opdracht, vragen en stand tot 6 december 2026

> Afgesplitst van [my-sherpa.md](../my-sherpa.md) op 16 december 2026; daar staat welk §-nummer in welk bestand
> staat. De tekst hieronder is ongewijzigd.

## Oorspronkelijke kop: Klant MY Sherpa: Paxton Net2 installeren op de NUC (op afstand)

**Stand:** 3 december 2026 · **Bron:** B24 (bericht van Dennie,
[../bronnen/2026-12-03-bericht-sherpa-paxton.md](../bronnen/2026-12-03-bericht-sherpa-paxton.md)), B02 (dzt-docs,
`code/romea-dooralarm/architectuur.md`), B25 (instructie van Dennie over het contact,
[../bronnen/2026-12-03-bericht-dennie-whatsapp-eto.md](../bronnen/2026-12-03-bericht-dennie-whatsapp-eto.md)), B26 (twee
ticketopmerkingen over de IT-documentatie van het schip,
[../bronnen/2026-12-03-ticket-sherpa-it-documentatie.md](../bronnen/2026-12-03-ticket-sherpa-it-documentatie.md)), B27 (ticketomschrijving met
opdracht en checklist, [../bronnen/2026-12-03-ticket-sherpa-opdracht.md](../bronnen/2026-12-03-ticket-sherpa-opdracht.md)), B28 (verslag van het
teamoverleg, [../../../intern/overleg/2026-12-03-verslag-teamoverleg.md](../../../intern/overleg/2026-12-03-verslag-teamoverleg.md)). · **Opgesteld door:** Claude, op verzoek van Losseny (3 december 2026).

**Waarom dit bestand bestaat:** Dennie stelt voor dat Losseny deze klus volgende week (week van 7 december 2026) doet
(B24). Hier staan wat er gevraagd is, wat DZT al weet over Paxton Net2, en de vragen die vóór het inplannen beantwoord moeten
zijn. ~~**Planning:** dinsdag 8 december 2026 is Losseny de eerste escalatie bij KNHS
([knhs.md](../../knhs/knhs.md)); deze klus dus niet op dinsdag.~~ Vervallen: Losseny gaat niet naar KNHS (gezegd door
Losseny, 6 december 2026). Planning: §2e en [planning-week-50.md](../../../planning/2026/december/planning-week-50.md).

**WBSO:** software installeren is beheer en telt niet als S&O (Regeling art. 2 onder b en s). *Wie/wanneer:* inschatting
Claude, 3 december 2026.

## 1. Wat er gevraagd is

*Bron:* B24. **Gezegd** door Dennie: "Paxton net2 software installeren op de NUC die ze hebben gekocht op de MY sherpa
(remote), kunnen jullie dit inplannen en uitvoeren? misschien wat voor Losseny volgende week?"

## 2. Wat DZT al weet over Paxton Net2

| Wat | Bron |
|---|---|
| In het project RoMEA DoorAlarm is Paxton Net2 gekoppeld aan Milestone XProtect via de ORBNET-plugin | B02 `code/romea-dooralarm/architectuur.md:28, 57` |
| Bij Harlem (Superyacht Tech Hub) zijn Paxton-deuren met tags geïnstalleerd | B06; [overdrachtsgesprek-amine.md](/Users/losseny/Projects/roadmap/internal/overdrachtsgesprek-amine.md) |
| Over de MY Sherpa staat nog niets in de dzt-docs of in deze roadmap | Gezocht door Claude, 3 december 2026 |

*Vraag:* wie bij DZT heeft Net2 eerder geïnstalleerd (bij Harlem of RoMEA), en is daar een werkwijze van?

## 2b. Checklist uit het ticket (B27)

*Bron:* B27, ticketomschrijving (schrijver [onbekend]; vraag van Dennie, 3 december 2026). Uitvoering "het liefst volgende
week" (week van 7 december 2026). De kolom "Hoort bij" is een koppeling door Claude (3 december 2026).

| # | Punt uit de checklist | Hoort bij | Stand |
|---|---|---|---|
| T-1 | Contact gelegd met de boot en een moment afgesproken | Contact met de klant; SH-01 | deels: contact gelegd op 3 december 2026 (stap 1); moment nog niet afgesproken |
| T-2 | Remote toegang tot de NUC geregeld | P-1; springplank in §2a | open |
| T-3 | Net2-versie afgestemd (welke versie, licentie, of er al een Net2-database of ACU's zijn) | P-3, P-9; C-1, C-2 | open; volgens B26 zijn er al een Net2-installatie en controllers, nog niet nagegaan |
| T-4 | Net2 geïnstalleerd en getest | SH-02; §4 stap 3 | niet gestart |
| T-5 | Opgeleverd en vastgelegd in de documentatie van het project | C-5; §4 stap 4 | niet gestart |

*ACU* staat *waarschijnlijk* voor access control unit, de Net2-controllers (algemene kennis Claude, niet gecontroleerd).

## 2c. Stand na het teamoverleg (B28, *waarschijnlijk* 3 december 2026)

*Bron:* B28, onderdeel "Sherpa: Paxton naar nieuwe NUC" en de volgende stappen. **Gezegd** in het overleg; wie wat zei
staat erbij als de bron het noemt.

**Wat de klus is** (gezegd in B28): het Paxton-systeem **met database** moet naar een **nieuwe NUC**, die het **IP-adres van
de oude NUC** krijgt, zodat de controllers er vanzelf naartoe verbinden. Daarmee is P-9 grotendeels beantwoord: het is een
**vervanging met migratie**, geen tweede machine. Nog niet bevestigd door de boot zelf.

**Gezegd door Dennie** (B28):
- Hij sprak de CTO al. Eerst afstemmen wat ze willen en **of er haast is** (is de oude NUC kapot?).
- Een migratie op **vrijdagmiddag** vindt hij **gevaarlijk**: de deuren van de boot hangen eraan. Zonder haast liever een
  plan maken en het **volgende week op een avond** uitvoeren.
- Hij is volgende week in Spanje en overdag minder bereikbaar; dat is een goede test of toegang en gegevens voor het team
  goed geregeld zijn.

**Planning uit het overleg:**

| Wanneer | Wat | Wie |
|---|---|---|
| 3 december 2026 ("eventueel vandaag") | Ticketgegevens nalopen, inloggen op de NUC, gegevens verifiëren en een back-up maken | Losseny |
| 4 december 2026, middag | Met de CTO van de Sherpa afstemmen en dit documenteren in het portaal | Losseny |
| 4 december 2026, rond 15:00 | Teams-overleg van een half uur met z'n vieren over de Sherpa | Dennie plant het in |
| Week van 7 december 2026, op een avond | Migratie, als er geen haast is | Losseny en Jona |

*Tijdsverschil* (B27): een avond in Nederland is de middag aan de oostkust van de VS; dat past bij beide kanten.

**Wat dit verandert** (*Gevonden*, Claude, 3 december 2026):
1. **C-3 (vrij adres) wordt anders:** de nieuwe NUC krijgt `.80`. Een vrij adres is alleen nodig om de nieuwe NUC vooraf
   klaar te zetten naast de oude. *Voorstel* (Claude, niet besloten; algemene kennis): de oude NUC pas van het netwerk
   halen of een ander adres geven vlak voordat de nieuwe `.80` krijgt, om een IP-conflict te voorkomen, en de oude NUC
   bewaren tot de nieuwe werkt (terugvaloptie).
2. **Vraag 5 in het concept** (stap 3) is nu deels bekend via Dennie. ~~*Voorstel* (Claude, niet besloten)~~
   **Besluit** Losseny, 3 december 2026 (uitgevoerd): de vraag herformuleren als bevestiging ("We understand the new NUC replaces the old one and takes over its IP address and the
   Net2 database. Is that right, and is the old NUC still working?").
3. **Documenteren:** het overleg zegt "in het portaal"; §4 stap 4 stelde een klantdossier in dzt-docs voor. Waar het
   komt, beslist Losseny of Dennie.
4. **Leiding:** Dennie is volgende week overdag minder bereikbaar; de rolverdeling (Dennie leiding) blijft, maar Losseny
   en Jona moeten de toegang en de wachtwoorden (SH-03) vóór die week hebben.

## 2d. Stand op 6 december 2026

*Bronnen:* mail van Dennie, 5 december 2026, 15:50, onderwerp "Sherpa Paxton" (Gmail, thread-id `1a246aff69fc75ca`;
aan Losseny en Jona, cc Mahir en Edwin); antwoorden van Losseny in een sessie met Claude, 6 december 2026.

**Gezegd door Dennie** (mail, 5 december 2026), letterlijk: "Gaan jullie maandag sherpa oppakken? Desnoods met Mahir als
dat beter uitkomt? Belangrijk om deze goed en snel op te pakken."

**Gezegd door Losseny** (6 december 2026):
- Het gesprek met de CTO (SH-06) **heeft nog niet plaatsgevonden**. Maandag 7 december 2026 bepalen hoe de ontbrekende
  informatie wordt opgehaald en wat aan de CTO gevraagd wordt.
- De CTO heeft **TeamViewer-gegevens voor de oude én de nieuwe NUC** gestuurd. Daarmee is P-1 *waarschijnlijk*
  beantwoord; of het werkt, wordt maandag nagegaan. Gegevens in Bitwarden, niet in dit bestand.
- De stand van de nieuwe NUC (Windows, netwerk, Net2) uitzoeken via TeamViewer.
- **Besluit** Losseny: een van de eerste stappen is **de back-up van de Net2-database, vóórdat er ook maar iets
  verandert**.

**Welke wachtwoorden nog nodig kunnen zijn** (*toelichting* Claude, 6 december 2026; uit B26, verder algemene kennis, niet
gecontroleerd): TeamViewer geeft toegang tot het scherm, niet per se tot de programma's. Nodig kunnen zijn: (1) de
**Net2-login** op de oude NUC (B26 noemt "met een Net2-login"), *waarschijnlijk* nodig om de back-up te maken; (2) een
**Windows-account** als TeamViewer op een vergrendeld scherm uitkomt; (3) de **switches** (Cisco) alleen als er poorten of
de ARP-tabel bekeken moeten worden. Welke er precies in IT-Documentation V5.0 staan: [onbekend].

**Gezegd door de CTO** (doorgegeven door Losseny, 6 december 2026; kanaal en datum [onbekend]): het heeft **geen haast**.
**Besluit** Losseny (6 december 2026): wel deze week afronden. Daarmee is P-11 beantwoord wat de haast betreft; of de oude NUC
nog goed werkt, blijkt maandag via TeamViewer.

## 3. Vragen vóór het inplannen

*Opgesteld door:* Claude, 3 december 2026. **Voorstel, niet besloten.** Wat technisch is, is algemene kennis van Claude en
niet gecontroleerd voor deze installatie.

| # | Vraag | Waarom belangrijk | Aan wie |
|---|---|---|---|
| P-1 | **Hoe komen we op afstand bij de NUC?** Welke verbinding met het schip (satelliet, 4G, haven-wifi), en welk middel (RDP, Guacamole, iets anders)? | Zonder toegang geen klus; een installer van honderden MB over satelliet kan lang duren | Dennie, of de contactpersoon aan boord |
| P-2 | **Wie is de contactpersoon aan boord**, en wie mag een herstart van de NUC goedkeuren? | Iemand aan boord moet kunnen helpen als de verbinding wegvalt | Dennie |
| P-3 | **Welke Net2-versie en welke licentie** (bijvoorbeeld Net2 Lite of Net2 Pro)? Is de licentie al gekocht? | Bepaalt wat er geïnstalleerd wordt en wat er nodig is | Dennie |
| P-4 | **Gaat het alleen om de software, of ook om de configuratie** (deuren, gebruikers, tags, de koppeling met bestaande Paxton-controllers aan boord)? | Een "kleine klus" kan groter worden als er geconfigureerd moet worden | Dennie |
| P-5 | **Moet Net2 gekoppeld worden aan Milestone** (zoals bij RoMEA met de ORBNET-plugin)? | Dan is er meer nodig dan alleen installeren | Dennie |
| P-6 | **Wat staat er op de NUC:** Windows-versie, updates, beheeraccount, schijfruimte, netwerk (zelfde netwerk als de Paxton-controllers)? | *Waarschijnlijk* heeft Net2 een database (SQL Server Express) en netwerktoegang tot de controllers nodig | Contactpersoon aan boord |
| P-7 | **Back-up en beheer daarna:** wie doet updates en back-ups van de Net2-database, en valt dit onder een Care-contract? | Voorkomt dat het systeem na installatie niemand toebehoort | Dennie |
| P-8 | **Kanaal en datum van het bericht** (B24) | Herkomst | Losseny |
| P-9 | **(in het concept van stap 3 als vraag 5, 3 december 2026)** **Is de gekochte NUC een vervanger van "MY815-Paxton001" (`10.1.33.80`), of komt er een tweede bij?** Moet de bestaande Net2-database mee? (*bron:* B26, 3 december 2026) | Bepaalt of het een nieuwe installatie is of een migratie met back-up | De ETO (in de groep) of Dennie |
| P-10 | **Wie schreef de ticketopmerkingen (B26), in welk ticketsysteem, en wanneer?** | Herkomst | Losseny |
| P-11 | **Is er haast: is de oude NUC kapot?** (B28, vraag van Dennie, 3 december 2026) | Bepaalt of het een geplande migratie op een avond wordt of een spoedklus | De CTO, op 4 december 2026 |
| P-12 | **Zijn de CTO en de ETO dezelfde persoon?** (B27, B28) | Wie het aanspreekpunt aan boord is | Dennie of Losseny |

*P-9 grotendeels beantwoord* in B28 (3 december 2026): vervanging met migratie van de database, en de nieuwe NUC krijgt
het IP-adres van de oude. Nog te bevestigen door de boot.

*Stand na B26* (Gevonden, Claude, 3 december 2026): P-1 heeft een mogelijke route (springplank in VLAN 33, §2a); P-4 en P-5
zijn waarschijnlijk groter dan "alleen software" (§2a punt 2 en 3); P-6 (netwerk) is deels bekend uit de documentatie, maar
nog niet nagegaan.

## 4. Voorstel voor de uitvoering

*Voorstel* Claude, 3 december 2026, niet besloten:
1. P-1 tot en met P-6 en P-9 beantwoord hebben, en de controles C-1 tot en met C-4 (§2a) gedaan.
   *Aangevuld na B26, 3 december 2026:* bij vervanging eerst een back-up van de bestaande Net2-database.
2. Vooraf een moment afspreken met de contactpersoon aan boord; de installer vooraf op de NUC zetten als de verbinding
   traag is.
3. Installeren, daarna een test met één deur en één tag als er controllers zijn.
4. Vastleggen: versie, licentie, accounts (wachtwoorden in Bitwarden, niet in deze repo), en een klantdossier in dzt-docs
   voor de MY Sherpa.
