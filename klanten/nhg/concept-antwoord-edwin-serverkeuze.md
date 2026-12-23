# Concept: serverkeuze en opslag voor NHG, aan Edwin

- **Wat het is:** de serverkeuze en de controle van de opslag door Losseny (zijn deel volgens de verdeling van Dennie), met vragen aan Edwin en Jona
- **Aan / cc:** Edwin; cc Dennie en Jona (allen in de draad)
- **Reageert op:** de draad "Archiver NHG", thread-id `1a2901c5b23c9e5b`, laatste bericht Edwin 21 december 2026, 14:59 (`1a298e633ffd31d4`); [vastgelegd](mail/2026-12-19-archiver-nhg-dennie.md)
- **Bronnen** [gecontroleerd 23 december 2026]: [de prijzen](mail/2026-12-21-prijzen-servers-leveranciers.md) (Dutch IT: HPE DL20 Gen11 6325P, 32 GB,
  NS204i-u 2 x 480 GB, 2 x 16 TB SATA, 3YR WRTY, 3YR iLO, EUR 7.811,19 + Windows 11 Pro EUR 188,20 + transport EUR 25,00 = EUR 8.024,39, levertijd 6
  tot 8 weken; EET: PowerEdge R360 EUR 11.377,30 zonder samenstelling); [Cindy](mail/2026-12-21-offerte-archiver-nhg-edwin-cindy.md) (kast 56 cm,
  huidige Archiver 50,5 cm, Axis M3065-V en M5055); HPE: DL20 Gen11 38,2 cm diep (15,05 inch), 6325P 4 cores; Servnet (niet officieel): R360 rond
  53,5 cm zonder voorpaneel; QuickSpecs HPE: NS204i-u alleen voor opstarten, op het moederbord Intel VROC SATA.
- **Rekensom** (Claude): 9 camera's x 30 dagen = 23.328.000 camera-seconden. 16 TB / dat = 685.871 byte/s = 5,5 Mbit/s per camera; 12 TB = 4,1 Mbit/s;
  5,4 TB (huidige Archiver) = 1,85 Mbit/s. Bij 2,5 Mbit/s: 7,3 TB, 46% van 16 TB.
- **Niet nagekeken** [onbekend]: of Windows 11 Pro is toegestaan voor de XProtect-editie van NHG (de pagina's van Milestone waren niet uit te
  lezen); of de garantie on-site is; RAID-controller of VROC; rails; of de huidige Archiver de 30 dagen haalt.
- **Besluiten van Losseny (23 december 2026):** HPE DL20 Gen11 van Dutch IT; de vragen aan Joerie via Edwin; Windows via Jona; *"akkoord"*.
- **Stand:** versie 3, **verstuurd** op 23 december 2026 om 17:14 (Losseny: *"versturen maar"*), message-id `1a2a3ae7a5a9766d`, in de draad `1a2901c5b23c9e5b`

## De mail

Hoi Edwin,

De serverkeuze en de opslag liggen bij mij. Mijn keuze is de HPE DL20 Gen11 van Dutch IT Supplier. Hij is 38,2 cm diep en past dus ruim in de kast van 56 cm. Er zitten 2 × 16 TB, 32 GB geheugen, 3 jaar garantie en 3 jaar iLO bij. Met iLO kunnen we de server op afstand aan- en uitzetten en het scherm zien, ook als Windows niet meer opstart. Voor de reactietijden in Care is dat belangrijk. De offerte van EET kan ik niet goed vergelijken, omdat er niet in staat wat er in de Dell R360 zit. Volgens een vergelijkingssite is die ook rond 53,5 cm diep, en dat wordt krap in de kast. Paul van EET kan vanaf januari wel een eigen merk aanbieden, met next business day on-site, naar verwachting voor een lagere prijs. Als dat binnen onze planning past en dezelfde kwaliteit is, is het interessant om daarop te wachten.

De opslag is ruim genoeg. Met 2 × 16 TB in RAID 1 houden we 16 TB over. Daarmee kunnen 9 camera's 30 dagen continu opnemen tot gemiddeld 5,5 Mbit/s per camera. Dennie rekende met 2,5 Mbit/s; dan is de opslag nog niet voor de helft vol. De huidige Archiver houdt met 5,4 TB 30 dagen vast. Als dat klopt, zitten hun camera's nu onder de 2 Mbit/s.

Wil jij Joerie nog drie dingen vragen?
- Hoe komen de twee schijven van 16 TB in RAID 1: met de software-RAID op het moederbord (Intel VROC) of met een aparte RAID-controller? In de offerte staat geen controller voor deze schijven, en we willen weten hoe de opnames gespiegeld worden als er een schijf uitvalt.
- Zitten de rails erbij? Dennie vroeg om een server met rails.
- Is de garantie van 3 jaar on-site? Dat vroeg Dennie ook. Anders moeten we een kapot onderdeel zelf opsturen of ophalen.

En wil je Cindy vragen of de huidige Archiver de 30 dagen echt haalt? Dan weten we zeker dat 16 TB ruim genoeg is.

Jona, wil jij bij de editie van XProtect voor NHG nagaan of die op Windows 11 Pro mag? Zo niet, dan moet er Windows Server op. Joerie noemde daarvoor minimaal een licentie voor 16 cores.

Groet,
Losseny

## Opmerkingen van Losseny

- **Versie 1** (23 december 2026): *"1. akkoord 2. hoe bedoel je?? 3. als het al niet eerder in zat dan hoeft het er niet bij. en dat mag ik ook niet bepalen 4. is het nodig?? 5. je kan het zetten dat het interessant kan zijn om hier op te wachten als het binnen onze deadline past, als het hetzelfde kwaliteit is voor minder waarom niet."* Verwerkt in versie 2: geen bedrag (de prijs bepaalt Dennie), de zin over EET erbij, geen termijn. Punt 2 uitgelegd in het gesprek.
- **Versie 2** (23 december 2026): *"moeten hier iet context en uitleg waarom??"* bij de vragen aan Joerie en Cindy; daarna *"1. als het klopt dan oke 2. als het klopt dan oke 3. en zonder rails kunnen we hem niet goed in de kast hangen. waar baseer je dit op??"*. Verwerkt in versie 3: per vraag een korte reden; "naar verwachting"; de reden bij de rails weg (aanname van Claude zonder bron).
- **Verbetering, 24 december 2026:** de zin over EET ("niet goed vergelijken, omdat er niet in staat wat er in de Dell R360 zit") klopte niet; de bijlage geeft de samenstelling. Rechtgezet in [de correctie](concept-correctie-edwin-offerte-eet.md). Ook de diepte "rond 53,5 cm" was fout gelezen: de R360 is 58,5 cm zonder voorpaneel.
