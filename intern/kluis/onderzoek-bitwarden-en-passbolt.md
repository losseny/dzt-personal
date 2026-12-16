# De kluis: onderzoek naar Bitwarden en Passbolt

> Afgesplitst van [klantdocumentatie.md](../klantdocumentatie/klantdocumentatie.md) op 16 december 2026; daar staat welk §-nummer in welk bestand
> staat. De tekst hieronder is ongewijzigd.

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
[../../development/neryx/taken.md](../../development/neryx/taken.md), Ideeën voor later. **Argument voor één kluis** (Claude, 12 december 2026): één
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
