# Module: Schil

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 20 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De schil is wat elke pagina van het portaal deelt. Het script `dzt-schil.js` laadt op bijna elke pagina voor de app, zet het thema en levert de bouwstenen waarmee schermen tekenen en met de server praten. Op de host `portal.dztechnologies.dev` tekent het daarnaast het menu met de modules, de knoppen in de kopbalk, het zoekvenster en het feedbackvenster. Het stijlbestand `dzt-app.css` geeft alle schermen dezelfde vormgeving. `schilwerker.js` en de offline laag in het script laten Home en Learning zonder verbinding openen en lezen, achter een vlag. De map `huisstijl/` maakt documenten en mails in de huisstijl uit blokken, bedoeld voor de Claude-koppeling; `iconen/` levert de iconen voor het beginscherm. Het manifest van Command (`manifest.json`) hoort sinds 21 december 2026 bij de module command.

## Afbakening en bestanden

Erbij: het thema en de weergaven; de gedeelde bouwstenen (`h`, `vul`, `toast`, `api`, bevestiging, datumkiezer, avatar, kleurregel); het portaalmenu met groepen, tellers en het menu onder de avatar; de knoppen in de kopbalk; het zoekvenster als scherm; het feedbackvenster en de check-in als scherm; het ticketvenster als scherm; het sectiemenu; het inklapbare menu; de offline laag van het portaal en de gedeelde bouwsteen voor de servicewerkers; de gedeelde stijl; de iconen; de routes, de keuring, de opmaak, de controle en de scripts van de huisstijl.

Niet erbij (zie [koppelingen](koppelingen.md)): de routes waar de schil alleen aanroeper van is (feedback en check-in: kantoor-hulp; zoeken: zoeken-en-inbox; Vraag DZT: assistent-en-gesprek; tickets: service; Volgende: home; chat: chat-en-teambord; mail: mail-kern; profiel: profiel-en-team); `/api/ik` en de sloten per host en rol (identiteit, server); `opslot.js` (identiteit); `inbox.js` en het belletje; de pagina's en servicewerkers van Home en Learning; de wachtrijen van Uren en Service; de MCP-tools zelf (uren-mcp); `care/rapport.css` en `factuur_pdf.mjs`; de eigen themakeuze van Command in `app.js`; het manifest van Command (`manifest.json`, sinds 21 december 2026 bij command, zie CMD-46).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `dzt-schil.js` | Thema, bouwstenen, datumkiezer, offline laag, ticketvenster, portaalmenu, feedback, check-in, kopbalk, zoekvenster, sectiemenu, inklapbaar menu | 1428 |
| `schilwerker.js` | De gedeelde bouwsteen voor de servicewerkers van Home en Learning | 61 |
| `dzt-app.css` | De gedeelde stijl (vaste kopie van `dzt-style`) | 694 |
| `iconen/maak-iconen.py` | Maakt `icoon.svg` en de drie PNG-iconen | 20 |
| `iconen/icoon.svg`, `iconen/icoon-180.png`, `iconen/icoon-192.png`, `iconen/icoon-512.png`, `iconen/logo-wit.png` | De beelden zelf | beeld |
| `huisstijl/routes.mjs` | De vijf routes, de daglimiet, de controle van de PDF | 166 |
| `huisstijl/document.mjs` | De keuring van vorm en inhoud en de HTML van een document | 248 |
| `huisstijl/mail.mjs` | De keuring en de HTML en platte tekst van een mail | 83 |
| `huisstijl/controle.py` | De controle van een PDF met PyMuPDF | 71 |
| `huisstijl/bijwerken.mjs` | De vaste kopieën overnemen en controleren | 61 |
| `huisstijl/stijl-cli.mjs` | De schakelaar `mcp.stijl` zetten en lezen | 15 |
| `huisstijl/bron.json` | Welke kopieën er zijn, met sha256, repo en commit | 53 |
| `huisstijl/regels.md` | Vaste kopie: de regels van `dzt-style` voor een AI | 19 |
| `huisstijl/merkspec.md` | Vaste kopie: de merkregels | 135 |
| `huisstijl/voorbeeld-roadmap.html` | Vaste kopie: het voorbeelddocument | 71 |
| `huisstijl/mail-maak.mjs.txt` | Vaste kopie: het mailsjabloon, niet uitgevoerd | 108 |
| `huisstijl/toets.mjs` | De moduletoets van de huisstijl | 264 |
| `migraties/1340-mcp-stijl.sql` | `stijl_document`, de rechten en de vlag `mcp.stijl` | 38 |
| `migraties/1194-portaal-offline.sql` | De vlaggen `portaal.offline` en `portaal.offline.team` | 8 |
| `server.mjs` | De statische bestanden, de registratie van de routes, `portaal_offline` in `/api/ik`, het pad op het portaal | 2411 (deel) |
| `urenmcp/mcp.mjs` | De drie tools van de groep stijl (module uren-mcp) | 1555 (deel) |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:170` (import), `server.mjs:930` (`maakHuisstijlRoutes`), `server.mjs:1195` (`/schilwerker.js`), `server.mjs:1204` (`/dzt-app.css`, `/dzt-schil.js`, `/logo-wit.png`), `server.mjs:1207` (de iconen), `server.mjs:1326` (de schilbestanden zonder aanmelding, voor de adresfilters), `server.mjs:267` (`stijldocumenten` in `PORTAAL_PAD`), `server.mjs:664` (`portaal_offline`), `server.mjs:235`, `server.mjs:241`, `server.mjs:251`, `server.mjs:257`, `server.mjs:345`, `server.mjs:351`, `server.mjs:361`, `server.mjs:366` (de lijsten per adres en rol). In `app.js` en `werk/scherm.js` staat geen scherm van deze module; ze gebruiken de bouwstenen. De module heeft geen achtergrondtaak op de server.

Gelezen, helemaal: `dzt-schil.js`, `schilwerker.js`, `manifest.json`, `iconen/maak-iconen.py`, `huisstijl/routes.mjs`, `huisstijl/document.mjs`, `huisstijl/mail.mjs`, `huisstijl/controle.py`, `huisstijl/bijwerken.mjs`, `huisstijl/stijl-cli.mjs`, `huisstijl/bron.json`, `huisstijl/regels.md`, `migraties/1340-mcp-stijl.sql`.

Gelezen, deels: `dzt-app.css` (de koppen van de onderdelen en de regels 1-33, 125-137, 156-160, 609-660); `server.mjs` (de regels hierboven en 262-277, 1283-1288, 1318-1328, 1495-1510); `urenmcp/mcp.mjs` (70-77, 85, 127-132, 1030-1050, 1478-1520); `hulp.mjs` (13-20); `migraties/1194-portaal-offline.sql` (1-8, afgekapt op de breedte); `huisstijl/toets.mjs` (1-5, de koppen van de zes blokken, 152-160, 200-215, 240-258); `portaal/toets.mjs` (de regels die op de namen van de schil zoeken oplevert); `opslot.js` (de kop en het begin); `huisstijl/merkspec.md` (de koppen); `huisstijl/mail-maak.mjs.txt` (1-12); `CLAUDE.md` (1752-1768, 2255-2400 op de zoekregels, 3490-3535); `docs/ARCHITECTURE.md` (53-56); `docs/DESIGN_SYSTEM.md` (de zoekregels); `scripts/uren.mjs` (de zoekregels op portaal).

Niet gelezen: `huisstijl/voorbeeld-roadmap.html` (vaste kopie van een voorbeeld); de PNG- en SVG-bestanden als beeld; `docs/dzt-stijl-norm.md` en `docs/dzt-stijl-plan.md`; `factuur_pdf.mjs`; `portaal/portaal.js`, `learning.js`, `inbox.js` en de andere schermen die de bouwstenen gebruiken (alleen gezocht op de namen); de plannen in `plannen/` (staan buiten de repo).

## Onderwerpen zonder eigen bestand

- `achtergrondtaken.md` ontbreekt: de module heeft geen taak met `elke(...)` op de server (gezocht in [inventaris/achtergrondtaken.md](../../../inventaris/achtergrondtaken.md) op schil, stijl en huisstijl). De klokken in de browser staan in [flags en instellingen](flags-en-instellingen.md).

## Wie mag wat

Het menu en de knoppen verbergen alleen; de server beslist per route. De rij rol per recht is niet in deze module gelezen (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| Iedereen, ook zonder aanmelding | `/dzt-app.css`, `/dzt-schil.js` en `/logo-wit.png` ophalen | `server.mjs:1326` |
| Rol niet partner, marketing of klant | Home en Uren in het menu | `dzt-schil.js:662`, `dzt-schil.js:664` |
| `werk.gebruiken` of `werk.eigen` | Service in het menu; de zoekknop en het zoekvenster (niet voor de rollen partner, marketing en klant); de wachtrij van Service versturen | `dzt-schil.js:661`, `dzt-schil.js:982`, `dzt-schil.js:414` |
| `werk.gebruiken` | Projecten in het menu (ook de rol partner); Dev (niet voor de rollen stagiair en partner); + Ticket maken in het zoekvenster; de knop Mijn taken (niet voor de rollen finance, partner, marketing, klant, stagiair en agent) | `dzt-schil.js:664-665`, `dzt-schil.js:1148`, `dzt-schil.js:986` |
| `command` in `/api/ik` (volgens het commentaar alleen de eigenaar) | Vandaag, Deals, Offertes, Orders, Geld, Bedrijf, Mail, Concepten, Notities, Werknemers, Strategie, HR, Werklijst in het menu; de teller bij Mail; de knop Volgende; Feedback onder de avatar; geen knop Feedback geven | `dzt-schil.js:667-668`, `dzt-schil.js:672-673`, `dzt-schil.js:680-682`, `dzt-schil.js:687`, `dzt-schil.js:690`, `dzt-schil.js:707`, `dzt-schil.js:1040`, `dzt-schil.js:958`, `dzt-schil.js:929` |
| `command` met `offboarding`, `groei`, `fit` of `financien` in `/api/ik` | Offboarding en de onderdelen onder Privé in het menu | `dzt-schil.js:690-691` |
| `marketing` in `/api/ik` | Marketing in het menu | `dzt-schil.js:674` |
| Geen `command`, wel `offerte.lezen` | Offertes (lezen) in het menu | `dzt-schil.js:677` |
| Geen `command`, wel `kansen` in `/api/ik` | Kansen in het menu | `dzt-schil.js:677` |
| `rit.overzicht` | Ritten en bonnen in het menu | `dzt-schil.js:683` |
| Rol niet finance, partner, marketing of klant | Learning, Team en Wie is waar in het menu | `dzt-schil.js:661`, `dzt-schil.js:684` |
| `teambord` in `/api/ik` | Chat in het menu, de teller bij Chat en de chatknop | `dzt-schil.js:684`, `dzt-schil.js:722`, `dzt-schil.js:996` |
| `vraagdzt` in `/api/ik` | Vraag DZT in het zoekvenster | `dzt-schil.js:1143` |
| `uur.eigen` | De wachtrij van Uren versturen vanuit een andere module | `dzt-schil.js:415` |
| `portaal_offline` in `/api/ik` (de eigenaar, het team of één account, achter `portaal.offline`) | Offline lezen, kennisartikelen bewaren, de schil offline | `server.mjs:664`, `dzt-schil.js:402` |
| Rol met een waarde, niet partner, marketing, klant of kantoorscherm | De link naar het portaal op de oude adressen | `dzt-schil.js:1316` |
| De eigen kring (geen agent-account; rol niet agent, finance, partner, marketing, klant of kantoorscherm) | De vijf routes van de huisstijl | `huisstijl/routes.mjs:69`, `hulp.mjs:13-14` |
| De maker van een document | De PDF openen; een nieuwe versie maken met `vervangt` | `huisstijl/routes.mjs:78`, `huisstijl/routes.mjs:116` |
| De eigenaar (`cc.eigenaar` en het adres van `EIGENAAR`) | Alle documenten in de lijst en elke PDF | `huisstijl/routes.mjs:70`, `huisstijl/routes.mjs:78`, `huisstijl/routes.mjs:144` |
| Wie de server beheert | `npm run stijl`, `npm run huisstijl:bijwerken` | `package.json:161-162` |

## Functionaliteiten

51 functionaliteiten, één bestand per functionaliteit, in zes groepen onder `functionaliteiten/`.

### Basis: thema, bouwstenen en hulpen op elke pagina (`functionaliteiten/basis/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| SCH-01 | Thema: licht of donker op tijd of op eigen keuze | aan | [sch-01-thema-licht-of-donker.md](functionaliteiten/basis/sch-01-thema-licht-of-donker.md) |
| SCH-02 | Rustig: een sobere weergave | aan | [sch-02-rustig.md](functionaliteiten/basis/sch-02-rustig.md) |
| SCH-03 | De lichte stand: dezelfde schermen zonder zware effecten | aan (de standaard) | [sch-03-lichte-stand.md](functionaliteiten/basis/sch-03-lichte-stand.md) |
| SCH-04 | Eén kleurregel voor getallen (`dztKleur`) | aan | [sch-04-kleurregel-voor-getallen.md](functionaliteiten/basis/sch-04-kleurregel-voor-getallen.md) |
| SCH-05 | De bouwstenen van elke schil: `h`, `vul` en `toast` | aan | [sch-05-bouwstenen-h-vul-en-toast.md](functionaliteiten/basis/sch-05-bouwstenen-h-vul-en-toast.md) |
| SCH-06 | De gedeelde `api`: verzoeken aan de server met duidelijke fouten | aan | [sch-06-gedeelde-api.md](functionaliteiten/basis/sch-06-gedeelde-api.md) |
| SCH-07 | Eigen bevestiging en tekstvraag | aan | [sch-07-bevestiging-en-tekstvraag.md](functionaliteiten/basis/sch-07-bevestiging-en-tekstvraag.md) |
| SCH-08 | Slimme datumkiezer | aan | [sch-08-slimme-datumkiezer.md](functionaliteiten/basis/sch-08-slimme-datumkiezer.md) |
| SCH-09 | Getallen die oplopen | aan; in de lichte stand zonder animatie | [sch-09-getallen-die-oplopen.md](functionaliteiten/basis/sch-09-getallen-die-oplopen.md) |
| SCH-10 | De avatar: profielfoto of initialen | aan | [sch-10-avatar.md](functionaliteiten/basis/sch-10-avatar.md) |

### Het portaalmenu en wat eromheen hangt (`functionaliteiten/portaalmenu/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| SCH-11 | Het portaalmenu: de modules die je mag, boven de schermen van elke schil | aan, alleen op het portaal | [sch-11-het-portaalmenu-modules-per-rol-en-recht.md](functionaliteiten/portaalmenu/sch-11-het-portaalmenu-modules-per-rol-en-recht.md) |
| SCH-12 | Groepen in het menu: in- en uitklappen en door naar de Home van de sectie | aan, alleen op het portaal | [sch-12-groepen-in-het-menu.md](functionaliteiten/portaalmenu/sch-12-groepen-in-het-menu.md) |
| SCH-13 | De secties voor de Home per sectie (`dztSecties`) | aan, alleen op het portaal | [sch-13-secties-voor-de-home-per-sectie.md](functionaliteiten/portaalmenu/sch-13-secties-voor-de-home-per-sectie.md) |
| SCH-14 | Tellers bij Mail en Chat in het menu | aan, alleen op het portaal | [sch-14-tellers-bij-mail-en-chat.md](functionaliteiten/portaalmenu/sch-14-tellers-bij-mail-en-chat.md) |
| SCH-15 | Feedback geven en Mijn meldingen | aan, alleen op het portaal | [sch-15-feedback-geven-en-mijn-meldingen.md](functionaliteiten/portaalmenu/sch-15-feedback-geven-en-mijn-meldingen.md) |
| SCH-16 | Antwoord geven op een vraag over je melding | aan, alleen op het portaal | [sch-16-antwoord-op-een-vraag-over-je-melding.md](functionaliteiten/portaalmenu/sch-16-antwoord-op-een-vraag-over-je-melding.md) |
| SCH-17 | De check-in van de week | aan, alleen op het portaal | [sch-17-check-in-van-de-week.md](functionaliteiten/portaalmenu/sch-17-check-in-van-de-week.md) |
| SCH-18 | Overal dezelfde kop: DZT Portaal, zonder Naar Command | aan, alleen op het portaal | [sch-18-overal-dezelfde-kop.md](functionaliteiten/portaalmenu/sch-18-overal-dezelfde-kop.md) |
| SCH-19 | Je avatar rechtsboven met Profiel, Instellingen en Feedback | aan, alleen op het portaal | [sch-19-menu-onder-je-avatar.md](functionaliteiten/portaalmenu/sch-19-menu-onder-je-avatar.md) |
| SCH-20 | Inklapbaar menu op de computer | aan | [sch-20-inklapbaar-menu.md](functionaliteiten/portaalmenu/sch-20-inklapbaar-menu.md) |
| SCH-21 | Het sectiemenu: streepjes per sectie van het scherm | aan | [sch-21-sectiemenu.md](functionaliteiten/portaalmenu/sch-21-sectiemenu.md) |
| SCH-22 | Link naar het portaal op de oude adressen | aan, alleen op de vier oude adressen | [sch-22-link-naar-het-portaal-op-de-oude-adressen.md](functionaliteiten/portaalmenu/sch-22-link-naar-het-portaal-op-de-oude-adressen.md) |
| SCH-23 | Command één keer herladen bij een leeg scherm | aan, alleen in Command | [sch-23-command-herladen-bij-een-leeg-scherm.md](functionaliteiten/portaalmenu/sch-23-command-herladen-bij-een-leeg-scherm.md) |

### De kopbalk en het zoekvenster (`functionaliteiten/kopbalk-en-zoeken/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| SCH-24 | De zoekknop en de sneltoetsen | aan, alleen op het portaal | [sch-24-zoekknop-en-sneltoetsen.md](functionaliteiten/kopbalk-en-zoeken/sch-24-zoekknop-en-sneltoetsen.md) |
| SCH-25 | Het zoekvenster: zoeken door het portaal | aan, alleen op het portaal | [sch-25-het-zoekvenster.md](functionaliteiten/kopbalk-en-zoeken/sch-25-het-zoekvenster.md) |
| SCH-26 | Vraag DZT in het zoekvenster | aan voor wie `vraagdzt` heeft in `/api/ik` | [sch-26-vraag-dzt-in-het-zoekvenster.md](functionaliteiten/kopbalk-en-zoeken/sch-26-vraag-dzt-in-het-zoekvenster.md) |
| SCH-27 | Snel een ticket maken | aan | [sch-27-snel-een-ticket-maken.md](functionaliteiten/kopbalk-en-zoeken/sch-27-snel-een-ticket-maken.md) |
| SCH-28 | Snelle invoer in de tickettitel: `@naam`, `#klant` en een deadline | aan | [sch-28-snelle-invoer-in-de-tickettitel.md](functionaliteiten/kopbalk-en-zoeken/sch-28-snelle-invoer-in-de-tickettitel.md) |
| SCH-29 | De knop Mijn taken in de kopbalk | aan, alleen op het portaal | [sch-29-knop-mijn-taken.md](functionaliteiten/kopbalk-en-zoeken/sch-29-knop-mijn-taken.md) |
| SCH-30 | De knop Volgende: langs wat op je wacht | aan, alleen op het portaal | [sch-30-knop-volgende.md](functionaliteiten/kopbalk-en-zoeken/sch-30-knop-volgende.md) |
| SCH-31 | De chatknop in de kopbalk | aan voor wie `teambord` heeft in `/api/ik` | [sch-31-chatknop-in-de-kopbalk.md](functionaliteiten/kopbalk-en-zoeken/sch-31-chatknop-in-de-kopbalk.md) |
| SCH-32 | De verversknop in de geïnstalleerde app | aan, alleen in een geïnstalleerde app zonder muis | [sch-32-verversknop.md](functionaliteiten/kopbalk-en-zoeken/sch-32-verversknop.md) |
| SCH-33 | Het scherm delen met een link die het inloggen overleeft | aan; de knop alleen op het portaal | [sch-33-het-scherm-delen-met-een-link.md](functionaliteiten/kopbalk-en-zoeken/sch-33-het-scherm-delen-met-een-link.md) |

### Offline (`functionaliteiten/offline/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| SCH-34 | Offline lezen: een kopie van antwoorden op het toestel | flag `portaal.offline` (false) | [sch-34-offline-lezen-kopie-van-antwoorden.md](functionaliteiten/offline/sch-34-offline-lezen-kopie-van-antwoorden.md) |
| SCH-35 | Kopieën wissen bij een ander account, de schakelaar uit of geen toegang | aan | [sch-35-kopieen-wissen.md](functionaliteiten/offline/sch-35-kopieen-wissen.md) |
| SCH-36 | Kennisartikelen offline bewaren | flag `portaal.offline` (false) | [sch-36-kennisartikelen-offline-bewaren.md](functionaliteiten/offline/sch-36-kennisartikelen-offline-bewaren.md) |
| SCH-37 | De wachtrijen van Uren en Service versturen vanuit een andere module | flag `portaal.offline` (false) | [sch-37-wachtrijen-vanuit-een-andere-module.md](functionaliteiten/offline/sch-37-wachtrijen-vanuit-een-andere-module.md) |
| SCH-38 | De schil offline: de pagina en haar onderdelen uit een cache | flag `portaal.offline` (false) | [sch-38-de-schil-offline-via-de-servicewerker.md](functionaliteiten/offline/sch-38-de-schil-offline-via-de-servicewerker.md) |

### Stijl, manifest en iconen (`functionaliteiten/stijl-en-iconen/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| SCH-39 | De gedeelde stijl van alle schermen (`dzt-app.css`) | aan | [sch-39-de-gedeelde-stijl.md](functionaliteiten/stijl-en-iconen/sch-39-de-gedeelde-stijl.md) |
| SCH-40 | Het manifest van Command voor het beginscherm | verplaatst naar CMD-46 | [sch-40-manifest-van-command.md](functionaliteiten/stijl-en-iconen/sch-40-manifest-van-command.md) |
| SCH-41 | App-iconen en het witte logo | aan | [sch-41-app-iconen-en-logo.md](functionaliteiten/stijl-en-iconen/sch-41-app-iconen-en-logo.md) |

### Documenten en mail in de huisstijl (`functionaliteiten/huisstijl/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| SCH-42 | De huisstijl lezen | aan; de tool achter flag `mcp.stijl` (false) | [sch-42-huisstijl-lezen.md](functionaliteiten/huisstijl/sch-42-huisstijl-lezen.md) |
| SCH-43 | Een document in huisstijl maken als PDF | aan; de tool achter flag `mcp.stijl` (false) | [sch-43-een-document-in-huisstijl-maken.md](functionaliteiten/huisstijl/sch-43-een-document-in-huisstijl-maken.md) |
| SCH-44 | De keuring van vorm en inhoud van een document of mail | aan | [sch-44-keuring-van-vorm-en-inhoud.md](functionaliteiten/huisstijl/sch-44-keuring-van-vorm-en-inhoud.md) |
| SCH-45 | De vaste opmaak van het document | aan | [sch-45-de-vaste-opmaak-van-het-document.md](functionaliteiten/huisstijl/sch-45-de-vaste-opmaak-van-het-document.md) |
| SCH-46 | De controle van de gemaakte PDF | aan | [sch-46-de-controle-van-de-pdf.md](functionaliteiten/huisstijl/sch-46-de-controle-van-de-pdf.md) |
| SCH-47 | Een nieuwe versie van een eigen document | aan | [sch-47-een-nieuwe-versie-van-een-document.md](functionaliteiten/huisstijl/sch-47-een-nieuwe-versie-van-een-document.md) |
| SCH-48 | De lijst van eigen documenten en de PDF openen | aan; geen scherm | [sch-48-eigen-documenten-en-de-pdf-openen.md](functionaliteiten/huisstijl/sch-48-eigen-documenten-en-de-pdf-openen.md) |
| SCH-49 | Een mail opmaken in huisstijl | aan; de tool achter flag `mcp.stijl` (false) | [sch-49-een-mail-opmaken-in-huisstijl.md](functionaliteiten/huisstijl/sch-49-een-mail-opmaken-in-huisstijl.md) |
| SCH-50 | De vaste kopieën van `dzt-style` bijwerken en controleren | aan (script) | [sch-50-vaste-kopieen-van-dzt-style.md](functionaliteiten/huisstijl/sch-50-vaste-kopieen-van-dzt-style.md) |
| SCH-51 | De schakelaar `mcp.stijl` zetten en de stand lezen | aan (script) | [sch-51-de-schakelaar-mcp-stijl.md](functionaliteiten/huisstijl/sch-51-de-schakelaar-mcp-stijl.md) |

De vijf routes van `huisstijl/routes.mjs` staan bij SCH-42 (`GET /api/huisstijl`), SCH-43 en SCH-47 (`POST /api/stijldocumenten`), SCH-48 (`GET /api/stijldocumenten`, `GET /api/stijldocumenten/:id/pdf`) en SCH-49 (`POST /api/stijlmail`). De statische paden staan bij SCH-38 (`/schilwerker.js`), SCH-39 (`/dzt-app.css`) en SCH-41 (de iconen en `/logo-wit.png`); `/dzt-schil.js` zelf draagt SCH-01 tot en met SCH-37. Het statische pad `/manifest.json` (`server.mjs:1202`) hoort sinds 21 december 2026 bij de module command (CMD-46).

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Gegevens | [gegevens.md](gegevens.md) |
| Regels en harde grenzen | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Flags en instellingen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Koppelingen | [koppelingen.md](koppelingen.md) |
| Offline en toestellen | [offline-en-toestellen.md](offline-en-toestellen.md) |
| Herkomst | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen en niet onderzocht | [open-vragen.md](open-vragen.md) |

De ingangen voor het vervolgonderzoek staan onderaan elk bestand van een functionaliteit.

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast. De tabel onder Afbakening en bestanden hierboven is op 21 december 2026 bijgewerkt naar de nieuwe toewijzing. De oude beschrijving in SCH-40 is weggehaald; die staat nu in CMD-46 (besluit Losseny, 21 december 2026: *"alles klopt"*). De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Weggegaan:**

| Bestand | Ging naar | Genoemd in deze module | Genoemd in de nieuwe module |
|---|---|---|---|
| `manifest.json` | `command` | 1 | 0 |
