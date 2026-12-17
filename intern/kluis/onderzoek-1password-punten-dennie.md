# De kluis: 1Password tegenover Bitwarden, langs de punten van Dennie

**Stand:** 17 december 2026: uitgezocht, nog te bespreken per punt. Geen besluit. **Antwoord verstuurd** op 17 december 2026 ([mail](concept-bericht-dennie-1password-of-portaal.md), versie 7); wacht op Dennie.

**Waarom dit bestand bestaat:** Dennie kwam op 16 december 2026 terug op Bitwarden EU ([mail](mail/2026-12-16-1password-voorkeur-dennie-en-rapport-jona.md)).
Losseny, 17 december 2026: *"nee laten we dit eerst even onderzoeken en bespreken per pnt"*.

**Opgesteld door:** Claude, 17 december 2026, uit de documentatie en forums van 1Password en Bitwarden en het
[rapport van Jona](bijlagen/2026-12-16-onderzoek-wachtwoordbeheer-dzt-v2.0-jona.pdf) (versie 2.0). **Niets is getest.**

| # | Punt | 1Password Business | Bitwarden Enterprise | Klopt het punt van Dennie? |
|---|---|---|---|---|
| 1 | Offline wijzigen | Ja, in de app (medewerker 1Password op het forum, 2021). Later gesynchroniseerd. In een actueel helpartikel niet gevonden | Nee, offline alleen lezen (help) | Ja; testen |
| 2 | Zelfde wachtwoord voor engineer en portaal | Ja: een service account leest dezelfde kluis, alleen lezen, per kluis | Niet met Secrets Manager (aparte plek, koppeling met de gewone kluis niet gevonden). Wel met de CLI, maar dan staat het masterwachtwoord op de server | Ja |
| 3 | Kosten per jaar, excl. btw (rapport Jona) | 5 gebruikers 479,40 euro; 10 gebruikers 958,80 euro | met 2 plekken Secrets Manager: 5 gebruikers 648 dollar; 10 gebruikers 1.008 dollar | Ja |
| 4 | Installateur alleen tijdens de klus | Gast: een kluis tegelijk, 20 gasten inbegrepen, einddatum niet gevonden | Einddatum op een collectie niet gevonden | Moet bij beide via het portaal |
| 5 | Wie heeft wat opgevraagd | Gebruiksrapport: tonen, kopieren, invullen en ophalen door een service account; tot 12 maanden. Alleen bekijken niet altijd (rapport Jona, forum) | Eventlog: bekeken en gekopieerd, onbeperkt bewaard; niet als de app geen verbinding heeft | Kan bij beide, niet sluitend |
| 6 | Versleutelde lokale back-up, aantoonbaar terug te zetten | **Niet ingebouwd.** Export (1PUX) is onversleuteld en met de hand. Medewerker 1Password, 23 februari 2026: geen versleutelde export en geen automatische back-up; 29 oktober 2026: geen plannen bekend | Ja: export met wachtwoord, ook met een script | **Hier zit de beperking van 1Password** |
| 7 | Groeperen en ordenen (ingebracht door Losseny, 17 december 2026: *"bitwarden kan makkelijk wachtwoorden groeperen en organiseren 1password niet zo goed"*) | Een laag kluizen, niet te nesten; binnen een kluis tags, die wel te nesten zijn | Collecties te nesten (klant, dan systeem); rechten lopen niet door en moeten per collectie | Niet door Dennie genoemd; voordeel Bitwarden (rapport Jona) |

## Verder gevonden

- **Service accounts:** toegang en rechten zijn na het maken niet te wijzigen; een kluis erbij betekent een nieuw service account. Maximaal 100.
  Een service account per schip of locatie past daarbij (voorstel Claude). Intrekken werkt meteen.
- **Conflict offline:** wijzigen twee mensen hetzelfde item, dan blijven beide waarden in het item staan en moet iemand de juiste kiezen (forum, juni 2025).
- **Regio:** een bestaand account verhuist niet naar de EU; nieuw account op 1password.eu en items kopieren. Bestanden gaan niet mee.
- **Offline en logs:** hoe 1Password gebruik zonder internet vastlegt: niet gevonden.

## Breder denken: hoe komt een wachtwoord zonder internet in de kluis?

**Gezegd door Losseny, 17 december 2026:** *"laten we niet gelijk op conclusies springen. laten we out of the box denken en kijken wat we nog meer
kunnen doen. wat als we het portaal zo maken dat we een klanten portaal hebben waar ze offline die dingen kunnen invullen, want hoe gaan ze anders
uberhaupt de wachtwoord invullen?? Hoe ik het verneem is dat de klant zelf de 1password gaat aanschaffen, maar het idee is dat ze dat doen via een
platform van ons. En neryx moet soort van ook offline kunnen werken, dus we kunnen neryx zelfs ook gebruiken."*

**Wat de mail zegt:** Dennie schrijft over "de engineer" die de 1Password-app gebruikt, en over een installateur die via vrijgegeven gegevens
meekijkt. Dat de klant zelf 1Password koopt, staat er niet in. Of Dennie dat mondeling anders bedoelde: [onbekend].

**Ideeen** (A volgt uit de mail van Dennie; B en C van Losseny, uitgewerkt door Claude; D en E van Claude). Niets besloten, niets getest:

| | Idee | Voordeel | Vraag of risico |
|---|---|---|---|
| A | Engineer vult het in de kluis-app in, offline | Bestaat al | Alleen voor mensen met een account; bij Bitwarden kan het niet |
| B | Portaal met een offline formulier; versleuteld op het apparaat, later naar de kluis | Ook voor installateur of klant, zonder kluisaccount | Apparaat kwijt voor de synchronisatie is wachtwoord kwijt; zelf bouwen |
| C | Invullen op de Neryx-box aan boord; die stuurt het door zodra er internet is | Blijft aan boord bewaard | Box moet er al staan en bereikbaar zijn; gevoelige gegevens in het netwerk van de klant |
| D | Wachtwoord vooraf in de kluis maken; aan boord alleen instellen | Offline hoeft er niets opgeslagen te worden; lezen kan offline in beide | Klopt niet meer als iemand er aan boord van afwijkt |
| E | Tijdelijk wachtwoord bij de oplevering; het definitieve zetten zodra er internet is, eventueel door Neryx | Niemand hoeft het definitieve te kennen | Tot dan is er een tijdelijk wachtwoord; Neryx zou wachtwoorden moeten wijzigen |

**Voor B en C:** de invoer kan als brievenbus werken: alleen erin stoppen, niet teruglezen (versleuteld met een publieke sleutel; algemene kennis, niet
uitgewerkt). Dan bouwen we geen eigen kluis. Losseny wilde op 12 december 2026 geen eigen kluis maken ([concept-mail-kluis.md](concept-mail-kluis.md)).

### Antwoorden van Losseny (17 december 2026)

1. Wie wijzigt aan boord: *"dat staat niet altijd vast kan de baas zijn, kan ook een engineer zijn of cto. dus verschilt maar volgens mij ook niet zo
   belangrijk"*
2. Wat de klant in het portaal moet kunnen: *"crud"* (toevoegen, zien, wijzigen, verwijderen)
3. *"neryx is niet standaard bij elke klant. Pas als ze het willen en we zijn nog bezig met het maken."*

**Wat dat betekent** (Claude, voorstel, niet besloten):

- A alleen is niet genoeg: de invuller heeft niet altijd een kluisaccount.
- C kan niet de basis zijn; hooguit later een extra voor klanten met Neryx.
- B wordt de kern, met D als gewone werkwijze bij een oplevering. Een brievenbus alleen is te weinig, want de klant moet ook zien en wijzigen.
- Het portaal moet dan ook in de kluis kunnen **schrijven**. 1Password (service account met `write_items`) en Bitwarden (machine-account, lezen en
  schrijven) kunnen dat allebei, volgens de documentatie.

**Botst met:**

- Dennie, 16 december 2026: het portaal krijgt *"alleen leesrechten"* op een aparte kluis per schip of locatie.
- Beleid van 13 december 2026, volgens het rapport van Jona: een klant krijgt een wachtwoord alleen op schriftelijk verzoek, via My DZT.

**Open:** op welke wachtwoorden de klant CRUD krijgt; wat er offline moet kunnen.

### Wie is "de engineer"? (17 december 2026)

- **Gezegd door Losseny:** *"nee is de engineer op de boot zelf he, want als hij alles al kan invullen en zien op de 1password app waarom zou hij dan
  interacten met het portaal"*. Claude las "de engineer" in de mail van Dennie als een engineer van DZT. De mail zegt: *"Als we aan boord zonder internet
  een server opleveren en het beheerderswachtwoord wijzigen, wil ik dat de engineer het nieuwe wachtwoord direct veilig kan opslaan."* ~~Wie Dennie bedoelt:
  [onbekend], vragen aan Dennie.~~ **Bevestigd door Losseny, 17 december 2026:** *"ja het is de engineer op de schip"*. Nog aan Dennie voor te leggen: werkt
  die in de 1Password-app of in ons portaal.
- **Gevolg:** voor de engineer van het schip is het een van de twee: de 1Password-app (dan voegt het portaal voor wachtwoorden niets toe) of het portaal
  (dan blijft 1Password of Bitwarden onzichtbaar op de achtergrond, en is offline invullen nog niet opgelost).

### Wat het portaal nu al kan (Gevonden, Claude, 17 december 2026, in de code van `~/Projects/dzt-portal`, branch `module-1-uren`, commit `9961c99b`)

**Correctie:** Claude zei eerder op 17 december 2026 dat het portaal zonder internet niets kan. Dat klopt niet voor het deel van het team.

- **Portaal voor het team:** werkt offline als app op het beginscherm. Een kopie per project en een wachtrij; foto's, documentatie, meetings en notities wachten
  tot er verbinding is, met een keuze bij een conflict (`werk/offline.js`).
- **Wachtwoorden zijn daar bewust uitgesloten:** *"Nooit een login of wachtwoord"* op het toestel, en een wijziging met een nieuw wachtwoord wacht nooit.
- **My DZT (klantportaal):** eigen login; niet offline, op een ding na: een offerte als webpagina kan op het apparaat bewaard worden om te bekijken
  (`webofferte/webofferte.mjs`, `/offerte-sw.js`). Het portaal zelf en de wachtwoorden niet. Een klant krijgt een wachtwoord te zien na een code (`mijnwachtwoord`); zelf wijzigen niet gevonden.

**Gevolg:** de techniek (kopie, wachtrij, conflicten) is er al, maar niet voor de klant en bewust niet voor wachtwoorden.

**Gezegd door Losseny, 17 december 2026**, op de vraag of een nieuw wachtwoord versleuteld op het apparaat mag wachten: *"Dit valt te overwegen en waard om uit
te testen"*. Geen besluit; wel een proef waard.

### Abonnementen als de engineer van het schip in 1Password werkt

Ingebracht door Losseny, 17 december 2026 (*"Dit is best rommel"*). Bron: helppagina's guests-teams, multiple-accounts en service accounts.

| | Wie betaalt | Hoe DZT erbij komt | Lastig |
|---|---|---|---|
| 1. Klant heeft een eigen abonnement | klant | Klant nodigt DZT uit als lid of gast; voor het portaal moet een beheerder van de klant een service account maken | Per klant een account en een token om bij te houden |
| 2. Klant als gast bij DZT | DZT | Eigen kluizen | Een gast kan maar in een kluis tegelijk; 20 inbegrepen, daarna bijbetalen; wisselt de bemanning, dan zelf bijhouden; mag een gast wijzigen en werkt de app offline voor gasten: niet gevonden |
| 3. Klant als gewoon lid bij DZT | DZT | Eigen kluizen | 7,99 euro per gebruiker per maand (per jaar betaald); klanten in het account van DZT |

Kluizen delen tussen twee bedrijfsaccounts: niet gevonden. Meer accounts in een app: kan wel.

**My DZT ter vergelijking** (code, `klantportaal/routes.mjs`, 17 december 2026): ook een account per persoon; alleen de eigenaar (Dennie) geeft toegang en trekt die in.
Het probleem van de wisselende bemanning bestaat daar dus ook. Verschil: een account voor alles, geen abonnement per persoon, en zelf aan te passen.

**Besluit Losseny, 17 december 2026:** ordenen is geen argument voor Dennie: *"Dat ordenen kan opgelost worden binnen het portaal als we toch voor 1password
kiezen."*

### Portaal onbereikbaar, en hoe veilig is opslag in de browser? (17 december 2026, open)

**Gezegd door Losseny:** *"ik ben nog niet zeker over dat bellen. Misschien een link versturen, maar nogmaals in het geval van offline gaat dat niet werken."*
*"Hoe veilig is het versleuteln van die wachtwoorden op apparaat? Wordt volgen mij opgelagen in de browser toch??"*

- **Portaal eruit, wel internet:** een link vanuit de kluis. 1Password kan een link beperken tot e-mailadressen, met een code per mail, een verloopdatum en een keer
  bekijken, zonder account (support.1password.com/share-items). Bitwarden: Send.
- **Opslag:** ja, in de browser (IndexedDB), op het apparaat. De beveiliging hangt af van waar de sleutel staat:
  - *Sleutel naast de gegevens:* zwak; wie het apparaat kan openen of code in de pagina krijgt, kan hem gebruiken.
  - *Korte pincode:* te raden als iemand de bestanden kopieert (algemene kennis).
  - *Passkey (vingerafdruk of gezicht, WebAuthn PRF):* sterkste optie in een browser. My DZT heeft al passkeys, maar gebruikt ze alleen om in te loggen. Werkt niet overal:
    Chrome ja; Windows Hello vanaf een update van februari 2026; Safari vanaf iOS 18 met fouten; Firefox onzeker (zoekresultaten, niet getest).
- **Alleen invullen** kan met een publieke sleutel: het apparaat kan het dan zelf niet teruglezen. Veel veiliger dan bekijken (algemene kennis).
- **Blijft altijd:** kwaadaardige software op een geopend apparaat ziet wat de engineer ziet. Dat geldt ook voor 1Password.

### Alternatieven voor 1Password en Bitwarden (17 december 2026, open)

**Gevraagd door Losseny:** *"misschien zijn we ook te gefocust op alleen bitwarden en 1password, check online of er alternatieven zijn voor de case of dat er al
manieren zijn die andere hebben gedaan"*. **Gevonden** (Claude, uit documentatie van de leveranciers; niets getest):

| | Offline wijzigen | Lezen en schrijven vanuit ons portaal | Tijdelijke toegang | Versleutelde back-up | Let op |
|---|---|---|---|---|---|
| 1Password | ja (forum) | ja | niet gevonden voor gasten; link wel | nee | |
| Bitwarden | nee | ja, via Secrets Manager, los van de gewone kluis | niet gevonden; Send wel | ja | |
| **Keeper** | **ja** (nieuw en wijzigen; 1 tot 30 dagen) | **ja** (SDK: maken en wijzigen) | **ja** (map of wachtwoord met einddatum; link zonder account) | **ja** (KeePass-bestand met wachtwoord); automatisch: niet gevonden | 2FA geldt offline niet; prijs: zie hieronder; logs van bekijken zijn een betaalde extra; EU-datacenter |
| **Devolutions** | desktop ja, mobiel alleen lezen (documentatie spreekt zichzelf deels tegen) | API bij de eigen server | delen met tijdslimiet, binnen de eigen gebruikers | back-up van de database | zelf hosten mogelijk; prijs niet gevonden |
| Passwork | nee, alleen lezen | API | niet gevonden | niet gevonden | Spaans bedrijf, zelf hosten mogelijk |

**Klantportalen die dit al doen:**
- **MyGlue** (IT Glue, Kaseya): klanten beheren zelf wachtwoorden in een portaal van hun IT-beheerder. Offline voor de klant: niet gevonden. Geen API voor MyGlue; IT Glue vanaf
  5 gebruikers met een contract van 36 maanden.
- **Hudu:** klantportaal is alleen lezen; zelf hosten kan.

**Werkwijzen van anderen:** noodaccount buiten het systeem om ("break glass"), bijvoorbeeld een verzegelde envelop, gelogd en na gebruik gewijzigd; wachtwoord
automatisch wijzigen zodra het apparaat weer verbinding heeft; een eigen account per persoon in plaats van een gedeeld wachtwoord. Dat laatste past volgens blogs over
IACS UR E27 bij de regels voor nieuwe schepen; de officiele tekst is niet gelezen [onbekend].

Bronnen: docs.keeper.io (vault-offline-access, one-time-share, time-limited-access, vault-export, javascript-sdk, event-descriptions); docs.devolutions.net;
passwork.pro; help.itglue.kaseya.com (myglue-faq); itglue.com/pricing; hudu.com/pricing; ssh.com/academy (break glass).

### Keeper: prijs en veiligheid (17 december 2026)

**Gevraagd door Losseny:** *"hoe veilig en betrouwbaar is keeper??"*, met de prijspagina. **Gevonden** (Claude, niets getest):

**Prijs** (keepersecurity.com/nl_NL/pricing/business-and-enterprise.html, 17 december 2026; per gebruiker per maand, per jaar betaald, excl. btw):

| | Per maand | 5 gebruikers per jaar | 10 gebruikers per jaar |
|---|---|---|---|
| Business Starter (5 tot 10 gebruikers; geen gedeelde teammappen genoemd) | 2,00 euro | 120 euro | 240 euro |
| Business (gedeelde teammappen) | 4,00 euro | 240 euro | 480 euro |
| Enterprise (SSO, rechten per rol, developer-API's) | 5,50 euro | 330 euro | 660 euro |

Betaalde extra's zonder vermelde prijs: Secrets Manager (nodig voor ons portaal) en uitgebreide logs (ARAM). KeeperMSP: prijs op aanvraag.

**Veiligheid:**
- Zero-knowledge, AES-256; ISO 27001, 27017 en 27018, SOC 2, FedRAMP High; pentest elk kwartaal en een bug bounty (volgens Keeper). EU-datacenter.
- Offline kopie versleuteld met een sleutel uit het hoofdwachtwoord. 2FA geldt offline niet.
- Geen bevestigde inbraak in kluizen gevonden. Wel kwetsbaarheden: 2017 browserextensie (volgens Keeper binnen 24 uur hersteld; Keeper klaagde daarna de journalist aan),
  2023 wachtwoord leesbaar in het geheugen (CVE-2023-36266), 2025 clickjacking (ook bij de andere geteste managers).
- ETH Zurich, februari 2026: aanvallen bij een gehackte server op Bitwarden (12), LastPass (7), Dashlane (6) en ook 1Password onderzocht. Keeper is niet onderzocht; dat is
  geen bewijs dat het veilig is. Bitwarden zegt alles te hebben opgelost; geen misbruik bekend.
- Storingen, 17 september tot 17 december 2026: een, ongeveer 50 minuten, in het Amerikaanse datacenter (statuspagina). Uptimepercentage niet gevonden.

Bronnen: keepersecurity.com/security.html; docs.keeper.io (encryption model, security advisories); statuspage.keeper.io; nvd.nist.gov; securityweek.com, techdirt.com (2017);
itnews.com.au, heise.de, thehackernews.com (ETH).

## Bespreking per punt

Nog te doen; per punt het standpunt van Losseny.

- [ ] 1. Offline wijzigen
- [ ] 2. Zelfde wachtwoord voor engineer en portaal
- [ ] 3. Kosten
- [ ] 4. Installateur alleen tijdens de klus
- [ ] 5. Logs
- [ ] 6. Back-up
- [ ] 7. Groeperen en ordenen

## Bronnen

- 1Password: support.1password.com/export, /guests-teams, /reports, /regions; www.1password.dev/service-accounts (get-started, manage-service-accounts,
  rate-limits); 1password.com/pricing/business
- Forum 1Password: "Will I be able to make changes in 1PW 8 when not online?" (oktober 2021), "How do you access 1Password vaults if there is no internet access?"
  (december 2021), "How 1Password resolve edit conflict" (juni 2025), "Automate backup / export" (februari en oktober 2026)
- Bitwarden: bitwarden.com/help/using-bitwarden-offline, /secrets-manager-overview, /cli, /event-logs, /export-shared-vaults, /encrypted-export; /pricing/business
