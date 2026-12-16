# MY Sherpa, Net2: wat Paxton zegt (documentatie, training, support)

> Afgesplitst van [my-sherpa.md](../my-sherpa.md) op 16 december 2026; daar staat welk §-nummer in welk bestand
> staat. De tekst hieronder is ongewijzigd.

## 2f. Wat Paxton zelf zegt over het verhuizen van Net2

*Gevonden* door een agent van Claude in de documentatie van Paxton (application notes op paxton-access.com), 7 december
2026, op verzoek van Losseny. **Niet door DZT in het veld getest.** De meeste notes zijn geschreven voor Net2 V4 tot en met
V6; een note voor V7 (uitgebracht in februari 2026) is niet gevonden.

**De officiële procedure: APN-1071 "Changing the Net2 PC"**
(https://www.paxton-access.com/wp-content/uploads/2019/03/AN1071.pdf):
1. "Do not move any hardware until the software has been confirmed as working correctly with all user data present."
2. Oude pc: staat die nog op het netwerk, dan in de Server Configuration Utility, tab "TCP/IP Nodes", de controllers
   **uitvinken**, zodat de nieuwe pc ze online kan brengen.
3. Oude pc: Server Configuration Utility > Database > **Create copy**. Dat maakt `Net2Database.zip` en **herstart de
   Net2-diensten** (APN-1185).
4. Nieuwe pc: Net2 installeren in **dezelfde versie** als de oude, en één keer starten.
5. Net2 en de Net2-server op beide pc's sluiten.
6. `Net2Database.zip` naar `C:\Net2 Access Control` op de nieuwe pc kopiëren.
7. Server Configuration Utility > Database > **Import copy**.
8. Net2 starten en nagaan of alle gegevens er zijn.
9. De controllers op TCP/IP **opnieuw zoeken** in de Server Configuration Utility: "Detect", of "Add" met het IP-adres.

**Wat dit verandert aan het plan** (*Gevonden*, Claude, 7 december 2026):

| Punt | Wat Paxton zegt | Gevolg |
|---|---|---|
| Hetzelfde IP-adres | De server houdt de IP-adressen van de controllers bij (tab "TCP/IP Nodes"); de nieuwe server krijgt ze via Detect of Add (APN-1006). Wie de verbinding begint en of de controller het IP-adres van de server onthoudt: **niet gevonden** | Hetzelfde IP-adres (`.80`) voor de nieuwe NUC schaadt niet en blijft het plan, maar is *waarschijnlijk* niet genoeg: de controllers moeten op de nieuwe server opnieuw worden toegevoegd. Het uitgangspunt uit B28 ("zodat de controllers ernaartoe verbinden") is daarmee niet bevestigd |
| De lijst met controllers | "This information is PC specific and is not held in the Net2 database" (APN-1071) | Bij de verkenning de tab "TCP/IP Nodes" op de oude NUC **overnemen** (IP-adressen, aan of uit) |
| Twee servers tegelijk | Paxton laat de controllers op de oude pc uitvinken voordat de nieuwe ze overneemt | Er mag maar één server tegelijk de controllers hebben; past bij "nooit A en B tegelijk online" |
| Commissioning Mode | Staat die uit, dan zijn de controllers aan deze server **vastgezet** en zijn de opties op de tab Database grijs (APN-1166) | Bij de verkenning nagaan of Commissioning Mode aan staat. Staat hij uit: eerst Paxton-support vragen hoe je de controllers vrijgeeft (niet gedocumenteerd) |
| De back-up | "Create copy" herstart de Net2-diensten (APN-1185). Daarnaast maakt Net2 automatische back-ups in `C:\Net2 Access Control\Backup` (System en Events als paar, APN-1070) | De back-up maken is een **handeling**, geen kijken. Het besluit van Losseny (back-up vlak vóór de eerste echte handeling) blijft; doe het op een rustig moment |
| Versie | De nieuwe pc moet **dezelfde versie** hebben (APN-1071). Dat een import naar een nieuwere versie de database bijwerkt: niet gevonden | Op de nieuwe NUC dezelfde versie installeren, importeren, en pas daarna eventueel bijwerken |
| Licentie | Lite is gratis. Een Pro-database die je importeert "will continue as Pro without needing to be activated" (APN-1149), maar de Zweedse APN-1071-SE zegt dat de productsleutel mogelijk eerst moet worden gereset via de leverancier. Activeren gaat via internet, anders telefonisch (APN-1150) | Bij de verkenning: Lite of Pro? Heeft de NUC internet? Bij Pro vóór de overstap Paxton-support of de leverancier bellen |
| Deuren zonder server | Een Net2 plus kan "als standalone controller" werken (APN-1006); gebeurtenissen worden in de controller bewaard (2.454 stuks) en later opgehaald (APN-1058). Een zin dat toegang verlenen en weigeren gewoon doorgaat: alleen in een datasheet van een derde | De deuren blijven *waarschijnlijk* werken tijdens de overstap; toch een rustig moment kiezen |
| Systeemeisen | Windows 10 22H2 (LTSC), Windows 11, Server 2016 tot 2025; 8 GB RAM, 80 GB schijf; de database moet op dezelfde pc staan (compatibiliteitspagina Paxton) | Bij de verkenning de nieuwe NUC hieraan toetsen |

## 2o. Antwoord van Paxton-support (11 december 2026): niet naar v7, wel naar 6.09

*Bron:* de mail van Paxton-support (Jordi Snijders) van vrijdag 11 december 2026, 09:36
([../../../intern/tools/paxton/mail/2026-12-10-updatepad-net2-vraag-en-antwoord-support.md](../../../intern/tools/paxton/mail/2026-12-10-updatepad-net2-vraag-en-antwoord-support.md)). De algemene kennis over Paxton staat sinds 11 december 2026 in
[../../../intern/tools/paxton/paxton.md](../../../intern/tools/paxton/paxton.md) (besluit Losseny). Hier alleen wat het betekent voor de
Sherpa. *Uitwerking Claude, 11 december 2026; **voorstel**, geen besluit.*

| Voorwaarde in §2n | Wat Paxton zegt | Stand |
|---|---|---|
| G1 updatepad | 6.00.7619 eerst naar 6.07.13622 (SR3), daarna verder. "Ons advies zou zijn om in deze situatie tot versie 6.9 te updaten en niet naar versie 7" | beantwoord; het doel is **6.09**, niet v7 |
| G2 bestanden | Downloadlinks voor 6.07.13622 en 6.09 in de mail (met sleutel, dus niet hier; zie Gmail). v7 via paxton.info/1438 | de links zijn er; downloaden nog niet gedaan |
| G6 CrewBoard | "Vanaf Net2 versie 7 vervalt de mogelijkheid tot de SDK [...]. Integraties die nog functioneren op basis van de SDK zullen niet meer functioneren in combinatie met Net2 versie 7." De SDK werkt tot 6.9 | met v7 stopt CrewBoard; **dus geen v7** zolang CrewBoard nodig is. Voor later: IntoAccess vragen naar een WebAPI-versie (SH-18) |
| Terugvallen na U5 | Firmware terug kan in stappen, "niet wenselijk"; een mislukte update kan een hardware-reset van de Net2 Plus vragen | U5 pas als U4 helemaal goed is (zoals al in §2n) |

**Nieuw, niet in §2n:**
- **Net2 Entry.** Bij "de nieuwste Net2 versies" moet Entry minimaal op firmware 3.0 SR4 zitten. Het pad vanaf de 2.x-reeks
  heeft verplichte stappen (2.19, 2.21, 3.0 SR5, 3.1 SR1, nieuwste), met risico op defecte apparatuur; liefst lokaal met een
  unmanaged switch. Of dat ook voor 6.09 geldt: [onbekend] (PX-2). **Let op:** "2.18" in onze vraag was de versie van de
  Entry Configuration Utility op de server, niet per se de firmware op de apparaten aan boord; die is [onbekend] (SH-16).
- **Engineer code van Entry:** verborgen zwart knopje achter op een buitenpost, onder spanning; alleen aan boord.
- **De nieuwe NUC:** of 6.09 op Windows 11 24H2 draait, staat in het compatibiliteitsschema (SH-17, PX-1). Daarvan hangt de
  verhuizing af.

**Gevolg voor het plan van 11 december 2026** (*voorstel* Claude):
1. U3 wordt: 6.07.13622 installeren. U4 wordt: **6.09** installeren (niet v7). De rest van §2n blijft.
2. Dennie gaf op 10 december 2026 akkoord op de route naar v7. 6.09 is een andere route: **Dennie eerst laten weten** (SH-15).
3. Of 6.09 eisen stelt aan Entry: vóór U4 nakijken (PX-2); anders eerst Paxton bellen.
4. Een besluit over doorgaan op 11 december 2026 ligt bij Losseny (en Dennie). Stand: [onbekend] op het moment van schrijven.

## 2m. Antwoorden van de trainer van Paxton (training 10 december 2026)

*Bron:* [../../../intern/tools/paxton/bronnen/2026-12-10-paxton-training-antwoorden-trainer.md](../../../intern/tools/paxton/bronnen/2026-12-10-paxton-training-antwoorden-trainer.md)
(transcriptie, geplakt door Losseny). Gezegd door de trainer van Paxton (naam [onbekend]); **mondeling, geen application
note**. Samengevat door Claude, 10 december 2026, per vraag uit de mail van Dennie.

**De overstap van 6.00 naar v7 op een nieuwe pc**
| Vraag | Antwoord trainer |
|---|---|
| 1. v7 rechtstreeks uit 6.00? | **Nee, vanaf 6.00 zijn tussenstappen nodig** (vanaf 6.09 niet). "Uit mijn hoofd": eerst naar 6.05, dan 6.07, dan in één keer naar 7. **Officieel: Paxton-support mailen** met de exacte versie; zij sturen de stappen met de links naar de software. Op de site van Paxton staat bij support ook een pagina "software update" met een stappenplan |
| Route | **Of op de oude pc bijwerken tot de versie waar je heen wilt, of op de nieuwe pc de oude versie zetten en dan bijwerken.** Niet in één keer van 6.00 naar v7 op een andere pc: dan weet je niet of het misgaat in Windows of in Net2. v7 werkt op Windows 10 en 11. Dus voor de Sherpa: **op de oude NUC (Windows 10) bijwerken naar v7, back-up, dan overzetten** |
| 2. Create copy faalt / stopt diensten | Create copy stopt altijd de Net2-service en SQL. **Een actieve integratie kan dat tegenhouden**, en dan komt er geen kopie. **Eerst de integratie stoppen**, dan de kopie, dan de integratie weer aan. Voor de Sherpa: **eerst de dienst Net2 CrewBoard stoppen** |
| 3. Nachtelijke `.BAK` terugzetten in v7? | Niet beantwoord |
| 4. Firmware en terugvallen | Een controller praat met **één server tegelijk**. Werkwijze: op de oude server alle controllers uitvinken en de server liefst uitzetten; de nieuwe aanzetten, de kopie importeren en eerst nakijken of alles erin staat (deuren werken intussen offline door); **dan één onbelangrijke deur online brengen** (deur even open), en als die goed is de rest, bij veel deuren in groepjes van 10 tot 20 (samenvatting). Of firmware terug kan: niet beantwoord |
| 5. Dubbele records bij Detect | Niet beantwoord |
| 6. Pro-licentie | **Zit in de database**; gaat mee met de kopie (bij de Sherpa Lite, dus niet van belang) |

**Net2 Entry** (bij de Sherpa staat de Entry Configuration Utility; of Entry in gebruik is: [onbekend])
- Na een serverwissel hoeft niets opnieuw gekoppeld te worden, maar **soms moet Entry eerst worden bijgewerkt** voordat
  Net2 naar v7 kan. De versie van Entry meesturen in de vraag aan support.
- Bellen van buitenpost naar binnenpost werkt **zonder Net2-server**; alleen voor het openen van een deur moet de
  deurcontroller in hetzelfde netwerk zitten.
- De Entry Configuration Utility slaat niets op; geen export. Het blijft gewoon werken.
- Onbekend wachtwoord van de systeembeheerder in Net2: Paxton bellen, DZT mailt, de eindklant mailt ook, met de
  locatie-ID; anders doet Paxton niets.

**Overig**
- Triggers and Actions: **geen export**, maar ze gaan mee in de database ("al of niks").
- Net2-client op een andere pc: dezelfde versie, hetzelfde netwerk, vindt de server zelf; installeren als "Net2 client".
- "Actions pending": berichten die nog naar of van een controller moeten; bij een online controller hoort het weg te gaan,
  anders een hapering in het netwerk. Per controller zichtbaar in de client.
- Local API: aanvragen via een formulier, beoordeling, training, dan de licentie.
- Nachtelijke back-up om 02:00 op de schijf waar Net2 staat, de laatste **5 dagen**. De events worden standaard voor altijd
  bewaard; in de opties kun je een termijn instellen (wat ouder is, gaat weg).

**Officieel stappenplan van Paxton** ([../../../intern/tools/paxton/bronnen/2026-12-10-paxton-software-updates-pagina-en-stappenplan.md](../../../intern/tools/paxton/bronnen/2026-12-10-paxton-software-updates-pagina-en-stappenplan.md)):
past bij het advies van de trainer. Bij een update ter plaatse eerst Create copy; bij een fout niet verder; de controllers
uitvinken zodat de firmware niet meteen wordt verstuurd; updaten over de bestaande versie; daarna de controllers weer aan
(de deuren zijn dan even buiten gebruik); de firmware-update nooit onderbreken. Integraties: eerst de leverancier vragen
(voor de Sherpa: IntoAccess) en de applicatie vóór de update afsluiten. SQL gaat mee naar 2017 en daarna 2022 Express.
Support: `support@paxton-benelux.com`. Nog navragen: v7 op Windows 11 24H2 (de tabel noemt bij v7 alleen Windows 10).

**Bericht van Dennie aan Losseny, 9 december 2026** (vóór de training; doorgegeven door Losseny op 10 december 2026, letterlijk):
> okay, we managed to get an older backup imported into our Lab pc with all the doors in it. We could do this in the new
> system. (making a good backup from the old system) , remove the doors from the old system, let the new system detect
> them. and then we make sure the final changes are mirrored. , however this is not something we can test in the office so
> we will have a recovery plan in hand. , for the Paxton Entry, we need to code. In the documentation, we have it says
> only 0. Maybe you have something else somewhere? Tomorrow we will talk to paxton to verify this method.

*Gelezen door Claude:* een oudere back-up is in het lab in een nieuw systeem geïmporteerd (welke versie: [onbekend]; de
trainer zei dat dit vanaf 6.09 zonder tussenstap kan, vanaf 6.00 niet). Het bericht ging over de **Sherpa** (gezegd door Losseny, 10 december 2026). Dus:
*waarschijnlijk* is er Net2 Entry aan boord, en de geïmporteerde back-up was van de Sherpa (versie en datum: [onbekend]; als
het 6.00 was en de lab-pc v7 draaide, spreekt dat de trainer tegen). **De "engineer code" gaat over Paxton Entry**; op de training is de vraag beantwoord als het
wachtwoord van de Net2-software. De vraag naar de engineer code van Entry staat dus nog open (vraag 7 aan support).

**Antwoord van Dennie, 10 december 2026, 19:49** (Gmail, "Re: Vragen voor de Paxton-training morgen", thread
`1a25d0800e7e3af5`, bericht `1a26149ece1e24e0`; tussen de tekst, letterlijk):
- Route: *"denk het wel, jullie hebben de training gedaan dus :)"* → **akkoord Dennie** (voorzichtig) met eerst de oude NUC
  naar v7 en dan verhuizen.
- Labtest: *"6 naar 7."* (welke 6-versie: [onbekend]).
- Create copy: *"We laten ze weten dat het systeem af en toe even "degraded" is."*
- `.BAK`: *"Kan , maar van zelfde versie."*
- Deuren: *"Das mooi, dus als we de config backup doen, dan schieten de readers niet meteen naar de nieuwe? Er zijn maar 2
  deuren, het gaat vooral om de rules en actions (die moeten jullie goed aanklikken en doorklikken en nabouwen)"*.
- Dubbele records: *"Potdomme nouw."*
- Entry 1: *"oke code hebben jullie"* (betekenis [onbekend]: hebben Losseny en Jona de engineer code al?).
- Entry 2: *"top volgens mij doen ze wel iets met disarming vanaf dat systeem maar dat moeten jullie morgen even checken."*
- Triggers and Actions: *"top, misschien kan je hem wel uit de database halen met een script."*
- Actions pending: *"Ja vandaag ook gezien, er was een offline controller die niet verwerkt kon worden."*
- Local API: *"Okay , dan kunnen we lekker gaan bouwen :)"*.
- Installatiebestand: *"wel versie 6 installatie bestand dus hebben."* (hebben we: O-1).

**Nieuwe taken** (uit het antwoord van Dennie):
| # | Taak | Wanneer | Wie |
|---|---|---|---|
| SH-11 | De Triggers and Actions van de Sherpa vastleggen: elke regel openklikken en een schermafdruk maken (bij A3); eventueel een script dat ze uit de database leest (zoals de gebruikersexport) | vóór de update | Losseny (en Jona) |
| SH-12 | Nagaan of Net2 Entry aan boord iets doet met disarming (*waarschijnlijk* een alarm) | 11 december 2026 (Dennie: "morgen") | Losseny en Jona |
| ~~SH-13~~ | **Klaar** 10 december 2026 ([bericht](../bronnen/2026-12-10-whatsapp-aankondiging-update.md)). De boot vooraf laten weten dat het systeem tijdens de overstap even "degraded" is | vóór de update | Losseny |
| ~~SH-14~~ | **Klaar** 10 december 2026 (mail verstuurd, cc Jona; de zin over de "0" weggelaten, besluit Losseny). Dennie antwoorden: de lezers gaan niet vanzelf naar de nieuwe server (alleen aangevinkte nodes praten met een server; eerst op de oude uitvinken); en vragen wat "code hebben jullie" betekent | 11 december 2026 | Losseny |
| SH-15 | Dennie laten weten dat Paxton v7 afraadt (CrewBoard) en dat de route 6.00 naar 6.07.13622 naar 6.09 wordt; zijn akkoord vragen (§2o). **Verstuurd** 11 december 2026, 10:48 ([mail](../mail/2026-12-11-route-6-09-in-plaats-van-v7-aan-dennie.md)). Dennie vroeg om 10:51 "Hebben we crewboard nodig?"; Losseny antwoordde om 11:17 (weet nog niet, vraag aan boord; voor v7 moet ook Entry omhoog). **Akkoord Dennie** 11:56 op het plan van 11:52 ("Sounds good to me. Zet alle installatie bestanden wel klaar") | 11 december 2026, vóór U3 | Losseny |
| SH-16 | De firmwareversie van de Entry-apparaten aan boord nakijken (niet de Configuration Utility). **Hoe** (Paxton, 11:33): op elke buitenpost twee keer sterretje, installateurscode, belknop, Info. Bepaalt sinds 11:33 of de update kan: de eis van 3.0 SR4 geldt ook voor 6.09 | 11 december 2026, 13:30, met de bemanning | Losseny en Jona |
| SH-17 | In het compatibiliteitsschema van Paxton nakijken of 6.09 op Windows 11 24H2 draait (voor de nieuwe NUC) | vóór de verhuizing | Losseny |
| SH-18 | IntoAccess vragen of er een versie van CrewBoard is die met v7 werkt (WebAPI), zodat later toch v7 kan | later | [onbekend]; voorstel Losseny of Dennie |
| ~~SH-19~~ | **Beantwoord** 11 december 2026: de CTO zegt dat de bemanning CrewBoard niet gebruikt (§2q). De ETO in de WhatsApp-groep vragen of de bemanning CrewBoard gebruikt. Bepaalt of v7 later kan zonder CrewBoard (vraag van Dennie, 11 december 2026, 10:51). **Gevraagd** in de groep, 11 december 2026 ([bericht](../bronnen/2026-12-11-whatsapp-vraag-crewboard.md)); wacht op antwoord | 11 december 2026 | Losseny |

**Gevolg voor het plan** (*voorstel* Claude, 10 december 2026; besluit bij Dennie en Losseny):
- De trainer adviseert **de upgrade op de oude NUC** (Windows 10) te doen, met de tussenstappen, en daarna te verhuizen.
  Dan gaat **alles** mee in de database (gebruikers, kaarten, Triggers and Actions, instellingen), en hoeft er niets met de
  hand over. Dat wijkt af van het bericht van Dennie van 9 december 2026 (instellingen met de hand, gegevens exporteren).
- Terugvallen wordt dan: v7 eraf en 6.00 terug op de oude NUC, met een Create copy van 6.00 die we vóór de upgrade maken
  (6.00 installeert op Windows 10). Kost meer tijd dan de oude route, maar kan.
- **Eerst Paxton-support mailen** met: Net2 6.00.7619.6120 Lite, oude pc Windows 10 Pro 22H2, nieuwe pc Windows 11 24H2,
  Entry-versie [nog nakijken], de CrewBoard-koppeling (OEM), en de vraag naar de stappen naar v7, of Lite gratis blijft in
  v7 en of OEM-koppelingen in v7 werken.
- **Nog open, niet gevraagd of niet beantwoord:** CrewBoard met v7; Lite in v7; firmware terugzetten; `.BAK`; dubbele
  records bij Detect.
