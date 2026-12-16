# Mail: Updatepad Net2 6.00.7619 naar v7 en verhuizing naar een nieuwe pc (jacht MY Sherpa), vraag en antwoord van Paxton-support

- **Wat het is:** de vraag van Losseny aan Paxton Benelux Support over het updatepad van Net2 voor de MY Sherpa (zeven
  vragen), het automatische antwoord en het inhoudelijke antwoord van Paxton.
- **Van / aan / cc:**
  - vraag: van Losseny Diaby, aan support@paxton-benelux.com, cc Dennie en Jona;
  - automatisch antwoord: van Paxton Benelux Support, aan Losseny;
  - antwoord: van Jordi Snijders (Technical and Sales Support Benelux), via support@paxton-benelux.com, aan Losseny (geen cc;
    Dennie en Jona staan er niet meer bij).
- **Datum en tijd** (Nederlandse tijd, tussen haakjes UTC):
  - vraag: donderdag 10 december 2026, 19:39 (18:39);
  - automatisch antwoord: 10 december 2026, 19:40 (18:40), apart onderwerp "Automatisch antwoord: ...", thread-id
    `1a2614181fec9a22`: kantoor gesloten, vanaf 08:30 weer bereikbaar;
  - antwoord: vrijdag 11 december 2026, 09:36 (08:36).
- **Waar het origineel staat:** Gmail van Losseny, onderwerp "Updatepad Net2 6.00.7619 naar v7 en verhuizing naar een nieuwe pc
  (jacht MY Sherpa)" en "RE: ...", thread-id `1a2613f7be1aa8f2` (vraag: bericht `1a261412c2b21d28`; antwoord: bericht
  `1a2643f814016c90`).
- **Bijlagen:** bij het antwoord zeven afbeeldingen (`image001.png` tot en met `image007.png`, logo's en iconen in de
  handtekening); niet opgehaald.
- **Weggelaten** `[geheim weggelaten]`: de downloadlinks van get.massive.io (met een `secret=` in de link) en van WeTransfer
  (we.tl en paxtonproductmanagement.wetransfer.com). Ze zijn persoonlijk en werken als sleutel; ze staan in de mail in Gmail.
  De openbare links (paxton.info, paxton-access.com) staan er wel in. Verder weggelaten: de handtekening van Paxton (logo's
  en sociale media) en de geciteerde vraag onder het antwoord (die staat hieronder al), met de waarschuwing van Outlook
  over een eerste afzender.
- **Opgehaald door:** Claude, 11 december 2026, op verzoek van Losseny ("haal mijn mails binnen", daarna "laten we alles
  vastleggen").
- **Verwant:** de vragen komen uit het advies van de trainer
  ([../bronnen/2026-12-10-paxton-training-antwoorden-trainer.md](../bronnen/2026-12-10-paxton-training-antwoorden-trainer.md));
  het plan voor de update in [../../../../klanten/my-sherpa/net2/eerdere-plannen/2026-12-11-plan-v7-oude-nuc.md](../../../../klanten/my-sherpa/net2/eerdere-plannen/2026-12-11-plan-v7-oude-nuc.md) §2n en §2o; de
  samenvatting van wat we over Paxton weten in [../paxton.md](../paxton.md).
- **Waarom het hier staat:** het officiële antwoord van Paxton over het updatepad, de SDK in v7 en Net2 Entry. Het geldt
  voor elke Net2-klant van DZT, niet alleen voor de Sherpa (besluit Losseny, 11 december 2026: alles over Paxton in
  `intern/tools/paxton/`).

---

## 1. De vraag van Losseny (10 december 2026, 19:39)

> Beste support,
>
> Vandaag volgden mijn collega Jona en ik de Net2 Lite-training in Breda. De trainer adviseerde ons om voor de situatie hieronder het exacte updatepad bij jullie op te vragen.
>
> Situatie
> Een Net2-systeem op een jacht (MY Sherpa) moet naar een nieuwe pc.
> - Oude pc: Windows 10 Pro 22H2 (64-bit) met Net2 Access Control 6.00.7619.6120, Net2 Lite en SQL Server 2012 Express.
> - Nieuwe pc: Windows 11 Pro 24H2 (64-bit). Net2 6.00 installeert daar niet. De installatie van SQL Server 2012 faalt, omdat PowerShell 2.0 niet meer in Windows 11 24H2 zit.
> - Hardware: 2 deuren met 2 Net2 plus-deurcontrollers via TCP/IP. Er zijn geen Classic-controllers. Het systeem heeft ongeveer 43 gebruikers.
> - Aan boord is ook Net2 Entry aanwezig. Op de server staat de Net2 Entry Configuration Utility 2.18.7513.5930.
> - Op dezelfde server draait een integratie van een derde partij: de "Net2 CrewBoard Service" van IntoAccess (product Net2YachtCloud 1.0.2.0, uit 2018). Die praat via de Net2 OEM Client Library met Net2.
>
> Ons plan, op advies van de trainer: eerst op de oude pc (Windows 10) bijwerken naar Net2 v7. Daarna maken we een Create copy, installeren we dezelfde v7-versie op de nieuwe pc en importeren we de kopie.
>
> Onze vragen
> 1. Welke tussenversies moeten we installeren om van 6.00.7619 naar v7 te gaan? En waar vinden we die (links)?
> 2. Wordt Net2 v7 ondersteund op Windows 11 Pro 24H2? Op jullie compatibiliteitspagina noemt de tabel bij v7 alleen Windows 10.
> 3. Blijft Net2 Lite in v7 gratis of is er een licentie nodig?
> 4. Werken integraties die op de OEM Client Library van Net2 6.00 zijn gebouwd nog met v7? Of is daarvoor een nieuwere SDK nodig?
> 5. Na de update krijgen de controllers nieuwe firmware. Kan een 6.00-server ze bij een terugval dan nog aansturen? Kan de firmware ook terug?
> 6. Moeten we bij Net2 Entry 2.18 iets eerst bijwerken?
> 7. Voor de configuratie van Net2 Entry hebben we de engineer code nodig. In onze documentatie staat als code alleen "0" vermeld. Hoe achterhalen of resetten we de engineer code zonder de instellingen op de apparaten te verliezen?
>
> Alvast bedankt.
>
> Met vriendelijke groet,
> Losseny Diaby
> DZ Technologies

## 2. Het antwoord van Paxton-support (11 december 2026, 09:36)

> Beste Losseny,
>
> Ons advies zou zijn om in deze situatie tot versie 6.9 te updaten en niet naar versie 7 omdat de Integratie die u beschrijft in uw mail op de SDK gebaseerd is en de SDK functie is vanaf versie 7 gestopt.
> Om van versie 6.00 naar 6.9 of versie 7 te updaten dient er wel een tussenstap versie eerst naar versie 6.7 te worden gedaan.
>
> Hierbij het Net2 upgrade path met de tussenstap versie.
>
> Net2 Upgrade Path:
>
>   If you are on versions v5.01.2102 to v6.05.1033
>
>   * Upgrade to any version between v<http://www.paxton.info/1438>6.06.11130<[geheim weggelaten]> and v6.07.13622 (SR3)<[geheim weggelaten]> (depending on OS compatibility)
>   * Then upgrade to the latest <http://www.paxton.info/1438> (depending on OS compatibility)
>
> Downloadlink van de tussenstap versie: (6.07.13622)
> [geheim weggelaten]
>
> Downloadlink van de versie 6.09:
> [geheim weggelaten]
>
> Downloadlink van de laatste versie van Net2: (Versie 7 op dit moment)
> www.paxton.info/1438<http://www.paxton.info/1438>
>
> Handleiding voor het updaten van Net2:
>
> https://www.paxton-access.com/nl/technische-support/software-updates-net2-paxton10/
>
> Software compatibiliteit:
> https://www.paxton-access.com/nl/technische-support/software-compatibiliteit/
>
> Let op: Heeft u ook Entry dan dienen deze op minimaal Entry firmware versie 3.0 SR4 of hoger te zitten als u gebruikt maakt van de nieuwste Net2 versies.
> Belangrijk is om de update alleen te doen als alles deurcontrollers stabiel online zijn want alle deurcontrollers krijgen een firmware update.
>
> Let op: Vanaf Net2 versie 7 vervalt de mogelijkheid tot de SDK als functionaliteit. Integraties die nog functioneren op basis van de SDK zullen niet meer functioneren in combinatie met Net2 versie 7
>
> Daarnaast dient eerst de Entry modules geupdate te worden in meerdere stappen.
> Versie 2.18 is een hele oude firmware versie.
>
> Entry Upgrade Path
>
> To ensure continued functionality, Entry devices must adhere to the upgrade steps below, starting within the range currently installed on the device and completing the firmware update in each subsequent step before moving on to the next. Each upgrade is a hard stop jump. There are no more upgrade ranges.
>
> For example, if a customer is on v2.19 the upgrade path will be v2.19 > v2.21 > v3.0 SR5 > 3.1 SR1 > Latest
>
>      From v2.14 to v2.19<[geheim weggelaten]>
>             From v2.19 to v2.21
>             From v2.21 to v3.0 SR5<[geheim weggelaten]>
>
>             From v3.0 SR5 to 3.1 SR1<[geheim weggelaten]>
>
>             From 3.1 SR1 to the latest<http://www.paxton.info/1907>
>
> 2.19:
>
> [geheim weggelaten]
>
> 2.21:
> [geheim weggelaten]
>
> 3.0SR5:
> [geheim weggelaten]
>
> 3.1SR1
> [geheim weggelaten]
>
> Latest
> www.paxton.info/1907<http://www.paxton.info/1907>
>
> Let op, bij het updaten van (oudere) Entry componenten is er altijd een klein risico dat firmware updates niet goed gaan waardoor de apparatuur defect kan raken.
>
> Om dit zoveel mogelijk te voorkomen adviseren wij om de updates zo lokaal mogelijk uit te voeren, bij voorkeur met een unmanaged switch direct aan de componenten.
>
> Onze vragen
> 1. Welke tussenversies moeten we installeren om van 6.00.7619 naar v7 te gaan? En waar vinden we die (links)?
> Zie bovenstaand Net2 upgrade path
>
> 2. Wordt Net2 v7 ondersteund op Windows 11 Pro 24H2? Op jullie compatibiliteitspagina noemt de tabel bij v7 alleen Windows 10.
> Zie Net2 software compatibiliteitsschema
> https://www.paxton-access.com/nl/technische-support/software-compatibiliteit/
>
> 3. Blijft Net2 Lite in v7 gratis of is er een licentie nodig?
> Dit blijft gratis
>
> 4. Werken integraties die op de OEM Client Library van Net2 6.00 zijn gebouwd nog met v7? Of is daarvoor een nieuwere SDK nodig?
> De SDK werkt tot versie 6.9 en niet meer met versie 7
> Het advies is om te updaten naar versie 6.9 of contact opnemen met de integrator of men een alternatief heeft voor versie 7 in de vorm van een WebAPI
>
> 5. Na de update krijgen de controllers nieuwe firmware. Kan een 6.00-server ze bij een terugval dan nog aansturen? Kan de firmware ook terug?
> Dit is wel mogelijk maar niet wenselijk. Dit zou dan in stappen terug gedowngrade moet worden. Dit komt bijna niet voor.
> Wat wel eens voorkomt is halve firmware op een deurcontroller tijdens een mislukte firmware update.
> Dan dient een Net2 Plus deurcontroller vaak hardware matig gereset te worden.
>
> 6. Moeten we bij Net2 Entry 2.18 iets eerst bijwerken?
> Ja meerdere stappen. Zie bovenstaand Entry upgrade path.
>
> 7. Voor de configuratie van Net2 Entry hebben we de engineer code nodig. In onze documentatie staat als code alleen "0" vermeld. Hoe achterhalen of resetten we de engineer code zonder de instellingen op de apparaten te verliezen?
> Op de achterkant van een buitenpost zit een verstopt zwart knopje.
> Deze onder spanning indrukken geeft de mogelijkheid op het scherm om een nieuwe installateurscode te kiezen voor het hele Entry systeem.
>
> Met vriendelijke groet,
>
> Jordi Snijders
> Technical and Sales Support Benelux
>
> Telefoon NL: +31 (0) 76 3333 999
> Telefoon BE: +32 (0) 78 48 51 47
> Website: www.paxton-benelux.com
> E-mail: support@paxton-benelux.com
>
> Paxton Benelux
> Korte Huifakkerstraat 34 | 4815 PS Breda | Nederland

## 3. Vervolgvragen van Losseny (11 december 2026, 10:50)

Van Losseny aan support@paxton-benelux.com, cc Dennie en Jona; bericht `1a26482da34209eb` (09:50 UTC). Geschreven door
Claude, op verzoek van Losseny ("laten we eerst een mail sturen naar paxton en kijken of ze op tijd reageren"; de termijn
"voor 12" van Losseny); verstuurd na "verstuur maar". Losseny belde bewust nog niet.

> Beste Jordi,
>
> Dank voor je snelle en uitgebreide antwoord. We volgen je advies en gaan naar 6.09 in plaats van v7, via 6.07.13622. We willen de update vandaag uitvoeren. Daarvoor hebben we nog een paar korte vragen:
>
> 1. Je schrijft dat Entry minimaal op firmware 3.0 SR4 moet zitten bij de nieuwste Net2-versies. Geldt dat ook voor 6.09, of alleen voor v7? En waar lezen we de firmwareversie op de Entry-apparaten af? (De 2.18 uit onze vorige mail is de versie van de Entry Configuration Utility op de server, niet per se die van de apparaten.)
> 2. Zet de installer de database vanzelf over van SQL Server 2012 Express (6.00) via 2017 (6.07) naar 2022 (6.09), of moeten we daar zelf iets voor doen?
> 3. Werkt de OEM Client Library van 6.00 nog met 6.09, of heeft de integratie een nieuwere versie van die bibliotheek nodig?
> 4. Draait 6.09 op Windows 11 Pro 24H2? Die versie staat niet op de compatibiliteitspagina.
> 5. Wat vervangt de SDK in v7, zodat we de leverancier van de integratie kunnen vragen naar een versie voor v7?
>
> Vraag 1 is voor ons het belangrijkst: daarvan hangt af of we vandaag kunnen beginnen. Als het lukt om vóór 12:00 te reageren, zou dat heel fijn zijn.
>
> Met vriendelijke groet,
> Losseny Diaby
> DZ Technologies

## 3b. Antwoord van Paxton-support (Jordi Snijders, 11 december 2026, 11:33)

Bericht `1a264aa266cbd1f4` (10:33 UTC), aan Losseny, geen cc. Handtekening en geciteerde mails weggelaten; zeven afbeeldingen
in de handtekening niet opgehaald.

> Beste Losseny,
>
> 1. Je schrijft dat Entry minimaal op firmware 3.0 SR4 moet zitten bij de nieuwste Net2-versies. Geldt dat ook voor 6.09, of alleen voor v7? En waar lezen we de firmwareversie op de Entry-apparaten af? (De 2.18 uit onze vorige mail is de versie van de Entry Configuration Utility op de server, niet per se die van de apparaten.)
> Dit geld ook voor versie 6.09. Dit kan je rechtstreeks op het toestel uitlezen.
> Het kan ook zijn dat de Entry toestellen verschillende firmware versies hebben.
> Op een buitenpost is dit sterretje sterretje drukken, de installateurscode invoeren en bevestigen met de belknop.
> Op deze manier kan je in het installateursmenu van het toestel.
> Dan bij info kan je de firmware versie controleren van het toestel.
>
> 2. Zet de installer de database vanzelf over van SQL Server 2012 Express (6.00) via 2017 (6.07) naar 2022 (6.09), of moeten we daar zelf iets voor doen?
> Ja dit wordt automatisch gedaan.
>
> 3. Werkt de OEM Client Library van 6.00 nog met 6.09, of heeft de integratie een nieuwere versie van die bibliotheek nodig?
> De SDK functioneert nog met versie 6.09.
> Echter zou ons advies wel zijn om met de integrator controleren of deze specifieke integratie wel functioneert met versie 6.09
>
> 4. Draait 6.09 op Windows 11 Pro 24H2? Die versie staat niet op de compatibiliteitspagina.
> Ja versie 6.09 werkt op Windows 11
>
> 5. Wat vervangt de SDK in v7, zodat we de leverancier van de integratie kunnen vragen naar een versie voor v7?
> Er is geen enkele SDK functie meer vanaf versie 7.
> Dit is alleen nog een Web API.
>
> Met vriendelijke groet,
>
> Jordi Snijders
> Technical and Sales Support Benelux

## 3c. Vraag van Losseny over een mislukte Entry-update (11 december 2026, 11:50)

Bericht `1a264b9e4c2ea442` (10:50 UTC), aan support@paxton-benelux.com, cc Dennie en Jona. Geschreven door Claude als
concept (vraag 3 toegevoegd door Claude), verstuurd na "verstuur maar". Aanleiding: Dennie vroeg om 11:39 "Kan je defect
defineren? Kwestie van factory reset?"

> Beste Jordi,
>
> Dank voor je snelle antwoord. Dat helpt ons veel.
>
> Als de Entry-toestellen onder 3.0 SR4 zitten, moeten we ze eerst bijwerken. Het schip ligt in de VS, dus we willen dat op afstand doen, met iemand van de bemanning bij de toestellen. Voordat we dat met de klant bespreken, willen we het risico goed kunnen uitleggen:
>
> 1. Wat gebeurt er als een firmware-update van een Entry-toestel mislukt? Is dat op te lossen met een factory reset of door de firmware opnieuw te laden, of moet het toestel dan vervangen worden?
> 2. Kan dat herstel op afstand, of moet er iemand met de juiste apparatuur ter plaatse zijn?
> 3. Raakt een toestel bij een factory reset zijn instellingen kwijt, en moeten we die daarna opnieuw instellen?
>
> Met vriendelijke groet,
> Losseny Diaby
> DZ Technologies

## 3d. Antwoord van Paxton-support (Jordi Snijders, 11 december 2026, 12:06)

Bericht `1a264c8a5c4eb8ce` (11:06 UTC), aan Losseny, geen cc. Handtekening en citaten weggelaten.

> Beste Losseny,
>
> 1. Wat gebeurt er als een firmware-update van een Entry-toestel mislukt? Is dat op te lossen met een factory reset of door de firmware opnieuw te laden, of moet het toestel dan vervangen worden?
> Hier is niet een eenduidig antwoord op te geven. Als een update faalt is de vraag of het toestel nog wel benaderbaar is en er opnieuw de firmware naar toe is te sturen voor een 2e poging.
>
> 2. Kan dat herstel op afstand, of moet er iemand met de juiste apparatuur ter plaatse zijn?
> Entry benaderen/configureren en updaten moet altijd lokaal gedaan worden.
> Bijvoorbeeld met een laptop in hetzelfde Vlan waar de Entry modules zitten.
> Daarnaast wordt dit altijd via IPV6 gedaan ipv IPV4.
>
> 3. Raakt een toestel bij een factory reset zijn instellingen kwijt, en moeten we die daarna opnieuw instellen?
> Ja bij een factory reset zal het Entry toestel terug naar fabrieksinstellingen staan.
>
> Met vriendelijke groet,
>
> Jordi Snijders
> Technical and Sales Support Benelux

## 3e. Vraag van Losseny over Entry vanaf de server (11 december 2026, 12:21)

Bericht `1a264d5d2be23c5b` (11:21 UTC), aan support@paxton-benelux.com, cc Dennie en Jona. Geschreven door Claude als concept
(een aanname in vraag 1 hersteld vóór verzending: dat de server in hetzelfde VLAN zit als de toestellen, is niet bekend);
verstuurd na "verstuur maar". Aanleiding: besluit Losseny, 11 december 2026: "laten we proberen zoveel mogelijk vandaag te
updaten".

> Beste Jordi,
>
> Dank je. We willen vandaag eerst Entry bijwerken en daarna Net2. Daarvoor nog een paar vragen:
>
> 1. Op de Net2-server (Windows 10, met IPv6) staat de Net2 Entry Configuration Utility 2.18. Telt het als "lokaal" als we de update vanaf die server doen, via TeamViewer, met iemand van de bemanning bij de toestellen? Voorwaarde is dan natuurlijk dat de server in hetzelfde VLAN zit als de toestellen; dat kijken we nu na.
> 2. Met welk programma stuur je de firmware naar de toestellen: de Entry Configuration Utility? Kan versie 2.18 van de utility de nieuwere firmware (3.0 SR5, 3.1 SR1 en de nieuwste) versturen, of moeten we de utility eerst bijwerken?
> 3. Toont de Entry Configuration Utility de firmwareversie van elk toestel, zodat we die zonder installateurscode kunnen aflezen?
> 4. Moeten de buitenposten en de monitoren allemaal bijgewerkt worden, of alleen de buitenposten?
>
> Met vriendelijke groet,
> Losseny Diaby
> DZ Technologies

## 3f. Antwoord van Paxton-support (Jordi Snijders, 11 december 2026, 13:19)

Bericht `1a2650c13ea46965` (12:19 UTC), aan Losseny, geen cc. Handtekening en citaten weggelaten. Geen reactie nodig (alle
vragen beantwoord; Claude, 11 december 2026).

> Beste Losseny,
>
> 1. Op de Net2-server (Windows 10, met IPv6) staat de Net2 Entry Configuration Utility 2.18. Telt het als "lokaal" als we de update vanaf die server doen, via TeamViewer, met iemand van de bemanning bij de toestellen? Voorwaarde is dan natuurlijk dat de server in hetzelfde VLAN zit als de toestellen; dat kijken we nu na.
> Dat klopt.
>
> 2. Met welk programma stuur je de firmware naar de toestellen: de Entry Configuration Utility? Kan versie 2.18 van de utility de nieuwere firmware (3.0 SR5, 3.1 SR1 en de nieuwste) versturen, of moeten we de utility eerst bijwerken?
> De Entry Configuration Utility installeren per versie.
> Dus als de huidige modules op versie 2.18 staan -> de 2.19 installeren en alles van 2.18 naar 2.19 updaten.
> Daarna de 3.0 installeren en alles van 2.19 naar 3.0 updaten.
> In stappen het systeem updaten.
>
> 3. Toont de Entry Configuration Utility de firmwareversie van elk toestel, zodat we die zonder installateurscode kunnen aflezen?
> In de nieuwste Entry software versies doet ie dat wel maar bij oude versies zoals bij 2.19 zal dit er niet in zitten helaas.
> Om te updaten dient er zoiezo altijd een installteurscode nodig zijn om uberhaupt in de software te kunnen inloggen.
>
> 4. Moeten de buitenposten en de monitoren allemaal bijgewerkt worden, of alleen de buitenposten?
> Ja zowel de buiten als binnenposten.
>
> Met vriendelijke groet,
>
> Jordi Snijders
> Technical and Sales Support Benelux

## 3g. Vraag van Losseny over het reservepaneel (11 december 2026, 16:19)

Bericht `1a265b042e1c7494` (15:19 UTC), aan support@paxton-benelux.com, cc Dennie en Jona. Geschreven door Claude als concept,
verstuurd na "verstuur maar". Let op: verstuurd terwijl de melding van 3.1 SR1 nog niet binnen was; de zin "Elke stap ging
goed" bleek daarna te kloppen (Losseny: "is bijgewerkt kwam gewoon later aan").

> Beste Jordi,
>
> Dank voor je hulp vandaag. Het Entry-paneel dat in gebruik is, hebben we vanaf de Net2-server stap voor stap bijgewerkt: 2.18 > 2.19 > 2.21 > 3.0 SR5 > 3.1 SR1. Elke stap ging goed. De laatste stap naar de nieuwste versie doen we nu.
>
> Aan boord is ook een reservepaneel van hetzelfde type (touchscreen). Dat staat nog op 2.18.6912 en heeft hetzelfde vaste IP-adres als het paneel in gebruik. We geven het tijdelijk een ander adres, zodat beide panelen op het netwerk kunnen.
>
> Onze vragen:
> 1. Hoe werken we het reservepaneel bij vanaf 2.18, nu op de Net2-server al een nieuwere Entry Configuration Utility staat? Kunnen we de oudere utility (2.19) opnieuw installeren, en moeten we de nieuwere daarvoor eerst verwijderen?
> 2. Mogen we het reservepaneel in plaats daarvan bijwerken vanaf een andere pc in hetzelfde VLAN (Windows 11, nog zonder Entry-software), door daar stap voor stap 2.19, 2.21, 3.0 SR5, 3.1 SR1 en de nieuwste te installeren?
> 3. Ziet een oudere utility ook het paneel dat al op de nieuwste versie staat, en kan die daar iets mee doen? We zouden bij de firmware-update steeds alleen het reservepaneel aanvinken.
> 4. Kan het reservepaneel na de update weer hetzelfde vaste IP-adres en dezelfde instellingen krijgen als het paneel in gebruik, zodat het een reserve blijft die we bij een storing direct kunnen wisselen?
>
> Met vriendelijke groet,
> Losseny Diaby
> DZ Technologies

## 3h. Antwoord van Paxton-support (Jordi Snijders, 11 december 2026, 16:42)

Bericht `1a265c589e4ddbe1` (15:42 UTC), aan Losseny, geen cc. Handtekening en citaten weggelaten. Geen reactie nodig.

> Beste Losseny,
>
> Onze vragen:
> 1. Hoe werken we het reservepaneel bij vanaf 2.18, nu op de Net2-server al een nieuwere Entry Configuration Utility staat? Kunnen we de oudere utility (2.19) opnieuw installeren, en moeten we de nieuwere daarvoor eerst verwijderen?
> Dan moet je toch weer de huidige Entry versie deinstalleren en de oude 2.19 opnieuw installeren.
>
> 2. Mogen we het reservepaneel in plaats daarvan bijwerken vanaf een andere pc in hetzelfde VLAN (Windows 11, nog zonder Entry-software), door daar stap voor stap 2.19, 2.21, 3.0 SR5, 3.1 SR1 en de nieuwste te installeren?
> Dit zou wel moeten kunnen als het binnen hetzelfde Vlan betreft.
> Echter kan er maar 1 pc tegelijk met de Entry software op een netwerk tegelijk ingelogd zijn.
>
> 3. Ziet een oudere utility ook het paneel dat al op de nieuwste versie staat, en kan die daar iets mee doen? We zouden bij de firmware-update steeds alleen het reservepaneel aanvinken.
> Als het goed is ziet men wel alle Entry modules in de software maar is het heel belangrijk om alleen de juiste paneel aan te vinken hierin.
> Het updaten van een paneel met een hele nieuwe versie naar een hele oude versie (grote downgrade) kan er voor zorgen dat een Entry paneel stuk gaat.
> Dus nooit downgraden van de Entry modules.
>
> 4. Kan het reservepaneel na de update weer hetzelfde vaste IP-adres en dezelfde instellingen krijgen als het paneel in gebruik, zodat het een reserve blijft die we bij een storing direct kunnen wisselen?
> In principe heeft het Entry systeem alleen IPV6 adressen nodig om te kunnen functioneren.
> Moeten de Entry panelen niet alleen naar onze monitoren bellen maar ook na onze Entry App of SIP bellen dan moet IPV4 ook aanstaan.
> Het is belangrijk om te weten dat meerdere toestellen niet hetzelfde IPV4 adres krijgen om een IP conflict te voorkomen.
>
> Met vriendelijke groet,
>
> Jordi Snijders
> Technical and Sales Support Benelux

## 4. Wat erin staat (samenvatting Claude, 11 december 2026)

| # | Wat Paxton zegt | Gevolg (voorstel Claude, nog geen besluit) |
|---|---|---|
| 1 | Van 6.00 eerst naar een versie tussen 6.06.11130 en 6.07.13622 (SR3), dan verder. Paxton noemt de tussenstap "6.7" | Pad voor de Sherpa: 6.00.7619 naar 6.07.13622, dan naar 6.09 |
| 2 | Windows 11: zie het compatibiliteitsschema | Zelf nakijken voor 6.09 (nieuwe NUC heeft Windows 11 24H2) [onbekend] |
| 3 | Net2 Lite blijft gratis in v7 | Geen licentie nodig |
| 4 | **De SDK werkt tot 6.9, niet met v7.** Advies: 6.9, of de integrator vragen naar een WebAPI-versie | CrewBoard (OEM Client Library) stopt met v7. Dus niet naar v7 zolang CrewBoard nodig is |
| 5 | Firmware terug kan in stappen, "niet wenselijk"; een mislukte firmware-update kan een hardware-reset van de Net2 Plus vragen | Deuren één voor één, niet onderbreken (zoals U5 al zegt) |
| 6 | Entry moet in stappen omhoog: 2.14 tot 2.19, 2.21, 3.0 SR5, 3.1 SR1, de nieuwste. Elke stap is verplicht. Minimaal 3.0 SR4 "als u gebruik maakt van de nieuwste Net2 versies". Risico op defecte apparatuur; liefst lokaal met een unmanaged switch | Of de eis van 3.0 SR4 ook voor 6.09 geldt: [onbekend]. Let op: "2.18" in onze vraag was de versie van de Configuration Utility, niet per se de firmware op de apparaten. Paxton las het als firmware |
| 7 | Engineer code van Entry: verborgen zwart knopje achter op de buitenpost, onder spanning indrukken; dan een nieuwe installateurscode kiezen voor het hele systeem | Kan alleen aan boord |

**Tegenstrijdig met eerdere bronnen:**
- De trainer zei op 10 december 2026 "uit mijn hoofd" 6.05, dan 6.07, dan in één keer naar 7. Paxton-support noemt geen
  6.05 en raadt v7 af voor deze situatie.
- Het plan van 10 december 2026 (Sherpa §2n, akkoord Dennie op de route) ging uit van v7.
