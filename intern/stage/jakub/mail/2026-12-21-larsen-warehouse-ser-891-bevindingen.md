# Mail: opdracht Larsen Warehouse (SER-891): bevindingen, opdracht en heropening (21 en 22 december 2026)

Drie mails over de stageopdracht Larsen Warehouse van Jakub (ticket SER-891), op volgorde van datum: de bevindingen van Jona, de doorgestuurde opdracht van Dennie van 25 november 2026, en de reactie van Jakub dat hij het ticket heeft heropend.

- **Privacy (§6):** gaat over het werk van een stagiair; niet verder verspreiden dan de bron
- **Verwant:** [afspraken meeting 22 december 2026: tickets afronden](2026-12-22-afspraken-meeting-tickets-afronden-jona.md); [dagverslag Jakub, 22 december 2026](2026-12-22-dagverslag-jakub.md); [stageopdrachten Jakub](2026-12-01-stage-opdrachten-jakub.md)

## Mail 1: Jona, bevindingen opdracht Larsen Warehouse (21 december 2026)

- **Wat het is:** Jona brengt Losseny als stagebegeleider van Jakub op de hoogte van het verloop van SER-891 en stelt voor Jakub samen na de stand-up te spreken
- **Van / aan / cc:** van Jona van der Kroon (jona@dztechnologies.nl); aan Losseny; cc Dennie Zaad
- **Datum en tijd:** maandag 21 december 2026, 17:41 (16:41 UTC)
- **Waar het origineel staat:** Gmail, onderwerp "Bevindingen opdracht Jakub: Larsen Warehouse (SER-891)", thread-id `1a2997ac7e741df4`
- **Bijlagen:** geen
- **Vastgelegd door:** Claude, 23 december 2026, bij het ophalen van de mail op verzoek van Losseny (*"haal eerst mijn mails op"*)
- **Weggelaten:** niets (de mail heeft geen handtekening; de laatste zin eindigt zonder punt)

### De mail (letterlijk)

Hoi Losseny,

Als stagebegeleider van Jakub wil ik je op de hoogte brengen van hoe zijn
opdracht Larsen Warehouse (SER-891) is verlopen. Het ticket staat sinds 9
december op klaar, terwijl het grootste deel nog niet gedaan is.

Dennie heeft de opdracht op 25 november gemaild, met 9 december als
deadline. Er zaten vijf fases, achttien acceptatietesten en een lijst met
op te leveren documenten bij.

Waar Jakub van de opdracht is afgeweken:

   - Hij gebruikte een Cisco Catalyst 3650 in plaats van de Netgear-switch.
   - Hij deed geen factory reset, maar herstelde het wachtwoord en behield
   de oude configuratie. Daardoor staan er nog oude VLAN's op de switch. (mits
   deze er op stonden)
   - Hij testte de scheiding tussen CCTV en Office met één kabel, niet met
   twee apparaten tegelijk.
   - Hij sloot het ticket met het switchdeel als enige uitgevoerde
   onderdeel. De taken voor fase 3 t/m 5 staan in het portaal ook op klaar.

Volgens zijn eigen notitie staan nog open: DHCP, XProtect met StableFPS, de
mobile server, Smart Wall en map, de netwerktekening, de documentatie, de
bijlagen en de demo aan Dennie.

Waarom hij voor de Cisco koos en het ticket heeft gesloten, staat er niet
bij. Dat laatste heb ik hem vandaag in het ticket gevraagd. Ik wil graag
eerst zijn uitleg horen.

De XProtect-licentie voor fase 3 heb ik bewust nog niet geregeld. In de
opdracht staat dat Jakub bij mij begint voor de NUC en de licentie. Ik
wilde zien of hij daar zelf over zou beginnen terwijl hij met het
switchdeel bezig was, omdat dat laat zien of hij vooruitwerkt. Hij heeft
mij er niet over benaderd.

Uit het gesprek van vandaag begreep ik dat Jakub meer houvast wil bij
opdrachten en tickets. Corrigeer me als ik dat verkeerd heb begrepen. Deze
opdracht was naar mijn mening juist erg gedetailleerd. Misschien helpt het
hem meer om per fase een kort controlemoment te hebben dan om nog meer
uitleg op papier te krijgen.

Ik stel voor dat we hem samen na de standup spreken. Ik vind dit namelijk
wel schrijnend

## Mail 2: Jona stuurt de opdracht van Dennie door (22 december 2026)

- **Wat het is:** Jona stuurt Losseny zonder eigen tekst de opdracht door die Dennie op 25 november 2026 aan Jakub gaf
- **Van / aan / cc:** van Jona van der Kroon; aan Losseny; geen cc. Doorgestuurd bericht: van Dennie Zaad aan Jakub Wieczorek, cc Jona en Edwin Nieuwenhuyse
- **Datum en tijd:** dinsdag 22 december 2026, 10:14 (09:14 UTC); de doorgestuurde opdracht: woensdag 25 november 2026, 18:27
- **Waar het origineel staat:** Gmail, onderwerp "Fwd: Opdracht: Larsen Warehouse in het klein nabouwen (deadline 9 december)", thread-id `1a29d083371e85a7`
- **Bijlagen:** `en-US XT Lab Manual with Larsen Warehouse Specification v26.1.pdf`, niet geopend
- **Vastgelegd door:** Claude, 23 december 2026, bij het ophalen van de mail op verzoek van Losseny (*"haal eerst mijn mails op"*)
- **Weggelaten:** de handtekeningen van Jona en Dennie

### De mail (letterlijk)

---------- Forwarded message ---------
From: Dennie Zaad <dennie@dztechnologies.nl>
Date: Wed, 25 Nov 2026, 18:27
Subject: Opdracht: Larsen Warehouse in het klein nabouwen (deadline 9
december)
To: Jakub Wieczorek <jakub@dztechnologies.nl>
Cc: Jona Van der Kroon <jona@dztechnologies.nl>, Edwin Nieuwenhuyse <
edwin@dztechnologies.nl>

Hoi Jakub,

Hierbij je nieuwe opdracht. Je gaat de Larsen Warehouse-klant uit de
Milestone XT-training in het klein nabouwen op echte hardware: de
Netgear-switch, de NUC als server en een laptop van de stapel als werkplek.
De camera's doe je met StableFPS, we hebben geen ONVIF-camera's.

Bovenop de specificatie wil ik:

   - poort 1 t/m 10 voor CCTV en 11 t/m 15 voor office, gescheiden van
   elkaar, en poort 16 die bij allebei mag (daar komt de server)
   - een DHCP-server
   - inloggen via de webbrowser op de mobile server
   - een Smart Client met Smart Wall en een map met de camera's

Wat je oplevert: een netwerktekening en documentatie van alles wat je doet,
zo dat een collega het zonder jou kan nabouwen. Afsluiten doe je met een
demo van een kwartier aan mij.

De volledige opdracht, met acceptatietesten en fasering:
Opdracht Jakub: Larsen Warehouse in het klein nabouwen
<https://docs.google.com/document/d/1xqNAOif96IkC_jX-jojvNQzFXlNdE9dli5-hY7zFNwU/edit>
De lab manual met de specificatie zit als bijlage bij deze mail.

Begin bij Jona: hij moet akkoord geven op de NUC voordat je er iets op zet,
en hij regelt de licentie. Jona, kun jij een XProtect Corporate demo- of
NFR-licentie regelen? Edwin is je eerste aanspreekpunt voor de uitvoering.

Deadline is woensdag 9 december. De fases staan als taken voor je klaar in
het portaal.

Succes!

(De link naar het Google-document stond in de mail als doorverwijslink van Google; hier is alleen het adres van het document overgenomen, zonder de parameters van de doorverwijzing.)

## Mail 3: Jakub, SER-891 heropend (22 december 2026)

- **Wat het is:** Jakub antwoordt Jona dat het ticket niet op klaar had moeten staan, dat hij het heeft heropend; hij vraagt welke NUC hij mag gebruiken en hoe hij aan de XProtect-licentie komt
- **Van / aan / cc:** van Jakub Wieczorek (jakub@dztechnologies.nl); aan Jona van der Kroon; cc Losseny
- **Datum en tijd:** dinsdag 22 december 2026, 12:19 (11:19 UTC)
- **Waar het origineel staat:** Gmail, onderwerp "SER-891 larsen warehouse heropend", thread-id `1a29d7a48c804842`
- **Bijlagen:** een afbeelding zonder naam (png, waarschijnlijk uit de handtekening), niet geopend
- **Vastgelegd door:** Claude, 23 december 2026, bij het ophalen van de mail op verzoek van Losseny (*"haal eerst mijn mails op"*)
- **Weggelaten:** de handtekening van Jakub

### De mail (letterlijk)

Hoi Jona, dat klopt had niet op klaar moeten staan. Ik was bezig met de
opdracht en volgende ochtend heb ik switch afgemaakt en dacht dat ik klaar
was, dus ik moet volgende x nog alles nalopen ipv ticket afsluiten, had
toen ook een opdracht van dennie die op dezelfde dag klaar zou moeten zijn
dus wou zo snel mogelijk SER-891 afsluiten. Alleen het switchdeel is
gedaan, ik heb hem heropend en ga verder met DHCP. Welke NUC mag ik
gebruiken en kun je de XProtect-licentie regelen of kan ik hem zelf ergens
vinden?
