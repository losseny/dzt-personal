# Concept: feedback op de concept-WBSO-aanvraag 2027.1, aan Thomas (SubVice)

- **Wat het is:** de reactie van Losseny op het concept van de WBSO-aanvraag (C01, 11 december 2026).
- **Aan / cc:** Thomas Boerrigter (SubVice); cc Dennie en Arjan Kroes (SubVice).
- **Reageert op:** Gmail-thread `1a2659054777ee16`, "Concept WBSO-aanvraag 2027.1 (DZ Technologies BV)";
  vastgelegd in [mail/2026-12-11-concept-wbso-aanvraag-2027-subvice.md](mail/2026-12-11-concept-wbso-aanvraag-2027-subvice.md).
- **Stand:** versie 1, 16 december 2026, geschreven door Claude. **Niet verstuurd.** Thomas wil uiterlijk 17 december indienen.
- **Nog nodig vóór versturen:** het telefoonnummer van Losseny. Dennie moet het aantal medewerkers nog bevestigen.

## Besluiten van Losseny (punt voor punt besproken, 14 tot en met 16 december 2026)

| Punt | Besluit |
|---|---|
| Medewerkers | In loondienst: Sunna, Mahir, Dennie en Losseny (4). Over Dennie zei Losseny eerst van niet, later van wel: Dennie bevestigt. Jona en Jakub zijn stagiairs en tellen niet mee |
| S&O-medewerkers | 1: Losseny. Jona komt erbij zodra Jona in dienst is |
| Uren | 20 uur per week voor Losseny ("ja 20 uur per week lukt"); omgerekend door Thomas naar circa 920 per jaar. Geen uren voor Mahir |
| Uurloon | Vragen of RVO met 33 euro rekent (Handleiding WBSO 2027); het concept noemt 29 euro |
| Contactpersoon | Losseny en Dennie allebei, als dat kan |
| T1 en T5 | Allebei toevoegen aan de knelpunten |
| T2, T3, T4 | Nieuwe teksten akkoord; "bij onbekende impact blokkeert de code de actie" wordt een onderzoeksvraag |
| Programmeertaal | Voor nu C# en Python in gedachten; het onderzoek bepaalt per vraagstuk welke taal past |
| Fasering | Per vraagstuk; doorontwikkelen tot 31 december 2028 (verwachte datum) |

## De mail

Dag Thomas,

Dank voor het concept. De algemene omschrijving klopt en het is goed dat erin staat dat het aanroepen van de SDK zelf geen doel is. Op een aantal punten wil ik het graag aanpassen.

Medewerkers en uren
Het totaal aantal medewerkers is volgens mij 4: Sunna, Mahir, Dennie en ik. Dennie, klopt dat en sta jij zelf ook op de loonlijst? Het aantal S&O-medewerkers is 1, want voorlopig doe ik het onderzoek alleen. Voor Mahir vragen we dus geen uren aan, anders dan in de roadmap stond. Wil je de 1.200 uur aanpassen naar 920, op basis van mijn 20 uur per week? Voor de tweede ontwikkelaar volgen we je advies en nemen we eind Q1 contact op.

Contactpersoon en uurloon
Kunnen Dennie en ik allebei als contactpersoon op het formulier? Als er maar één kan, dan graag ik, mits dat mag zonder tekenbevoegdheid. Mijn telefoonnummer is [telefoonnummer]. In het concept staat een uurloon van € 29, terwijl de handleiding voor 2027 € 33 noemt. Kun je bevestigen dat RVO met € 33 rekent?

Twee vraagstukken ontbreken
Van de vijf vraagstukken uit de roadmap zijn er drie uitgewerkt. T1 en T5 staan niet bij de knelpunten, terwijl het herstel daar wel op voortbouwt. Ik wil ze er graag allebei bij. De oplossingsrichting en wat er nieuw aan is, kun je uit de roadmap halen.

T1: Neryx vraagt de toestand van camera's en servers nu elke 120 seconden op, waardoor storingen daartussen worden gemist. Bij het verwerken van gebeurtenissen uit XProtect is na een langere onderbreking niet bekend wat er ontbreekt. Meldingen zonder toestand, zoals sabotage, zijn dan niet terug te halen. Gebeurtenissen kunnen ook dubbel of in een andere volgorde binnenkomen. Onzeker is of de software betrouwbaar kan vaststellen welke gebeurtenissen ontbreken, zonder de Event Server merkbaar te belasten.

T5: Windows meldt alleen of een service draait, niet of hij nog iets verwerkt. Stilte kan op een storing wijzen, maar ook normaal zijn; dat verschilt per onderdeel van XProtect. Onzeker is of er per onderdeel een signaal bestaat dat een vastgelopen service betrouwbaar onderscheidt van een rustige, zonder valse meldingen.

Bevroren beeld (T3)
Het concept beschrijft alleen de meting op de werkplek. We meten ook aan de serverkant, anders weten we niet of het aan de camera of aan de werkplek ligt. Mijn voorstel voor de knelpunten:

Een camera kan bereikbaar zijn en in XProtect als goed worden gemeld, terwijl het beeld is bevroren. Dat moet worden onderscheiden van een rustige scène, een geminimaliseerd venster, een offline camera, een overbelaste werkplek en een camera die alleen bij beweging beeld stuurt. Een eerste meting in Client Guardian registreert of een tegel nieuwe beelden ontvangt, maar niet wat de operator op het scherm ziet. Deze meting is nog niet met echt camerabeeld getest. Onzeker is welke combinatie van signalen van de server en de werkplek betrouwbaar uitsluitsel geeft zonder valse meldingen, ook onder belasting en bij verschillende cameramerken. De meting mag de werkplek en de recording server niet merkbaar belasten.

Bij de oplossingsrichting graag toevoegen: Aan de serverkant wordt met tijdstempels van frames vastgesteld of er nieuwe beelden van de camera binnenkomen. Die uitkomst wordt gecombineerd met de meting op de werkplek.

Opname op beweging (T4)
Er staat nu dat de functie die we nog gaan bouwen valse meldingen geeft. Het waren onze eerdere pogingen die dat deden. Mijn voorstel:

Een camera die op beweging opneemt en niets wegschrijft, kan in orde zijn of kapot. Van buitenaf is dat verschil niet te zien. In de praktijk meldden 88 camera's dat ze online waren en opnamen, terwijl 18 daarvan al 25 uur tot 5,2 dagen niets hadden weggeschreven en 7 nog nooit iets. Welke opname wordt verwacht, moet worden afgeleid uit tekstvelden van XProtect waarvan de betekenis niet is gedocumenteerd. Eerdere pogingen daartoe gaven valse meldingen. Onzeker is of de opnameregels bij verschillende inrichtingen betrouwbaar zijn af te leiden en welke onafhankelijke bron aantoont dat er iets had moeten worden opgenomen. De controle mag de recording server bovendien niet merkbaar belasten.

Herstel met nameting (T2)
De nadruk ligt nu op de communicatie per merk, maar dat is bekende techniek. Het nieuwe is dat we vooraf bepalen wat een actie raakt en achteraf aantonen dat de storing weg is. Mijn voorstel:

Een geslaagd commando bewijst niet dat de storing is verholpen. Per soort storing is niet vanzelfsprekend welke onafhankelijke meting dat wel aantoont. Vooraf is ook niet duidelijk wat een actie raakt: het schakelen van een PoE-poort, een uplink of een apparaat met meerdere kanalen kan meer stilleggen dan de camera met de storing. Daarnaast kunnen andere watchdogs op dezelfde machine tegelijk ingrijpen. Onzeker is of er voor elke soort storing een betrouwbare onafhankelijke nameting bestaat, wat terugdraaien betekent als een reeks stappen half lukt en hoe de schade beperkt blijft als de diagnose fout is.

Bij de oplossingsrichting graag toevoegen: Vóór elke wijzigende stap wordt de oude toestand vastgelegd, zodat waar mogelijk kan worden teruggedraaid.

Op pagina 4 en 5 staat dat de code een actie blokkeert bij onbekende impact. Dat ligt nog niet vast. Liever: Onderzocht wordt wanneer een actie bij onbekende impact moet worden geblokkeerd.

Programmeertalen
C# staat nu op veel plekken als vaste keuze, maar dat geldt alleen voor de plug-in in de Smart Client. Wil je het op de andere plekken weghalen? Ook Angular klopt niet. De eerste alinea op pagina 5 kan dit worden:

Voor nu hebben we C# en Python in gedachten. De plug-in voor de XProtect Smart Client wordt in C# ontwikkeld. Voor de overige onderdelen staat de taal nog niet vast: de uitkomsten van het onderzoek bepalen per vraagstuk welke taal het meest geschikt is, bijvoorbeeld op basis van de belasting van de server en de beschikbare interfaces van XProtect. De oplossing wordt altijd vastgelegd in een formele programmeertaal. PowerShell wordt gebruikt voor het uitlezen van gegevens en het uitvoeren van beheertaken. Voor de gebruikersinterface wordt JavaScript gebruikt.

Fasering
We werken per vraagstuk en testen niet pas in het vierde kwartaal. Kan de fasering zo?
- Onderzoek, ontwikkeling en eerste proeven T1, T3 en T4: 30 september 2027
- Onderzoek, ontwikkeling en eerste proeven T2 en T5: 31 december 2027
- Verder onderzoek en doorontwikkeling van wat dan nog technisch onzeker is: 31 december 2028

In de roadmap staat een looptijd van 1 jaar. Dat gaat over deze aanvraag; het onderzoek loopt daarna door. De laatste datum is een verwachting. Kan die later nog schuiven?

Als de teksten te lang zijn voor het formulier, kort ze dan gerust in, zolang alle vijf de vraagstukken erin blijven. Kun je ons de aangepaste versie sturen voordat je hem indient? Dan kijken Dennie en ik er meteen naar.

Met vriendelijke groet,
Losseny Diaby
DZ Technologies
