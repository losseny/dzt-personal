# Concept: bericht aan Dennie, werkt de engineer in 1Password of in ons portaal?

- **Wat het is:** concept, opgesteld door Claude op 17 december 2026. **Versie 7 is verstuurd** door Claude op 17 december 2026 aan Dennie en Jona (bericht `1a285713f1d094e7`), na akkoord van Losseny: *"ja verstuur hem naar dennie en jona"*. Losseny over versie 1: *"ja klopt, maar nog 1 ding"* (groeperen).
- **Aan:** Dennie, cc Jona; per mail of WhatsApp: nog te kiezen
- **Reageert op:** thread-id `1a27e21fbe6f9286`, bericht `1a27efaed887778b` ([mail](mail/2026-12-16-1password-voorkeur-dennie-en-rapport-jona.md))
- **Nog apart te melden voor de keuze:** de back-up van 1Password is niet versleuteld ([onderzoek](onderzoek-1password-punten-dennie.md), punt 6)

- **Feedback Losseny op versie 2** (17 december 2026): meer context bij bouwen en oplossen; back-up erbij; uitleggen waarom de offline functie van 1Password
  niet past (abonnementen); ordenen eruit. Eerst bespreken, dan versie 3.

- **Besluit Losseny, 17 december 2026:** *"ja allebei testen, schrijf versie 3"*.

- **Feedback Losseny op versie 3** (17 december 2026): uitleggen waarom My DZT dan niet meer nodig is, *"want dat leid ook tot de account problemen"*; *"nog een keer hoe
  de offline functie zou moeten werken"*.

- **Besluit Losseny, 17 december 2026** (My DZT wordt een app zoals het teamportaal): *"ja akkoord, ga nog een keer met de mail skill erlangs"*.
- **Nagelopen met de skill door Claude:** kopjes als gewone regel; begint bij wat Losseny wil; "maar bij een kluis" eruit, want Dennie wil juist een kluis per schip; de vraag van Dennie
  over een onbereikbaar portaal beantwoord.

- **Besluit Losseny, 17 december 2026** (link bij een storing, offline bekijken als open vraag): *"ja eens, zet het in de mail"*.

- **Besluit Losseny, 17 december 2026** (eigen accounts met envelop, en Keeper in de proef): *"ja allebei, schrijf versie 7 van de mail"*.

## Versie 7 (verstuurd)

Hallo Dennie en Jona,

Het liefst laat ik de klant alleen in My DZT werken. De engineer op het schip ziet daar de wachtwoorden en past ze daar ook aan, met een kluis erachter waar de klant niets van merkt. Zo staat elk wachtwoord maar op één plek en werken de engineer en het portaal met hetzelfde wachtwoord, zoals jij ook wilt, Dennie.

De engineer in de 1Password-app
Met de app kan de engineer offline een wachtwoord invullen, dat klopt. Maar in diezelfde app staan dan ook alle andere wachtwoorden van het schip, dus voor wachtwoorden hoeft de engineer dan niet meer naar My DZT. De klant heeft dan twee plekken en elke engineer heeft ook een account in 1Password nodig. Neemt de klant zelf een abonnement, dan moeten wij bij elke klant apart toegang krijgen, anders kunnen we de wachtwoorden niet lezen. Zetten we de engineers als gast in ons account, dan zitten er 20 gasten bij voor alle schepen samen en betalen we daarna bij. Bij elke wissel van de bemanning moeten we het dan op twee plekken aanpassen.

Zonder internet een wachtwoord invullen
My DZT is nu een website die alleen met internet opent. We kunnen er een app van maken die de engineer op een laptop of telefoon zet, net als ons eigen portaal. De engineer meldt zich aan terwijl er nog internet is. Valt het internet daarna weg, dan blijft de app werken. Een nieuw wachtwoord wordt zo versleuteld dat het apparaat het zelf niet meer kan lezen en gaat naar de kluis zodra er weer internet is. In ons eigen portaal werkt dit al zo voor documentatie en notities. Voor wachtwoorden moeten we het versleutelen nog maken, net als een scherm waar de klant een wachtwoord kan toevoegen en wijzigen. Het nadeel is dat een nieuw wachtwoord weg is als het apparaat kwijtraakt voordat er internet is.

Zonder internet bij een wachtwoord komen
Je vroeg hoe de engineer bij een wachtwoord komt als het portaal onbereikbaar is. Ik zou ervoor zorgen dat dat bijna nooit nodig is, door elke engineer een eigen account op de server te geven. Daarmee kan die ook zonder internet inloggen, want de server controleert dat zelf. Gaat iemand van boord, dan zetten we alleen dat account uit. Voor nood ligt het beheerderswachtwoord in een dichte envelop in de kluis van de kapitein. Is die open geweest, dan wijzigen we het wachtwoord zodra er weer internet is en komt er een nieuwe envelop. Zo hoeven we geen wachtwoorden leesbaar te maken op het apparaat van de engineer. Apparaten met maar één account, zoals sommige camera's en switches, houden wel een gedeeld wachtwoord. Dat kan ook in de envelop. Ligt alleen ons portaal eruit, dan kunnen we vanuit de kluis een link sturen die na een tijd verloopt.

Welke kluis
Ik heb ook verder gekeken dan 1Password en Bitwarden. 1Password heeft geen versleutelde export en geen automatische back-up, dus dan moeten we die zelf versleutelen. Bij Bitwarden kun je offline niets wijzigen. Keeper kan het allebei. Je kunt er offline in wijzigen, een export met een wachtwoord versleutelen, toegang geven met een einddatum en ons portaal kan er wachtwoorden in lezen en schrijven. Keeper Business kost € 4 per gebruiker per maand, 1Password Business € 7,99. Voor de koppeling met ons portaal hebben we bij Keeper nog wel een betaalde extra nodig en die prijs moeten we opvragen. Er zijn ook minpunten. Offline vraagt Keeper geen tweede inlogstap en in 2017 zat er een ernstig lek in de browserextensie, dat wel snel is hersteld.

Testen voor we kiezen
Ik zou 1Password en Keeper allebei testen voor één testschip, met een testwachtwoord. Dat doen we met de stappen die jij beschrijft, dus offline wijzigen, kijken of het portaal daarna de nieuwe waarde leest, de toegang van de installateur en de log. Ik wil er ook bij testen of we een back-up echt kunnen terugzetten. Daarnaast doen we een kleine proef met offline invullen in My DZT. Daarna kiezen we op basis van wat werkt.

Dennie, wat vind jij van deze aanpak, vooral van de eigen accounts en de envelop? En is het goed als een testwachtwoord tijdens de proef versleuteld op het apparaat staat?

Groet,
Losseny

## Versie 6 (vervangen)

Hallo Dennie en Jona,

Het liefst laat ik de klant alleen in My DZT werken. De engineer op het schip ziet daar de wachtwoorden en past ze daar ook aan, met 1Password of Bitwarden als kluis erachter. Zo staat elk wachtwoord maar op één plek en werken de engineer en het portaal met hetzelfde wachtwoord, zoals jij ook wilt, Dennie.

De engineer in 1Password
Met de 1Password-app kan de engineer offline een wachtwoord invullen, dat klopt. Maar in diezelfde app staan dan ook de andere wachtwoorden van het schip. De engineer kan daar alles zien en aanpassen en hoeft er dus niet meer voor naar My DZT. De klant heeft dan twee plekken, 1Password voor de wachtwoorden en My DZT voor de rest.

Elke engineer heeft dan ook een account in 1Password nodig en daar wordt het rommelig. Neemt de klant zelf een abonnement, dan moeten wij bij elke klant apart toegang krijgen en moet de klant een koppeling maken voor ons portaal, anders kunnen we de wachtwoorden niet lezen. Zetten we de engineers als gast in ons account, dan zitten er 20 gasten bij voor alle schepen samen en betalen we daarna bij. Wisselt de bemanning, dan moeten we dat op twee plekken aanpassen. In My DZT is het één account voor alles. Omdat het ons eigen portaal is, kunnen we het later ook zo maken dat de klant de bemanning zelf toevoegt en weghaalt.

Zonder internet in My DZT
My DZT is nu een website die alleen met internet opent. We kunnen er een app van maken die de engineer op een laptop of telefoon zet, net als ons eigen portaal. De engineer meldt zich aan terwijl er nog internet is. Valt het internet daarna weg, dan blijft de app werken. Een nieuw wachtwoord wordt op het apparaat zo versleuteld dat het apparaat het zelf niet meer kan lezen en de engineer ziet dat het nog niet is verstuurd. Zodra er weer internet is en de app open staat, gaat het vanzelf naar de kluis en verdwijnt het van het apparaat. Heeft iemand anders hetzelfde wachtwoord intussen ook gewijzigd, dan laat de app beide zien en kies je welke klopt.

In ons eigen portaal werkt dit al zo voor documentatie en notities, dus we beginnen niet vanaf nul. Wat erbij moet komen is een scherm waar de klant een wachtwoord kan toevoegen en wijzigen. Ook het versleuteld bewaren moeten we nog maken, want wachtwoorden doen nu bewust niet mee met offline. Het nadeel is dat een nieuw wachtwoord weg is als het apparaat kwijtraakt voordat er internet is.

Als het portaal onbereikbaar is
Je vroeg hoe de engineer dan bij een wachtwoord komt. Ligt alleen het portaal eruit, dan kunnen we vanuit de kluis een link sturen die na één keer bekijken verloopt. Heeft het schip zelf geen internet, dan werkt dat niet en heb ik nog geen goede oplossing. We kunnen een paar wachtwoorden versleuteld op het apparaat zetten, maar dan moet dat apparaat ze ook kunnen openen. Dat is een groter risico dan alleen invullen en ik wil eerst testen of we dat veilig genoeg krijgen. Hoe belangrijk is het voor jou dat de engineer ze ook zonder internet kan bekijken?

De back-up
1Password heeft geen versleutelde export en ook geen automatische back-up. Een medewerker schreef in oktober op hun forum dat er geen plannen voor bekend zijn. We kunnen de export wel zelf versleutelen, maar dat is handwerk en tot die tijd is het bestand gewoon leesbaar. Bitwarden kan het wel versleuteld, ook met een script.

Allebei testen
Ik zou allebei testen voor één testschip, met een testwachtwoord. De proef met 1Password doen we zoals jij die beschrijft, met de installateur en de log erbij. Daarnaast doen we een kleine proef in My DZT, waarin we ook kijken hoe veilig we wachtwoorden op het apparaat kunnen zetten. In allebei wijzigen we offline een wachtwoord en kijken we of het daarna goed aankomt. Bij 1Password wil ik ook weten of we een back-up echt kunnen terugzetten en of een gast offline kan wijzigen, want dat laatste kon ik niet terugvinden. Daarna kiezen we op basis van wat werkt.

Dennie, wat vind jij? En is het goed als een testwachtwoord tijdens de proef versleuteld op het apparaat staat?

Groet,
Losseny

## Versie 5 (vervangen)

Hallo Dennie en Jona,

Het liefst laat ik de klant alleen in My DZT werken. De engineer op het schip ziet daar de wachtwoorden en past ze daar ook aan, met 1Password of Bitwarden als kluis erachter. Zo staat elk wachtwoord maar op één plek en werken de engineer en het portaal met hetzelfde wachtwoord, zoals jij ook wilt, Dennie.

De engineer in 1Password
Met de 1Password-app kan de engineer offline een wachtwoord invullen, dat klopt. Maar in diezelfde app staan dan ook de andere wachtwoorden van het schip. De engineer kan daar alles zien en aanpassen en hoeft er dus niet meer voor naar My DZT. De klant heeft dan twee plekken, 1Password voor de wachtwoorden en My DZT voor de rest.

Elke engineer heeft dan ook een account in 1Password nodig en daar wordt het rommelig. Neemt de klant zelf een abonnement, dan moeten wij bij elke klant apart toegang krijgen en moet de klant een koppeling maken voor ons portaal, anders kunnen we de wachtwoorden niet lezen. Zetten we de engineers als gast in ons account, dan zitten er 20 gasten bij voor alle schepen samen en betalen we daarna bij. Wisselt de bemanning, dan moeten we dat op twee plekken aanpassen. In My DZT is het één account voor alles. Omdat het ons eigen portaal is, kunnen we het later ook zo maken dat de klant de bemanning zelf toevoegt en weghaalt.

Zonder internet in My DZT
My DZT is nu een website die alleen met internet opent. We kunnen er een app van maken die de engineer op een laptop of telefoon zet, net als ons eigen portaal. De engineer meldt zich aan terwijl er nog internet is. Valt het internet daarna weg, dan blijft de app werken. Een nieuw wachtwoord wordt versleuteld op het apparaat bewaard, met de melding dat het nog niet is verstuurd. Zodra er weer internet is en de app open staat, gaat het vanzelf naar de kluis en verdwijnt het van het apparaat. Heeft iemand anders hetzelfde wachtwoord intussen ook gewijzigd, dan laat de app beide zien en kies je welke klopt.

In ons eigen portaal werkt dit al zo voor documentatie en notities, dus we beginnen niet vanaf nul. Wat erbij moet komen is een scherm waar de klant een wachtwoord kan toevoegen en wijzigen. Ook het versleuteld bewaren moeten we nog maken, want wachtwoorden doen nu bewust niet mee met offline. Er zijn ook twee nadelen. Raakt het apparaat kwijt voordat er internet is, dan is het nieuwe wachtwoord weg. En je vroeg hoe de engineer bij een wachtwoord komt als het portaal onbereikbaar is. Dat is hiermee nog niet opgelost, want offline kun je alleen invullen. Willen we bestaande wachtwoorden ook offline laten zien, dan staan ze allemaal op het apparaat van de engineer.

De back-up
1Password heeft geen versleutelde export en ook geen automatische back-up. Een medewerker schreef in oktober op hun forum dat er geen plannen voor bekend zijn. We kunnen de export wel zelf versleutelen, maar dat is handwerk en tot die tijd is het bestand gewoon leesbaar. Bitwarden kan het wel versleuteld, ook met een script.

Allebei testen
Ik zou allebei testen voor één testschip, met een testwachtwoord. De proef met 1Password doen we zoals jij die beschrijft, met de installateur en de log erbij. Daarnaast doen we een kleine proef in My DZT. In allebei wijzigen we offline een wachtwoord en kijken we of het daarna goed aankomt. Bij 1Password wil ik ook weten of we een back-up echt kunnen terugzetten en of een gast offline kan wijzigen, want dat laatste kon ik niet terugvinden. Daarna kiezen we op basis van wat werkt.

Dennie, wat vind jij? En is het goed als een testwachtwoord tijdens de proef versleuteld op het apparaat staat?

Groet,
Losseny

## Versie 4 (vervangen)

Hallo Dennie en Jona,

Mijn idee is dat de klant alleen in My DZT werkt. De engineer op het schip ziet daar de wachtwoorden en past ze daar ook aan. De kluis zit erachter, zonder dat de klant dat merkt. De engineer en het portaal gebruiken dan hetzelfde wachtwoord, zoals jij ook wilt, Dennie.

Als de engineer in de 1Password-app werkt, kan die offline een wachtwoord invullen. Maar in diezelfde app staan dan ook alle andere wachtwoorden van het schip, en die kan de engineer daar zien en aanpassen. Er is dan geen reden meer om daarvoor naar My DZT te gaan. De klant werkt dan voor de wachtwoorden in 1Password en voor de rest in My DZT.

Om in die app te kunnen werken heeft elke engineer ook een eigen account nodig, en daar wordt het lastig. Neemt de klant zelf een abonnement, dan moeten wij bij elke klant apart toegang krijgen en moet de klant een koppeling maken voor ons portaal, anders kunnen we de wachtwoorden niet lezen. Zetten we de engineer als gast in ons account, dan kan die maar bij één kluis en moeten wij het aanpassen bij elke wissel van de bemanning. Er zitten 20 gasten bij het abonnement, daarna betalen we bij. Ook voor My DZT heeft elke engineer een account nodig en ook daar moeten we het aanpassen als de bemanning wisselt. Maar dan is het één account voor alles, zonder abonnement per persoon. En omdat het ons eigen portaal is, kunnen we het later zo maken dat de klant zelf de bemanning toevoegt en weghaalt.

Offline zou in My DZT zo moeten werken. De engineer opent My DZT en meldt zich aan terwijl er nog internet is. Valt het internet daarna weg, dan blijft My DZT gewoon te openen. De engineer vult het nieuwe wachtwoord in en dat wordt versleuteld op het apparaat bewaard, met de melding dat het nog niet is verstuurd. Zodra er weer internet is en My DZT open staat, gaat het vanzelf naar de kluis en verdwijnt het van het apparaat. Heeft iemand anders hetzelfde wachtwoord intussen ook gewijzigd, dan laat My DZT beide zien en kies je welke klopt.

Dit hoeven we niet helemaal nieuw te bouwen. In ons eigen portaal werkt het al zo voor documentatie en notities. We moeten het dan ook in My DZT zetten, samen met een scherm waar de klant een wachtwoord kan toevoegen en wijzigen. Wachtwoorden doen in ons portaal nu bewust niet mee met offline, dus het versleuteld bewaren moeten we er nog bij maken. Het nadeel is dat een nieuw wachtwoord weg is als het apparaat kwijtraakt voordat er internet is.

Bij de back-up heb ik een beperking van 1Password gevonden. Er is geen versleutelde export en geen automatische back-up, en volgens een medewerker op hun forum zijn daar in oktober ook geen plannen voor bekend. We kunnen de export wel zelf versleutelen, maar dat is handwerk en tot die tijd is het bestand gewoon leesbaar. Bitwarden kan het wel versleuteld, ook met een script.

Ik stel voor dat we allebei testen voor één testschip, met een testwachtwoord. We doen de proef met 1Password zoals jij die beschrijft en daarnaast een kleine proef in My DZT. In allebei wijzigen we offline een wachtwoord en kijken we of het daarna goed aankomt. Bij 1Password testen we ook of een gast offline kan wijzigen, want dat kon ik niet terugvinden, en of we een back-up kunnen terugzetten. De toegang van de installateur en wie wat heeft opgevraagd nemen we ook mee. Daarna kiezen we op basis van wat echt werkt.

Dennie, ben je het daarmee eens? En is het voor jou goed als een wachtwoord tijdens de proef versleuteld op het apparaat staat?

Groet,
Losseny

## Versie 3 (vervangen)

Hallo Dennie en Jona,

Mijn idee is dat de klant alleen in My DZT werkt. De engineer op het schip ziet daar de wachtwoorden en past ze daar ook aan. De kluis zit erachter, zonder dat de klant dat merkt. De engineer en het portaal gebruiken dan hetzelfde wachtwoord, zoals jij ook wilt, Dennie.

Als de engineer in de 1Password-app werkt, is offline invullen opgelost, maar dan is My DZT voor de wachtwoorden niet meer nodig. Het wordt ook lastig met de accounts. Neemt de klant zelf een abonnement, dan moeten wij bij elke klant apart toegang krijgen en moet de klant een koppeling maken voor ons portaal. Zetten we de engineer als gast in ons account, dan kan die maar bij één kluis en moeten wij het aanpassen bij elke wissel van de bemanning. Er zitten 20 gasten bij het abonnement, daarna betalen we bij.

In My DZT kun je zonder internet nu nog niets invullen, maar de basis is er wel. In ons eigen portaal kun je al offline documentatie aanpassen en notities maken. Dat blijft op het apparaat staan en wordt verstuurd zodra er weer internet is. Dat moeten we dan ook in My DZT zetten, samen met een scherm waar de klant een wachtwoord kan toevoegen en wijzigen. Wachtwoorden doen nu bewust niet mee met offline, dus die zouden we versleuteld op het apparaat moeten laten wachten. Het nadeel is dat een nieuw wachtwoord weg is als het apparaat kwijtraakt voordat er internet is.

Bij de back-up heb ik een beperking van 1Password gevonden. Er is geen versleutelde export en geen automatische back-up, en volgens een medewerker op hun forum zijn daar in oktober ook geen plannen voor bekend. We kunnen de export wel zelf versleutelen, maar dat is handwerk en tot die tijd is het bestand gewoon leesbaar. Bitwarden kan het wel versleuteld, ook met een script.

Ik stel voor dat we allebei testen voor één testschip, met een testwachtwoord. We doen de proef met 1Password zoals jij die beschrijft en daarnaast een kleine proef in My DZT. In allebei wijzigen we offline een wachtwoord en kijken we of het daarna goed aankomt. Bij 1Password testen we ook of een gast offline kan wijzigen, want dat kon ik niet terugvinden, en of we een back-up kunnen terugzetten. De toegang van de installateur en wie wat heeft opgevraagd nemen we ook mee. Daarna kiezen we op basis van wat echt werkt.

Dennie, ben je het daarmee eens? En is het voor jou goed als een wachtwoord tijdens de proef versleuteld op het apparaat staat?

Groet,
Losseny

## Versie 2 (vervangen)

Hoi Dennie,

Voordat we met de proef met 1Password beginnen, wil ik één ding met je afstemmen. Als de engineer op het schip in de 1Password-app werkt, heeft hij ons portaal voor wachtwoorden eigenlijk niet meer nodig. Hij kan dan alles al in de app zien en aanpassen.

Mijn idee was dat de klant alleen in ons portaal werkt en daar zijn eigen wachtwoorden ziet en aanpast. De kluis zit er dan achter, zonder dat de klant dat merkt. Het nadeel is dat hij zonder internet niets kan invullen. Dat kunnen we oplossen, maar dan moeten we er wel iets voor bouwen.

Die kluis gebruiken we dan vooral zelf en daarom vind ik het belangrijk dat we de wachtwoorden goed kunnen ordenen. In Bitwarden kan dat per klant en daaronder per systeem. In 1Password heb je één lange lijst met kluizen en moet je het daarbinnen met tags doen.

Hoe vaak komt het voor dat een engineer een wachtwoord moet wijzigen terwijl er geen internet is? En wat heeft jouw voorkeur: werkt hij in 1Password of in ons portaal?

Groet,
Losseny
