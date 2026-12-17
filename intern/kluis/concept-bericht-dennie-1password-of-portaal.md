# Concept: bericht aan Dennie, werkt de engineer in 1Password of in ons portaal?

- **Wat het is:** concept, opgesteld door Claude op 17 december 2026. **Niet verstuurd.** Losseny over versie 1: *"ja klopt, maar nog 1 ding"* (groeperen).
- **Aan:** Dennie, cc Jona; per mail of WhatsApp: nog te kiezen
- **Reageert op:** thread-id `1a27e21fbe6f9286`, bericht `1a27efaed887778b` ([mail](mail/2026-12-16-1password-voorkeur-dennie-en-rapport-jona.md))
- **Nog apart te melden voor de keuze:** de back-up van 1Password is niet versleuteld ([onderzoek](onderzoek-1password-punten-dennie.md), punt 6)

- **Feedback Losseny op versie 2** (17 december 2026): meer context bij bouwen en oplossen; back-up erbij; uitleggen waarom de offline functie van 1Password
  niet past (abonnementen); ordenen eruit. Eerst bespreken, dan versie 3.

- **Besluit Losseny, 17 december 2026:** *"ja allebei testen, schrijf versie 3"*.

- **Feedback Losseny op versie 3** (17 december 2026): uitleggen waarom My DZT dan niet meer nodig is, *"want dat leid ook tot de account problemen"*; *"nog een keer hoe
  de offline functie zou moeten werken"*.

## Versie 4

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
