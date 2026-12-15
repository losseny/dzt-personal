# Bespreking: klantdocumentatie (Drive, portaal, ISO 27001)

**Stand:** 12 december 2026. De vier vragen van Dennie besproken; open: overzetten (PRO-1486), keuzes over de kluis (cloud EU, Hetzner of kantoor; Send of Secrets Manager), het antwoord aan Dennie en de reactie aan Jona. **Opgesteld door:** Claude,
op verzoek van Losseny (*"ja maak het bestand aan en dan de vragen"*, 12 december 2026).

**Waarom dit bestand bestaat:** Dennie vroeg Losseny op 11 december 2026 om zijn mening over de klantdocumentatie in Drive
([mail](mail/2026-12-11-klantdocumentatie-drive-dennie.md), thread-id `1a2645510d956667`). Losseny wilde het eerst goed
bespreken voordat er een antwoord komt. Hier staan wat er gezegd is, wat er gevonden is en de antwoorden op de vier vragen.

## 1. Wat Dennie vraagt

**Gevraagd** (Dennie aan Losseny, 11 december 2026, 10:00):

1. Werkt dit voor jou in de praktijk, bij installatie en bij support?
2. Mis je iets in de opbouw, of is er iets overbodig?
3. Komt de informatie zo bij de mensen die hem nodig hebben: het team, support en de klant? Of zie je een betere manier?
4. Waar verwacht je dat het misgaat? (Dennie zelf: twee plekken voor hetzelfde, de sheet en Documentatie in het portaal,
   en de discipline met de nummers in kolom #.)

## 2. Wat Losseny zei

- **Gezegd door Losseny, 12 december 2026:** *"Als er iets mis gaat dan is het lastig om te zoeken want alles is een beetje
  verspreid over drive in het portaal en plekken waar niet gedocumenteerd staat. Dus daar moeten we echt iets aan gaan wat
  kan helpen bij iso27001. Het idee is dat vastleggen gebeurt in de portaal."*
- **Gezegd door Losseny, 12 december 2026**, over de voorgestelde richting (§5): *"we gaan de goeie kant op"*.

## 3. Wat er gevonden is

### 3a. De opzet van Dennie

**Gevonden** (Claude, 12 december 2026, in Drive en in de kennisbank):

- Kennisartikel "Werkwijze: klantdocumentatie in Drive (één map per project)", door Dennie, bewerkt 11 december 2026,
  status **Ongetest**.
- Voorbeeld MY Sherpa (map gemaakt op 11 december 2026, 09:33; sheet en mappen nog leeg, alleen het sjabloon):

  ```
  MY Sherpa
  ├── MY Sherpa – Gedeeld met klant
  │   ├── MY Sherpa documentatie en werklijst  (sheet: Lees mij, Overzicht, Te doen, Tekening, Legenda)
  │   ├── 01 Tekeningen en schema's
  │   ├── 02 Foto's
  │   ├── 03 Handleidingen en datasheets
  │   └── 04 Rapporten en oplevering
  └── MY Sherpa – Intern DZT (nooit delen)
      ├── Configuratie en back-ups
      └── Werkbestanden en exports
  ```

- Afspraken uit het artikel: geen installatiebestanden, software, offertes of inkoop in de map; geen wachtwoorden, logins,
  licentiesleutels of IP-adressen (die horen in het portaal onder Documentatie, "later naar Bitwarden"); alleen Dennie
  deelt met de klant; binnen DZT kan iedereen de hoofdmap openen en bewerken.

### 3b. Waar de informatie over de MY Sherpa nu echt staat (voorbeeld van het verspreide beeld)

| Plek | Wat er staat | Wie kan erbij |
|---|---|---|
| Drive, de nieuwe map | niets, alleen het sjabloon | het team |
| Portaal, project 716 | 2 logregels en de TeamViewer-notitie; geen documenten, geen projectleider | het team |
| Portaal, tickets SER-849 en SER-887 | opdracht en checklist | het team |
| Portaal, kennisbank | kennis over Net2, API en exports | het team |
| `dzt-personal/my-sherpa/` op de Mac van Losseny | het dossier, de nulmeting, de Entry-instellingen, WhatsApp, de werkinstructie Entry-firmware | alleen Losseny |
| Gmail | runbook, antwoorden van Paxton, afspraken met Dennie | wie in de mail zat |
| WhatsApp-groep | afspraken met de CTO | wie in de groep zit |
| TeamViewer | map MY-815-SHERPA | teamaccount |

### 3c. Wat het portaal kan (code `~/Projects/dzt-portal`, stand 11 december 2026, 14:31)

**Gevonden** (Claude, 12 december 2026; een deel via een zoekactie in de code op de stand van 1 december 2026, de
punten met [gecontroleerd] nagelopen op de stand van 11 december 2026):

| Plek | Wat het vastlegt | Herkomst | Geschiedenis |
|---|---|---|---|
| Project > Documentatie (`werk/projectdoc.mjs`) | per apparaat: merk, model, serie, IP, login, wachtwoord (versleuteld), beugel, notitie (2.000 tekens), instructie (4.000 tekens), foto's, plattegrond, kabels, toegang | per rij wie het laatst wijzigde | geen oude waarden: de audit noemt alleen de veldnamen (`werk/projectdoc.mjs:193`) [gecontroleerd]; verwijderen is definitief |
| Projectlog (`werk/projectlog.mjs`) | update, besluit, risico, klantcontact, mail, meerwerk | wie, datum, via Claude | alleen toevoegen |
| Notities (`notities.mjs`) | vrije tekst per klant of project | maker en wijziger | elke versie bewaard |
| Kennisbank (`learning/kennis.mjs`) | procedures, zonder klantnamen | auteur | elke versie bewaard |
| Projectdocumenten (`documenten/`) | Drive-bestand plus een eigen kopie | wie, wanneer | alleen de laatste kopie |
| Klantrapporten | pdf's | wie, wanneer | elk rapport een nieuwe rij; iedereen met een account kan ze zien |
| Voortgang (`voortgang/`) | kopie van de werklijst-sheet, elke dag om 17:30 | alleen tellingen | **de sheet is leidend**; het portaal overschrijft de rijen |
| Documentatiemap (`docmap/docmap.mjs`, migratie 1400, 10 december 2026) | kopie van de sjabloonmap bij elk nieuw project, link bij het project, sheet gekoppeld aan Voortgang | ids en codes in de audit | nooit delen, nooit verwijderen |

Andere bevindingen:

- **Partners zien wachtwoorden:** de route om een wachtwoord te tonen gebruikt dezelfde check als het team, met partners
  van het project erbij (`werk/projectdoc.mjs:120` en `:241`) [gecontroleerd]. ~~Of dat bewust is: [onbekend];
  *waarschijnlijk* niet, want andere routes sluiten partners wel uit.~~ Gecorrigeerd door Claude, 12 december 2026: de route
  staat uitdrukkelijk in de lijst van routes voor partners (`server.mjs:317` tot en met `:319`, `PARTNER_ROUTES`), dus *waarschijnlijk*
  bewust zo gebouwd (migratie 1139, 8 november 2026: een partner ziet in zijn projecten "taken, opmerkingen en de documentatie";
  eerste partner: TAV Supplies). Of het de bedoeling is dat een partner ook wachtwoorden ziet: [onbekend], vraag voor Dennie.
- **Wachtwoorden op twee plekken:** `kantoor/dzt-voor-het-team.md:29` zegt "Wachtwoorden staan alleen in 1Password",
  terwijl het portaal ze zelf versleuteld bewaart [gecontroleerd]; het kennisartikel noemt "later Bitwarden".
- **ISO 27001 en ISMS** komen in de portaalcode niet voor (zoekactie op de stand van 1 december 2026). In de kennisbank
  staan wel beleidsartikelen (onder meer DZT-ISMS-01 en DZT-ISMS-06, status Ongetest).
- **Geen plek voor een dossier of systeemdocument per klant:** de instructie per apparaat is kort, de kennisbank heeft geen
  klantnamen en notities hebben geen vaste opbouw.
- Het plan van Dennie (`plannen/klantdocumentatie-sjabloon/voorstel.md`) staat op zijn eigen computer en is niet gelezen.

### 3d. Inspiratie

**Logidon Odoo (Vorteq)** ([bron](bronnen/2026-12-12-logidon-odoo-documentatie-structuur.md)): rangorde van bronnen bij
tegenspraak; een statusblok per document (status, geldt voor, gecontroleerd op datum, bronnen); vaste nummers met één
index; een README per map; sjablonen; generiek los van klantspecifiek; kennis los van werkhistorie; besluiten met het
waarom (ADR's); datum in de bestandsnaam. Niet overnemen: de omvang (1.743 bestanden, waarvan meer dan 1.300 werkhistorie).

**dzt-personal** ([../CLAUDE.md](../CLAUDE.md)): dossier met Stand, Waarom en Logboek; de herkomstregel (gezegd, gevraagd,
besluit, voorstel, gevonden); bronnen letterlijk; één feit op één plek; niets weggooien maar doorstrepen; geheimen
nooit in een bestand; werkinstructies die een collega kan herhalen; zekerheid in woorden.

**Het gat in één zin** (Claude, 12 december 2026): de opzet van Dennie legt vast *hoe het systeem er nu bij staat*;
dzt-personal legt daarnaast vast *hoe we daar kwamen*. Bij een storing heb je allebei nodig.

### 3e. Voorstel van Jona over Bitwarden (4 december 2026)

**Bron:** [bijlagen/2026-12-04-voorstel-bitwarden-self-hosted-dzt-jona.pdf](bijlagen/2026-12-04-voorstel-bitwarden-self-hosted-dzt-jona.pdf),
versie 0.1, bij de mail van Jona ([mail](mail/2026-12-04-concept-voorstel-bitwarden-self-hosted.md), thread-id
`1a241b54276a17c7`). Opgehaald door Claude, 12 december 2026, op verzoek van Losseny (*"haal nu de pdf van jona op"*).

- **Voorstel Jona:** Bitwarden Enterprise zelf hosten (VM op Proxmox op kantoor, back-up naar een NAS); Bitwarden vervangt
  1Password **en** de kluis van het portaal. Fase 1 de wachtwoordkluis; fase 2 Secrets Manager met een machine-account voor
  het portaal, per klant een project. Toegang buiten kantoor via VPN; zonder verbinding alleen lezen.
- **Reactie Dennie, 6 december 2026** (zelfde thread): verschil met 1Password en waarom Bitwarden nog niet helder; liever
  geen NAS maar een kleine VM op de grote server; opties voor de back-up naast elkaar.
- **Toezegging Losseny, 5 december 2026** (zelfde thread): *"Ik probeer je voorstel dit weekend door te lezen en laat je zo
  snel mogelijk weten wat ik ervan vind."* Antwoord aan Jona: [onbekend] op 12 december 2026, niet gevonden in de verzonden mail.

### 3f. Bitwarden: wat eerst onbekend was (uitgezocht 12 december 2026)

**Gezegd door Losseny, 12 december 2026:** *"ik denk een kluis bitwarden, maar zoek eerst even uit waar je zegt dat nog
onbekend ik wil altijd geinformeerde keuzes maken"*. Nog geen besluit.

**Gevonden** (Claude, 12 december 2026, op de websites en het forum van Bitwarden; niet getest bij DZT):

| Vraag | Antwoord | Zekerheid |
|---|---|---|
| Wie heeft wat geopend? | Event logs (Teams en Enterprise): item bekeken, wachtwoord bekeken, verborgen veld bekeken, wachtwoord gekopieerd; bewaard zonder einddatum, per keer 367 dagen te bekijken; ook via de Public API | help-pagina Event Logs |
| Oude waarden | Alleen het **wachtwoordveld** van een login: de laatste **5** wachtwoorden met datum, alleen bekijken, niet terugzetten. Andere velden en notities: **geen geschiedenis**. Secrets Manager houdt wel per geheim de vorige waarden bij, met terugzetten | forum (gebruikers) en roadmap; niet in de officiële help gevonden |
| Public API bij self-hosted | Ja, op het eigen domein, voor Teams en Enterprise; leden, groepen, collecties, event logs en beleid; geen wachtwoorden zelf | help-pagina Public API |
| Tijdelijke toegang tot een collectie | Niet gevonden als functie in de help. Een blog van Bitwarden noemt toegang met een einddatum, maar zonder handleiding. Zelf regelen: het portaal haalt iemand na de klus via de Public API weer uit de collectie | [onbekend] of het in de beheeromgeving zit |
| Delen met iemand zonder account | Send: link met verloopdatum (1 uur tot 30 dagen), maximaal aantal keer openen, eigen wachtwoord. Self-hosted: de link wijst naar het eigen domein, dus de server moet voor de ontvanger **vanaf internet bereikbaar** zijn. Een aparte Send-server in een DMZ is alleen een verzoek op het forum | help-pagina's Send; forum |
| Send beheren | Beleid "Manage Send" (sinds 2026.8.0) regelt alle Send-functies voor de organisatie | release notes |
| Secrets Manager self-hosted | Alleen Enterprise, standaardinstallatie (niet de unified/lite); machine-account met per project lezen of lezen en schrijven; toegangstoken standaard zonder einddatum, wel in te stellen; na intrekken kan een machine nog tot een uur geheimen ophalen; eigen event logs | help-pagina's Machine Accounts, Access Tokens, Manage your Organization |

**Gevolg voor de eisen** (Claude, 12 december 2026):

- *Oude waarden*: in de wachtwoordkluis alleen deels (5 wachtwoorden); voor IP, login en notities niet.
- *Delen met installateurs*: kan met Send, maar botst met "toegang buiten kantoor alleen via VPN" uit het voorstel van Jona.
- *Per klus*: niet ingebouwd gevonden; het portaal moet toegang geven en weer intrekken.

### 3g. Bitwarden: bereikbaarheid, prijs en certificaten (12 december 2026)

**Bereikbaarheid** (voorstel Claude, 12 december 2026, algemene kennis, niet gecontroleerd): alleen via VPN (Jona) werkt
voor het team (DZT gebruikt al Headscale), maar **niet** voor installateurs en klanten zonder VPN: een Send-link wijst naar
de eigen server. Opties: A self-hosted alleen VPN; B self-hosted open op internet; C alleen Send open (niet officieel
ondersteund); D Bitwarden cloud, EU-regio. Claude stelt voor D serieus naast het voorstel van Jona te leggen. Geen besluit.

**Prijs** (gevonden, Claude, 12 december 2026, bitwarden.com/pricing/business; USD per gebruiker per maand, jaarlijks
gefactureerd, exclusief btw):

| Plan | Per gebruiker per maand | 5 gebruikers per jaar | 10 gebruikers per jaar | Self-hosted |
|---|---|---|---|---|
| Password Manager Teams | $4 | $240 | $480 | nee |
| Password Manager Enterprise | $6 | $360 | $720 | ja |
| Secrets Manager Teams | $6 (tot 20 machine-accounts) | per geactiveerde gebruiker | idem | nee |
| Secrets Manager Enterprise | $12 (tot 50 machine-accounts) | per geactiveerde gebruiker | idem | ja (FAQ); een andere help-pagina zegt "Coming Soon" [onbekend welke klopt] |

Extra machine-accounts: $1 per stuk. Self-hosted komt daar de hardware van het voorstel van Jona bij (eenmalig €397 tot
€3.393, Proxmox-support optioneel €370 per jaar) en het eigen beheer. Wat het huidige 1Password-abonnement kost:
[onbekend] (open punt van Jona). Account recovery zit alleen in Enterprise (voorstel Jona).

**Certificaten** (volgens Bitwarden zelf, bitwarden.com/compliance; niet onafhankelijk nagegaan): ISO 27001, SOC 2 Type II
(rapport op aanvraag), SOC 3, AVG (GDPR) met EU-modelcontractbepalingen en een verwerkersovereenkomst (Data Protection
Agreement) voor zakelijke klanten. Cloud in de VS of de EU.

**Gezegd door Losseny, 12 december 2026**, na de vergelijking van cloud en self-hosted: *"dan het enige voordeel is dat
we de data zelf beheren"*. Aanvulling Claude (algemene kennis, niet gecontroleerd): ook geen afhankelijkheid van de
beschikbaarheid van Bitwarden en zelf bepalen wanneer er bijgewerkt wordt; daar staat tegenover dat de kluis end-to-end
versleuteld is (Bitwarden kan de inhoud niet lezen), zodat het voordeel van zelf beheren kleiner is dan het lijkt. Of een
klant eist dat de gegevens bij DZT blijven: [onbekend].

**Gevraagd door Losseny, 12 december 2026:** *"maar als we het nou hosten op een platform zoals hetzner of runcloud??"*
**Gevonden** (Claude, 12 december 2026): Hetzner verhuurt servers (VPS) in onder meer Duitsland en Finland; prijzen zijn
in juni 2026 verhoogd en de bronnen spreken elkaar tegen, dus de actuele prijs op hetzner.com nakijken [onbekend].
RunCloud is geen hosting maar een beheerpaneel (SaaS) bovenop een eigen server, gericht op webapps (PHP), met
Docker-servers. Bitwarden standaardinstallatie op Linux: minimaal 2 GB geheugen, 4 GB aangeraden, 12 tot 25 GB opslag,
Docker Engine 26+. Of Hetzner ISO 27001-gecertificeerd is: in deze sessie niet gevonden [onbekend].

### 3h. Het portaal een wachtwoord tijdelijk laten tonen; Secrets Manager voor Neryx (12 december 2026)

**Gevraagd door Losseny, 12 december 2026:** *"het portaal zou niet op een veilige manier vanuit biwarden een wachtwoord
tijdelijk kunnen tonen??"* **Voorstel Claude** (algemene kennis en documentatie van Bitwarden, niet getest), met een
correctie op het eerdere advies tegen "manier B": dat ging over een volledig ontgrendelde kluis; beperkt tot alleen de
gedeelde wachtwoorden kan het wel.

- **Manier 1, Send:** een collectie "Gedeeld met externen" per klant; het portaal heeft een eigen account dat alleen die
  collectie leest en maakt met `bw send` een Send (verloopt, één keer openen, eigen wachtwoord). Bitwarden toont het
  wachtwoord. De Bitwarden-server moet dan op internet staan.
- **Manier 2, Secrets Manager:** per klant een project; het portaal leest met een machine-account (alleen lezen, token met
  einddatum) en toont het wachtwoord aan een partner alleen tijdens de klus, zonder het te bewaren, met audit in het portaal
  en in Bitwarden. Alleen het portaal hoeft op internet te staan (dat staat het al, achter Cloudflare Access), dus het
  VPN-idee van Jona kan dan blijven.
- Voor beide: alleen de gedeelde wachtwoorden bereikbaar voor het portaal; kort en eenmalig; na de klus het wachtwoord wijzigen.

**Gevraagd door Losseny, 12 december 2026:** *"de secrets manager kan ook voor neryx gebruikt wordden toch??"* Ja: zie
[../neryx/taken.md](../neryx/taken.md), Ideeën voor later. **Argument voor één kluis** (Claude, 12 december 2026): één
Bitwarden met Password Manager en Secrets Manager dekt drie dingen: de interne wachtwoorden, het delen via het portaal en de
geheimen van Neryx. Losseny: *"ja voeg het toe aan beide"*.

### 3i. Passbolt als alternatief (12 december 2026)

**Gevraagd door Losseny, 12 december 2026:** *"zou iets als passbolt een bijdrage kunnen leveren"*. **Gevonden** (Claude,
12 december 2026; documentatie van Passbolt en prijsvergelijkers, niet getest):

- Open source (AGPL), self-hosted Community-editie gratis; cloud volgens een prijsvergelijker gehost in België en Duitsland.
- Prijs Business volgens prijsvergelijkers $4,90 tot $5,40 per gebruiker per maand, cloud met minimaal 10 gebruikers; de
  bronnen spreken elkaar tegen [onbekend].
- Geschiedenis van geheimen (sinds 5.7): wachtwoord, eenmalige code en notitie, standaard tot 10 versies, instelbaar;
  gebruikersnaam en URL niet; alleen bekijken (de bronnen spreken elkaar tegen over terugzetten).
- Auditlog: elke API-aanroep, ook het lezen van een geheim; in de betaalde versie.
- Delen met iemand zonder account via een link: in 2026 nog een verzoek op het forum, niet bevestigd [onbekend].
- Een product voor geheimen van machines (zoals Secrets Manager voor Neryx): niet gevonden [onbekend].
- Certificaten: SOC 2 Type II volgens een prijsvergelijker; ISO 27001 niet gevonden [onbekend].

**Inschatting Claude:** naast Bitwarden geeft Passbolt een tweede kluis; dat gaat tegen de richting van één kluis in.
Als vervanger van Bitwarden: sterker in geschiedenis (10 versies, ook notities) en open source; zwakker in delen met
externen en geheimen voor Neryx.

## 4. Vergelijking

| Logidon / dzt-personal | Opzet van Dennie | Wat ontbreekt |
|---|---|---|
| Rangorde van bronnen | niet vastgelegd; sheet, Documentatie, kennisbank en projectlog naast elkaar | per soort informatie één leidende plek |
| Statusblok, herkomst | "Bijgewerkt: [datum]" en "STAND [datum]" | wie het zag, wanneer en waar |
| Werkhistorie apart van kennis | geen plek voor logboek, metingen en verslagen in de map | plek voor bijvoorbeeld de Sherpa-nulmeting |
| Besluiten met het waarom | ontbreekt | bijvoorbeeld waarom 6.09 en niet v7 |
| Werkinstructies | niet in de map; de kennisbank is generiek | klantspecifieke stappen, zoals het Sherpa-runbook |
| Niets weggooien | een regel in de sheet kan zonder spoor veranderen | geschiedenis per regel |
| Vaste nummers met index | kolom # | is er |
| README per map | tabblad Lees mij | is er |
| Sjablonen | sheet en principeschema-sjabloon | is er |

## 5. Richting

**Voorstel** (Claude, 12 december 2026); Losseny: *"we gaan de goeie kant op"* (12 december 2026). Nog geen besluit en nog
niet met Dennie besproken.

- **Het portaal is leidend voor tekst en gegevens:** Documentatie (stand per apparaat), Projectlog (wat er gebeurde en
  wie wat besloot), een vast systeemdocument per project (stand, hoe het werkt, besluiten, werkinstructies, met versies)
  en geheimen.
- **Drive alleen voor bestanden:** tekeningen, foto's, handleidingen, exports, met een link vanuit het portaal.
- **De werklijst in het portaal**, of de sheet alleen als invoer in het veld, waarna het portaal de rest bewaart met
  geschiedenis.

## 6. Antwoorden op de vier vragen

| # | Vraag van Dennie | Antwoord Losseny |
|---|---|---|
| 1 | Werkt dit in de praktijk, bij installatie en support? | **Gezegd door Losseny, 12 december 2026:** werkt liever direct in het portaal dan in de sheet, *"want dat maakt het makkelijker om claude te gebruiken voor alles"*; bij een storing ook liever in het portaal (*"makkelijker in portaal ook weer claude"*); de map nog niet gebruikt (*"nee heb nog niet gebruikt"*) |
| 2 | Mis je iets, of is iets overbodig? | **Gezegd door Losseny, 12 december 2026:** *"sheet weg"*. Over handleidingen: *"voor handleidingen kan je een argument maken dat je de stappen kunnen hetzelfde zijn, maar bepaalde waardes of andere dingen kunnen klant specifiek zijn. en handleidngen voor bijv paxton paneel is dat dan niet beter onder een paxton map te zetten en dan alles wat klant specfiek bij de klant te zetten met een referntie naar die paxton andleidng??"* (dezelfde opzet als `intern/tools/paxton/` in dzt-personal, sinds 11 december 2026). **Waar het generieke deel staat** (voorstel Claude; besluit Losseny, 12 december 2026: *"ja leg vast"*): de werkinstructie in de kennisbank van het portaal, de pdf van de fabrikant in een Drive-map per merk, met een link vanuit het kennisartikel. Open: of de kennisbank een bijlage kan hebben [onbekend]; de map per merk bestaat nog niet (Dennie beheert de mappen). **Wat er ontbreekt** (lijst van zeven punten voorgelegd door Claude; gezegd door Losseny, 12 december 2026: *"ik herken werkinstructies per klant en geen oude waarden"*): ~~(1) een plek voor werkinstructies per klant, zoals het Sherpa-runbook; (2) de oude waarden in Documentatie, die nu niet bewaard worden. De andere punten (logboek, besluiten, herkomst, metingen, rangorde, toegang op afstand) noemde Losseny niet.~~ Verkeerd gelezen door Claude, gecorrigeerd 12 december 2026. **Gezegd door Losseny, 12 december 2026:** *"wacht ik bedoel dat ik akkord ging met de tabel"*: akkoord met alle zeven punten uit de tabel: (1) logboek: het Projectlog gebruiken (afspraak); (2) besluiten met het waarom: soort "besluit" in het Projectlog, een overzicht per project ontbreekt; (3) werkinstructies per klant: geen plek, te bouwen; (4) herkomst en oude waarden: Documentatie bewaart geen oude waarden, te bouwen; (5) metingen en verslagen: geen vaste plek; (6) rangorde: een afspraak; (7) toegang op afstand: is er (Documentatie, soort toegang). Losseny herkent vooral (3) en de oude waarden uit (4) uit eigen werk. |
| 3 | Komt de informatie bij de juiste mensen? Betere manier? | Voorstel Claude, 12 december 2026; **besluit Losseny, 12 december 2026:** *"eens met de tabel, klant pas bij overdracht, bij stagaire is jona wel een uitzondering. hij basically een medewerker die nog stage moet doen"*. (a) Team en support: het portaal als enige ingang, met een link naar de Drive-map voor bestanden. (b) Stagiairs: Documentatie lezen, zonder wachtwoorden en toegang; **uitzondering Jona**: behandelen als medewerker. Of Jona in het portaal nu de rol stagiair of medewerker heeft: [onbekend]. (c) Partners: alleen lezen voor hun eigen project, geen wachtwoorden tonen; aan Dennie vragen of dat zo bedoeld is (`werk/projectdoc.mjs:241`, `server.mjs:319`; ~~"als bevinding melden"~~ aangepast door Claude, 12 december 2026: het lijkt bewust gebouwd, zie §3c). (d) Klant: de lopende stand via My DZT; de Drive-map "Gedeeld met klant" **pas bij de overdracht**. (e) Klantrapporten: per project of rol zichtbaar in plaats van voor iedereen met een account, met een indeling openbaar, intern, vertrouwelijk. Wat stagiairs en partners mogen zien, besluit Dennie. |
| 4 | Waar gaat het mis? | Rangorde voorgesteld door Claude (12 december 2026): discipline, één machine, geen oude waarden, wachtwoorden, partners, overzetten, sheet. **Gezegd door Losseny, 12 december 2026:** *"de machine is voor nu geen probleem aangzeien we dat gaan oplossen later"*; *"wachtwoorden is nu wel een rsico, dus moeten we snel de keuze van bitwarden door hakken"*. Partners: **gezegd door Losseny, 12 december 2026:** *"meenemen, want zo houden we controle over wie wat kan zien en hebben ze er niet altijd toegang tot alleen in overleg met ons wanneer ze de klus gaan doen"*. **Voorstel Losseny, 12 december 2026:** Bitwarden koppelen aan het portaal: *"dan laten we het regelen van geheimen en wachtwoorden over aan bitwarden en het gebruik en beheer doen we dan via het portaal"* ~~(haalbaarheid: zie het logboek en het antwoord van Claude in de sessie)~~ Verduidelijkt door Losseny, 12 december 2026: *"misschien leg je de focus nu iets te veel op bitwarden. het idee we hebben een kluis nodig dat we kunnen koppelen aan onze portaal zodat we op een veilige manier mat wachtwoorden kunnen omgaan die we moeten delen met klanten of installateurs, wachtwoorden die we intern nodig hebben om in te loggen op bepaalde plekken of wat dan ook gaan gewoon naar bitwarden"*. Dus twee soorten: (1) **intern** (eigen logins van DZT): Bitwarden, los van het portaal; (2) **gedeeld met klanten of installateurs**: een kluis die aan het portaal gekoppeld is; welke kluis is nog open. **Oude waarden:** gezegd door Losseny, 12 december 2026: *"en als oude waarden zijn betekent dat de werkproces niet goes en dat ligt niet aan software"* (over verouderde waarden: dat is het werkproces, hoort bij discipline). Na uitleg van Claude over het verschil met de vorige waarde na een wijziging (die is nu kwijt, `werk/projectdoc.mjs:193`): *"ja dat tweede herken ik, neem het mee kan opgelost woorden in portaal zelf"*: knelpunt voor Dennie, op te lossen in het portaal met een geschiedenis per veld. **Discipline:** voorstel Claude, 12 december 2026; **besluit Losseny, 12 december 2026:** *"ja neem over en leg vast"*. (1) Het portaal de makkelijkste plek maken: via Claude in het projectlog of Documentatie zetten; wat via mail of WhatsApp binnenkomt, met de bron naar het projectlog. (2) Vaste momenten: ticket sluiten met een korte opmerking (voorstel Jona, 11 december 2026); een klus is pas af als projectlog en Documentatie bijgewerkt zijn; in de stand-up de vraag "staat het in het portaal?". (3) Zichtbaar maken: uren op een project zonder logregel die dag als signaal (bouwwerk voor Dennie). (4) Het goede voorbeeld: kennis over klanten uit `dzt-personal` naar het portaal; eigen planning, uren en mailconcepten blijven hier. Alleen vastleggen wat je bij een storing nodig hebt: wat veranderde, waarom en door wie. **Overzetten (PRO-1486):** gezegd door Losseny, 12 december 2026: *"kunnen we later bespreken"*. |

## Logboek

- **12 december 2026** (Losseny vroeg; Claude schreef): eerste versie, met de opzet van Dennie, de stand van het portaal,
  de inspiratie uit Logidon en dzt-personal en de richting.
- **12 december 2026** (gezegd door Losseny; Claude schreef): antwoord op vraag 1.
- **12 december 2026** (gezegd door Losseny; Claude schreef): vraag 2, eerste deel: sheet weg, handleidingen generiek per merk met een verwijzing vanuit de klant.
- **12 december 2026** (besluit Losseny; Claude schreef): werkinstructie in de kennisbank, pdf van de fabrikant in Drive per merk.
- **12 december 2026** (gezegd door Losseny; Claude schreef): vraag 2 afgerond: werkinstructies per klant en oude waarden ontbreken.
- **12 december 2026** (correctie, gezegd door Losseny; Claude schreef): Losseny is akkoord met de hele tabel van zeven punten, niet alleen met twee; de eerdere lezing doorgestreept.
- **12 december 2026** (besluit Losseny; Claude schreef): antwoord op vraag 3.
- **12 december 2026** (gezegd door Losseny; Claude schreef): vraag 4, eerste deel (machine geen probleem voor nu; wachtwoorden een risico, keuze Bitwarden snel doorhakken).
- **12 december 2026** (Claude): correctie over partners en wachtwoorden: de route staat bewust in `PARTNER_ROUTES`.
- **12 december 2026** (gezegd door Losseny; Claude schreef): partners alleen toegang in overleg, per klus; voorstel om Bitwarden aan het portaal te koppelen.
- **12 december 2026** (gezegd door Losseny; Claude schreef): twee soorten wachtwoorden: intern naar Bitwarden; gedeeld met klanten of installateurs in een kluis gekoppeld aan het portaal, product nog open.
- **12 december 2026** (Claude, op verzoek van Losseny): voorstel van Jona over Bitwarden opgehaald en als §3e toegevoegd.
- **12 december 2026** (Claude, op verzoek van Losseny): onbekende punten over Bitwarden uitgezocht, §3f.
- **12 december 2026** (Claude, op verzoek van Losseny): bereikbaarheid, prijs en certificaten van Bitwarden, §3g.
- **12 december 2026** (gezegd door Losseny; Claude schreef): conclusie over self-hosted: het voordeel is vooral het zelf beheren van de data.
- **12 december 2026** (Claude, op vraag van Losseny): hosten op Hetzner of RunCloud uitgezocht.
- **12 december 2026** (Claude, op vraag van Losseny): §3h, tijdelijk tonen via het portaal en Secrets Manager voor Neryx.
- **12 december 2026** (Claude, op vraag van Losseny): Passbolt uitgezocht, §3i.
- **12 december 2026** (gezegd door Losseny; Claude schreef): vraag 4, oude waarden: verouderd is werkproces; de vorige waarde na een wijziging is een knelpunt, op te lossen in het portaal.
- **12 december 2026** (besluit Losseny; Claude schreef): vraag 4 afgerond met de aanpak voor discipline; overzetten later.
- **12 december 2026** (gezegd door Losseny, bij versie 1 van het concept aan Dennie): *"sherpa werk op mijn laptop gaat uiteindelijk naar hert portaal zodra ik klaar ben dat was mijn vanaf het begin"*. Concept aangepast: voorstel Drive-structuur erbij, hosten bij Hetzner of zoals Neryx (on-prem op kantoor, beheer via Headscale, volgens `~/Projects/neryx/README.md`), zin over Jona weg.
- **12 december 2026** (Claude, op verzoek van Losseny): antwoord aan Dennie (versie 5) als concept in Gmail gezet, in de thread van zijn mail; niet verstuurd.
- **12 december 2026** (Claude, op verzoek van Losseny): antwoord aan Dennie (versie 6) verstuurd, bericht `1a26aa55532cef36`.
- **12 december 2026** (Claude, op verzoek van Losseny): mail over de kluis verstuurd aan Jona en Dennie, bericht `1a26ac0f8ad872ff`.
- **15 december 2026** (opgehaald door Claude op verzoek van Losseny): antwoord van Dennie van 13 december 2026: portaal leidend, sheet vervalt, rapporten met zicht, support per week (28 december Losseny); vraag of de werkwijze klopt ([mail](mail/2026-12-13-klantdocumentatie-aangepast-dennie.md)). Bitwarden: besluit Dennie voor cloud EU als uitgangspunt ([mail](mail/2026-12-14-bitwarden-jona-uitgezocht-en-antwoord-dennie.md)).
