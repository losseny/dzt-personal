# Voorbeelden: mails en berichten van Losseny

Letterlijk overgenomen uit Gmail (verzonden mail) en dzt-personal, op 12 december 2026, door Claude. Handtekeningen en
geciteerde eerdere mails weggelaten. **Of Losseny elk voorbeeld zelf schreef of met Claude:** te bevestigen door Losseny
([onbekend] op 12 december 2026). Mails die met Claude zijn opgesteld (vaak herkenbaar aan "Kort:" of "Hieronder")
horen hier niet in.

## 1. "Wachtwoordbeheer" aan Jona (27 november 2026, 10:40, cc Dennie en Amine, verstuurd vanaf iPhone)

Hallo Jona,

We gaan voor Bitwarden als wachtwoordmanager en key/secret beheer. Ik zou het fijn vinden als jij de uitrol oppakt.

Voordat je begint, wil ik graag even met je gaan zitten om de details scherper te krijgen.
Denk aan:
- hoe we de kluizen en collecties indelen
- wie welke rechten krijgt
- hoe we bestaande wachtwoorden overzetten
- afspraken rond 2FA en het delen van inloggegevens

Komt maandag 30 november of dinsdag 1 december jou uit? Laat maar weten wat het beste past, dan plan ik het in.

Groet,
Losseny

## 2. "Re: Bitwarden in de documentatie van het portaal: opzet en vraag" aan Dennie (27 november 2026, 12:59)

Hoi Dennie,

Dank voor de uitleg en de tekening. Ter context: mijn oorspronkelijke mail ging over de wachtwoorden en secrets van het
team zelf. Daarvoor kiezen we Bitwarden, en Jona pakt de uitrol op. Jouw mail gaat over de kluis van het portaal.

Hieronder staan mijn eerste ideeën en de vragen die ik nog heb. Behalve de keuze voor Bitwarden is er nog niets besloten,
en ik ben benieuwd wat jij ervan vindt.

De kluis van het portaal
Op basis van je mail en de tekening lijkt de kluis al te doen wat we voor klanten nodig hebben: de klant ziet alleen wat
wij markeren, pas na de code, en met een log. Als dat klopt, is mijn idee om de kluis te houden zoals hij is. Bitwarden
Secrets Manager zou alleen de sleutelopslag vervangen, terwijl het portaal de code, het tonen en de log toch zelf blijft
doen.

Ik heb de code en de werking van de kluis nog niet ingezien, dus dit zijn nog aannames. Concrete uitspraken kan ik pas
doen als ik dat heb gedaan. Kun je me toegang geven tot de repo, of een moment plannen om het samen door te lopen?

Wat ik dan in elk geval wil nagaan:
- De sleutel lijkt alleen in de DPAPI-store van de server te staan. Klopt dat? Zo ja, dan kunnen we de back-up niet meer
lezen als die server uitvalt. Dan moeten we een kopie van de sleutel elders bewaren en een herstel testen.
- Wordt bij het tonen eerst gecontroleerd of het item bij het project van de klant hoort?
- Is technisch afgedwongen dat de Claude-koppeling nooit wachtwoorden krijgt?

Wachtwoordbeheer en secrets van servers
Mijn idee is om Bitwarden Password Manager zelf te hosten. Een secrets manager voor onze servers wil ik liever niet zelf
hosten, maar onderbrengen bij een derde partij. De kandidaten die ik nu zie: Bitwarden Secrets Manager (cloud) of
Infisical, met OpenBao als mogelijke uitzondering later.
Wat ik nog moet uitzoeken:
- Werkt een self-hosted Password Manager goed samen met Secrets Manager in de cloud, of worden dat twee losse omgevingen?
- Hebben we nu al een secrets manager nodig, of is dat pas zo als er meer servers komen? Belangrijk dat we dit gelijk
goed doen, anders heb je dat we later alles moeten gaan rechtrekken en goed zetten.

Private keys
Los van wachtwoorden en secrets hebben we een paar private keys, zoals de signing key van First Mate en mogelijk de code
signing van de DLL. Mijn idee is dat die beter in een KMS passen dan in een wachtwoordmanager. Een KMS ondertekent zelf,
dus de key verlaat de KMS nooit, en elke handeling wordt vastgelegd. Ook hier zou ik kiezen voor een dienst van een derde
partij in plaats van zelf hosten. Weet jij welke keys er in het portaal en de andere diensten gebruikt worden, en waar
die nu staan?

Hosting
Hoe en waar worden het portaal en de andere diensten nu precies gehost? En zou het zinvol zijn om bijvoorbeeld de
self-hosted Bitwarden onder te brengen op iets als RunCloud, zodat updates, back-ups en certificaten op één plek beheerd
worden?

Wat vind jij?
Ik hoor graag hoe je naar deze ideeën kijkt. Zie je bezwaren, ontbreekt er iets, of zou je het anders aanpakken? Daarna
nemen we het samen door, het liefst zodra ik de kluis heb kunnen bekijken.

Groet,
Losseny

## 3. "Re: Monk modus en Planning" aan Dennie (5 december 2026, 18:33, cc Jona, Mahir, Edwin)

Hey,

De statusplek vind ik een goed idee. Naast waar iemand aan werkt en wanneer, zou ik er ook in zetten waar het werk
verricht wordt: op kantoor, thuis of bij de klant. Qua opzet kunnen we inspiratie halen uit Google Agenda, want die doet
dit goed.

De twee monk modus blokken per week voor Neryx zie ik graag als vaste blokken in de agenda, zodat iedereen vooraf weet
wanneer ik niet bereikbaar ben. Dan moeten we wel afspreken wie in die uren storingen en meldingen opvangt.

Stand-ups zijn zeker goed, maar dat staat voor mij los van de statusplek en het agenda-idee. De stand-up is er juist om
te bespreken wat er in je agenda staat. Ik had Dennie al gevraagd om stand-ups te gaan houden en dat zouden we nog met
zijn allen bespreken, dus laten we dat daar oppakken.

Groet,
Losseny

## 4. "Re: Monitoringmeldingen: wie pakt ze op?" aan Dennie (6 december 2026, 10:28, cc Jona en Mahir)

Hey,

Mijn voorkeur is een combinatie van 2 en 3, in lijn met wat Jona voorstelde. Per dag of per week is er één
verantwoordelijke. Die houdt de meldingen in de gaten en wijst ze toe, tijdens de stand-up en in het portaal, aan de hand
van wie beschikbaar is.

Escalatie
Het beste is escalatie voorkomen. Dat doen we door elkaar aan te spreken en de verantwoordelijke van die dag of week
daarop aan te spreken. Zolang die er bovenop zit en toewijst, zouden we niet tot een escalatie moeten komen. Gebeurt dat
toch omdat iedereen het te druk heeft, dan is dat een ander gesprek dat we apart moeten voeren.

Komt het toch tot een escalatie, bijvoorbeeld na 4 uur zonder eigenaar, dan:
- gaat er een mail uit;
- staat de melding duidelijk zichtbaar op de homepage van het portaal;
- komt de melding periodiek terug totdat iemand hem oppakt.
Het moet echt duidelijk zijn: dit is nog niet opgepakt, dit moet nu gebeuren.

Tegelijk oppakken
De stand-up zou dit moeten voorkomen: daar wordt elke melding aan één persoon toegewezen, en de verantwoordelijke zet dat
ook in het portaal. Mocht het toch voorkomen, dan moet het portaal het simpelweg niet toestaan: staat er al iemand op de
ticket, dan kan een ander hem niet meer oppakken.

Werken er op een wonderbaarlijke manier toch twee mensen aan dezelfde ticket, dan is het misgegaan bij de stand-up en is
er niemand toegewezen in het portaal. Dan is dat weer een gesprek met de groep over hoe dit heeft kunnen gebeuren.

Groet,
Losseny

## 5. Korte antwoorden

"Re: Concept voorstel Bitwarden self-hosted" aan Jona (5 december 2026, 18:33):

Hoi Jona,

Ik heb je mail gelezen. Ik probeer je voorstel dit weekend door te lezen en laat je zo snel mogelijk weten wat ik ervan
vind.

Groet,
Losseny

"Re: CAM14: IP, firmware en switch" (9 december 2026, vanaf iPhone):

We hebben hem.

"Re: Milestone TC1, 2 t/m 4 december: training en hotel" aan Dennie (27 november 2026):

yes bedankt! Heb er zin in.

## 6. WhatsApp aan de boot (MY Sherpa, Engels)

Bron: `klanten/my-sherpa/bronnen/2026-12-11-whatsapp-entry-en-net2-vandaag.md`.

Hi! Quick update on the Paxton work.

The newer door software only works with the intercom panels if they run firmware 3.0 SR4 or newer. So today we'd like to
update the intercom panels first and then the door software.

Could someone be available from 07:30 your time? We'll update one intercom panel at a time and need someone to check
each panel after its update. Do you have the installer code for the panels?

The intercom update is routine, but there's a small risk a panel doesn't come back after its update. Usually we just try
again. If not, the panel needs a factory reset and we set it up again. Would someone on board be able to do a factory
reset if needed? We'd guide you through it. Doors keep working with tags the whole time.

## Wat opvalt (Claude, 12 december 2026)

- Begint direct met de inhoud of met een korte reactie ("De statusplek vind ik een goed idee.", "Mijn voorkeur is ...").
- Kopjes als gewone regel zonder opmaak, alleen in langere mails.
- Gewone zinnen, af en toe spreektaal ("gelijk goed doen", "rechtrekken", "op een wonderbaarlijke manier").
- Zegt wat hij nog niet weet ("dit zijn nog aannames") en vraagt om wat hij nodig heeft.
- Eindigt met een open vraag of een volgende stap.
- Lijstjes kort, zonder vet.
