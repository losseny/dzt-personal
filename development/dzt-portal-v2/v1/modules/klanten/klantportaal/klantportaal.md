# Module: Klantportaal

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de
hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

Mijn DZT (in het scherm "My DZT") is het portaal voor klanten op de host `mijn.dztechnologies.dev`, pad `/mijn` of `/`. Een klantaccount ziet daar alleen zijn eigen klant: acties en voortgang van zijn project, tickets met berichten, offertes, orders met leveringen, facturen, onderhoud, beveiligingsupdates, het gedocumenteerde systeem en documenten. Hij stelt een vraag die een ticket wordt, reageert op een actie of ticket, vraagt een akkoord en ziet een gemarkeerd wachtwoord na een code. Het portaal heeft een eigen login met wachtwoord, verplichte MFA (code-app of passkey), herstelcodes en een code per mail; dezelfde login geeft een ondertekend bewijs aan andere apps. Daarnaast staat een offerte als webpagina op `/offerte/<id>/v<n>/`, waar de klant opmerkingen plaatst, opties kiest en accepteert, ook via een persoonlijke link zonder account. De eigenaar beheert de toegang op de klantkaart in Command en in de instellingen van het portaal. Alles is een regel, geen AI (`klantportaal/routes.mjs:2`, `webofferte/webofferte.mjs:5`).

## Afbakening en bestanden

Erbij: het scherm en de routes van Mijn DZT; de voorvertoning en het meekijken; de toegang van klantaccounts; de klantlogin met MFA, passkeys, herstelcodes, code per mail, sessie en de uitgever voor apps; de klantmail met het beheerscript `scripts/klantmail.mjs` en de SMTP-relay; de democlant en de proefserver; de zendingen en de kabelimport die in `klantportaal/routes.mjs` staan; de webofferte met upload, serveren, opmerkingen, besluiten, antwoorden, meekijkers, persoonlijke links met code en offline lezen.

Niet erbij (zie [koppelingen](koppelingen.md)): de offertes zelf, Sales en Akkoord bevestigen (Offertes); de tickets, projecttaken en het bericht aan de klant vanuit Werk (Service, Projecten); de projectdocumentatie, de modelfoto en het installatierapport (Projectdocumenten); oplevering, het online akkoord op het opleverrapport en voortgang (Projectuitvoering); Care-uren en het Care-rapport (Care); de beveiligingsupdates (Beveiliging); het slot van de eigenaar (Identiteit); de klantkaart als geheel (Klanten); de voordeur (Uitrol en bewaking).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `klantportaal/routes.mjs` | Alle routes van Mijn DZT, het beheer van de toegang, zendingen en de kabelimport; de pure regels voor tickets, titels, zendingen, kabels, perioden | 739 |
| `klantportaal/scherm.js` | Het scherm van Mijn DZT (`/mijn.js`) | 777 |
| `klantportaal/mijn.html` | De pagina van Mijn DZT | 167 |
| `klantportaal/login.mjs` | De klantlogin: wachtwoord, TOTP, link, code per mail, MFA, herstelcodes, passkeys, sessie, uitgever voor apps, `naCommit` | 678 |
| `klantportaal/login.js` | De inlogpagina, de wizard en Sign-in settings (`/mijn-login.js`) | 322 |
| `klantportaal/login.html` | De inlogpagina (`/`, `/welkom`, `/aanmelden` op `mijn.`) | 124 |
| `klantportaal/klantmail.mjs` | De drie vaste klantmails, het plafond en de schaduw; `maakMail` | 116 |
| `klantportaal/smtp.mjs` | De SMTP-relay | 122 |
| `scripts/klantmail.mjs` | `npm run klantmail`: het relay-account opslaan, een proefmail, de stand en de vlag `klantlogin.mail` aan of uit (KPO-45) | 53 |
| `klantportaal/inlogfout.mjs` | Foute codes en wachtwoorden tellen | 28 |
| `klantportaal/webauthn.mjs` | De controle van passkeys | 114 |
| `klantportaal/login-cli.mjs` | `npm run login` | 42 |
| `klantportaal/demo.mjs` | De democlant | 123 |
| `klantportaal/demo/` | PDF's en een tekening voor de democlant (zes bestanden) | - |
| `klantportaal/proef.mjs` | De lokale proefserver | 99 |
| `klantportaal/toets.mjs`, `toets-login.mjs`, `toets-klantmail.mjs`, `toets-webauthn.mjs` | Toetsen | 561, 344, 293, 72 |
| `webofferte/webofferte.mjs` | Publiceren, upload, serveren, opmerkingen, besluiten, antwoorden, meekijkers, de servicewerker | 535 |
| `webofferte/link.mjs` | De persoonlijke link | 115 |
| `webofferte/linkcode.mjs` | De code per mail bij accepteren via een link | 98 |
| `webofferte/link.html`, `webofferte/link.js` | De pagina `/o` | 34, 28 |
| `webofferte/sjabloon.mjs` | Het sjabloon van een bundel | 124 |
| `webofferte/demo.mjs`, `webofferte/proef-upload.mjs` | De demobundel en de proef van de upload | 56, 26 |
| `webofferte/toets.mjs`, `webofferte/toets-zip.mjs` | Toets en hulpbestand | 412, 30 |
| `server.mjs` | Het slot van de rol klant, de host `mijn.`, de login- en linkroutes, de upload, de webpagina, de statische bestanden, de relay | 2411 (deel) |
| `app.js` | Het blok Mijn DZT (klantportaal) op de klantkaart | 10624 (deel) |
| `portaal/portaal.js` | Instellingen, Klanten in My DZT | (deel) |
| Migraties | `1189`, `1213`, `1214`, `1215`, `1220`, `1222`, `1228`, `1232`, `1240`, `1242`, `1246`, `1253`, `1287`, `1310` (deel), `1319`, `1320`, `1322`, `1611`, `1612` | 80, 28, 31, 34, 28, 60, 59, 103, 55, 4, 4, 41, 16, 41, 7, 61, 33, 13, 4 |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:163-168` en `server.mjs:208-209` (imports); `server.mjs:352-361` (rol klant en host `mijn.`); `server.mjs:480` (de login); `server.mjs:648-649` (webofferte en link); `server.mjs:935-937` (de routes); `server.mjs:1116` en `server.mjs:1137` (geen bon); `server.mjs:1236-1237` (statische bestanden); `server.mjs:1311-1314` (de upload); `server.mjs:1346-1389` (de host `mijn.`, `/welkom`, `/aanmelden`, `/.well-known/dzt-login.json`, `/auth/klant/*`, `/o`, `/offerte-link.js`, `/api/offertelink`); `server.mjs:1484-1492` (de sessie en de linkgast); `server.mjs:1543-1547` (`/offerte-sw.js` en `/offerte/`); `server.mjs:1565-1570` en `server.mjs:1577` (het slot van de rol klant); `server.mjs:1759-1764` (de relay); `server.mjs:1793-1805` (de voordeur). Geen eigen achtergrondtaak (zie [achtergrondtaken](achtergrondtaken.md)). Schermen: `app.js:9156`, `app.js:9160-9239`; `portaal/portaal.js:1903-1932`.

Gelezen, helemaal: `klantportaal/routes.mjs`, `klantportaal/scherm.js`, `klantportaal/login.mjs`, `klantportaal/login.js`, `klantportaal/klantmail.mjs`, `klantportaal/smtp.mjs`, `klantportaal/inlogfout.mjs`, `klantportaal/webauthn.mjs`, `klantportaal/login-cli.mjs`, `klantportaal/demo.mjs`, `klantportaal/proef.mjs`, `webofferte/webofferte.mjs`, `webofferte/link.mjs`, `webofferte/linkcode.mjs`, `webofferte/link.js`, `webofferte/demo.mjs`, `webofferte/proef-upload.mjs`.

Gelezen, deels: `klantportaal/mijn.html`, `klantportaal/login.html` en `webofferte/link.html` (ids, formulieren en scripts); `webofferte/sjabloon.mjs` (1-40 en gezocht op code, api en export); `webofferte/toets-zip.mjs` (1-12); de toetsbestanden (de koppen van de blokken); de migraties hierboven (koppen, CREATE TABLE, flags, kolommen); `server.mjs` (345-384, 470-485, 640-655, 928-940, 1110-1140, 1225-1240, 1262-1273, 1300-1410, 1478-1582, 1755-1806 en wat zoeken op de namen van de module opleverde); `app.js` (9155-9239); `portaal/portaal.js` (1895-1936); `achtergrond.mjs` (40-46, 260-276); `mcp-tools.mjs` (385-400); `urenmcp/mcp.mjs` (1000-1030); `scripts/klantmail.mjs` (1-15); `huisstijl/mail.mjs` (1-6); `CLAUDE.md` (2852-2995, 3974-4013).

Niet gelezen: `klantportaal/demo/` (binaire bestanden); de trigger van migratie 1222 regel voor regel; de functies uit andere modules die het portaal aanroept (`installatieVan`, `opleveringVoorKlant`, `rijenVan`, `voorKlant`, `careUren`, `maakTicket`); `docs/onderzoek-eigen-login.md`. Reden: buiten de afbakening of alleen als koppeling genoemd.

## Wie mag wat

De rol `klant` heeft geen rechten in `rol_permissie`; de router en de routes zelf beslissen (`migraties/1189-klantportaal.sql:4-5`).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| Rol `klant` met een rij in `klant_toegang` | Mijn DZT van zijn klant en diens eindklanten lezen; een vraag stellen; reageren; akkoord vragen; voorkeuren zetten; een gemarkeerd wachtwoord zien na code; de webofferte van zijn klant lezen, opmerkingen plaatsen en besluiten; de servicewerker. Op elk adres alleen `KLANT_ROUTES` | `server.mjs:357-358`, `server.mjs:1566-1570`; `klantportaal/routes.mjs:221-243`; `webofferte/webofferte.mjs:343-345`, `server.mjs:1545` |
| De eigenaar (`cc.eigenaar` en het eigenaarsadres, niet de agent) | Elk portaal als voorvertoning; toegang geven, intrekken, afmelden, links en uitnodigingen; zendingen; webversies publiceren bij elk concept; antwoorden onder vragen; meekijkers; persoonlijke links; elke webofferte lezen | `klantportaal/routes.mjs:201`, `:231-235`, `:607`, `:662`, `:681`, `:696`, `:711`, `:722`, `:732`; `webofferte/webofferte.mjs:185-190`, `:285`, `:305`, `:328`; `webofferte/link.mjs:33`, `:91`, `:102` |
| Een teamlid met `werk.gebruiken` (niet klant, partner, stagiair, kantoorscherm, marketing, agent) | Meekijken in het portaal en de webofferte van de democlant en van een klant van zijn eigen lopende project, zonder geld en zonder schrijven; de kabelimport | `klantportaal/routes.mjs:204`, `:211-213`, `:634`; `webofferte/webofferte.mjs:336-340` |
| `offerte.schrijven` (zonder het eigenaarsadres) | Een webversie bij zijn eigen concept dat hij via Claude opstelde | `webofferte/webofferte.mjs:181-190` |
| Een aangewezen meekijker bij een offerte (actief teamlid) | De webpagina lezen, ook als concept; interne opmerkingen; nooit een besluit | `webofferte/webofferte.mjs:329-331`, `:371`, `:392-398` |
| Een linkgast (cookie van een persoonlijke link) | Alleen die ene uitgegeven webpagina; opmerkingen; besluiten met het adres van de link, accepteren na een code per mail | `webofferte/link.mjs:37-46`; `webofferte/webofferte.mjs:327`, `:420`, `:428-439` |
| Een account met toegang tot een app (`login_app_toegang`) | Een login op `mijn.` en een bewijs voor die app; nooit Mijn DZT zelf | `klantportaal/login.mjs:101-107`, `klantportaal/login.mjs:637-652` |
| De agent | Geen portaal, geen login, geen webofferte | `klantportaal/routes.mjs:201`, `:211`; `klantportaal/login.mjs:107`; `webofferte/webofferte.mjs:471` |
| Wie het script op de server draait | `npm run login`, de democlant, de proefserver, het relayscript | `klantportaal/login-cli.mjs:1-5`; `klantportaal/demo.mjs:8`; `scripts/klantmail.mjs:1-5` |

Een eindklant krijgt alleen een eigen account als de eigenaar dat geeft (`klantportaal/routes.mjs:218-219`).

## Functionaliteiten

Eén bestand per functionaliteit, in vier submappen van `functionaliteiten/`.

**Mijn DZT: het portaal van de klant** (`functionaliteiten/portaal/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| KPO-01 | Het portaal laden: alles in één verzoek | flag `klantportaal` (false) | [kpo-01-het-portaal-laden.md](functionaliteiten/portaal/kpo-01-het-portaal-laden.md) |
| KPO-02 | Welke klant: het klantaccount en de integrator met eindklanten | flag `klantportaal` (false) | [kpo-02-welke-klant-klantaccount-en-integrator.md](functionaliteiten/portaal/kpo-02-welke-klant-klantaccount-en-integrator.md) |
| KPO-03 | Voorvertoning door de eigenaar en meekijken door het team | flag `klantportaal` (false) | [kpo-03-voorvertoning-en-meekijken.md](functionaliteiten/portaal/kpo-03-voorvertoning-en-meekijken.md) |
| KPO-04 | Alleen offertes en contracten; de offertefase | flag `klantportaal` (false); per klant de kolom `portaal_alleen_offertes` (false) | [kpo-04-alleen-offertes-en-de-offertefase.md](functionaliteiten/portaal/kpo-04-alleen-offertes-en-de-offertefase.md) |
| KPO-05 | Overview: de stand, wat de klant moet doen en deze week | flag `klantportaal` (false) | [kpo-05-overview.md](functionaliteiten/portaal/kpo-05-overview.md) |
| KPO-06 | Project: acties met houder en de voortgang | flag `klantportaal` (false) | [kpo-06-project-acties-en-voortgang.md](functionaliteiten/portaal/kpo-06-project-acties-en-voortgang.md) |
| KPO-07 | Een actie openen en een comment plaatsen | flag `klantportaal` (false) | [kpo-07-een-actie-openen-en-reageren.md](functionaliteiten/portaal/kpo-07-een-actie-openen-en-reageren.md) |
| KPO-08 | Tickets: de lijst met de stand in de taal van de klant | flag `klantportaal` (false) | [kpo-08-tickets-lijst-en-stand.md](functionaliteiten/portaal/kpo-08-tickets-lijst-en-stand.md) |
| KPO-09 | Een ticket openen en antwoorden | flag `klantportaal` (false) | [kpo-09-een-ticket-openen-en-antwoorden.md](functionaliteiten/portaal/kpo-09-een-ticket-openen-en-antwoorden.md) |
| KPO-10 | Create a ticket: een vraag of wijzigingsverzoek wordt een ticket | flag `klantportaal` (false) | [kpo-10-een-ticket-maken.md](functionaliteiten/portaal/kpo-10-een-ticket-maken.md) |
| KPO-11 | Quotes: de offertes en de PDF van een versie | flag `klantportaal` (false) | [kpo-11-offertes-en-de-pdf.md](functionaliteiten/portaal/kpo-11-offertes-en-de-pdf.md) |
| KPO-12 | Akkoord vragen op een offerte zonder webpagina | flag `klantportaal` (false) | [kpo-12-akkoord-vragen-op-een-offerte.md](functionaliteiten/portaal/kpo-12-akkoord-vragen-op-een-offerte.md) |
| KPO-13 | Orders en leveringen: de trein | flag `klantportaal` (false) | [kpo-13-orders-en-leveringen.md](functionaliteiten/portaal/kpo-13-orders-en-leveringen.md) |
| KPO-14 | Zendingen bijhouden door de eigenaar | aan; zonder flag in de route | [kpo-14-zendingen-bijhouden.md](functionaliteiten/portaal/kpo-14-zendingen-bijhouden.md) |
| KPO-15 | Invoices: facturen en creditnota's met de PDF | flag `klantportaal` (false) | [kpo-15-facturen.md](functionaliteiten/portaal/kpo-15-facturen.md) |
| KPO-16 | Maintenance: Care-contract, uren, servicebeurten en rapporten | flag `klantportaal` (false) | [kpo-16-onderhoud-en-care.md](functionaliteiten/portaal/kpo-16-onderhoud-en-care.md) |
| KPO-17 | Voorkeuren: hoe vaak het Care-rapport komt en de nieuwsbrief | flag `klantportaal` (false); de nieuwsbrief niet op het scherm | [kpo-17-voorkeuren-care-rapport-en-nieuwsbrief.md](functionaliteiten/portaal/kpo-17-voorkeuren-care-rapport-en-nieuwsbrief.md) |
| KPO-18 | Security: de open beveiligingsupdates | flag `klantportaal` (false) | [kpo-18-security-beveiligingsupdates.md](functionaliteiten/portaal/kpo-18-security-beveiligingsupdates.md) |
| KPO-19 | System: apparaten per plek, tekening met stippen en modelfoto | flag `klantportaal` (false) | [kpo-19-system-apparaten-en-tekeningen.md](functionaliteiten/portaal/kpo-19-system-apparaten-en-tekeningen.md) |
| KPO-20 | Netwerktekening, switchpoorten en kabels | flag `klantportaal` (false) | [kpo-20-netwerktekening-switches-en-kabels.md](functionaliteiten/portaal/kpo-20-netwerktekening-switches-en-kabels.md) |
| KPO-21 | De kabellijst van een project importeren | flag `werk` (false) | [kpo-21-kabellijst-importeren.md](functionaliteiten/portaal/kpo-21-kabellijst-importeren.md) |
| KPO-22 | Documentation: documenten, links, rapporten en een document als webpagina | flag `klantportaal` (false) | [kpo-22-documentatie-en-document-als-webpagina.md](functionaliteiten/portaal/kpo-22-documentatie-en-document-als-webpagina.md) |
| KPO-23 | De volledige systeemdocumentatie als PDF | flag `klantportaal` (false) | [kpo-23-systeemdocumentatie-als-pdf.md](functionaliteiten/portaal/kpo-23-systeemdocumentatie-als-pdf.md) |
| KPO-24 | Logins voor de klant en het wachtwoord na de code | flag `klantportaal` (false) | [kpo-24-logins-en-wachtwoord-na-code.md](functionaliteiten/portaal/kpo-24-logins-en-wachtwoord-na-code.md) |
| KPO-25 | Menu, contact en het account in het portaal | flag `klantportaal` (false) | [kpo-25-menu-contact-en-account.md](functionaliteiten/portaal/kpo-25-menu-contact-en-account.md) |

**Beheer van de toegang en hulpmiddelen** (`functionaliteiten/beheer/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| KPO-26 | Wie mag erin: de lijst van klantaccounts | aan; zonder flag in de route | [kpo-26-wie-mag-erin-de-lijst.md](functionaliteiten/beheer/kpo-26-wie-mag-erin-de-lijst.md) |
| KPO-27 | Iemand toegang geven | aan; zonder flag in de route | [kpo-27-toegang-geven.md](functionaliteiten/beheer/kpo-27-toegang-geven.md) |
| KPO-28 | Toegang intrekken | aan; zonder flag in de route | [kpo-28-toegang-intrekken.md](functionaliteiten/beheer/kpo-28-toegang-intrekken.md) |
| KPO-29 | Een klantcontact overal afmelden | aan; zonder flag in de route | [kpo-29-overal-afmelden.md](functionaliteiten/beheer/kpo-29-overal-afmelden.md) |
| KPO-30 | Een eenmalige link maken (uitnodigen of herstellen) | aan; zonder flag in de route | [kpo-30-eenmalige-link-maken.md](functionaliteiten/beheer/kpo-30-eenmalige-link-maken.md) |
| KPO-31 | Uitnodigen per mail | aan; versturen achter flag `klantlogin.mail` (false) | [kpo-31-uitnodigen-per-mail.md](functionaliteiten/beheer/kpo-31-uitnodigen-per-mail.md) |
| KPO-32 | De login beheren op de opdrachtregel | aan (script) | [kpo-32-login-op-de-opdrachtregel.md](functionaliteiten/beheer/kpo-32-login-op-de-opdrachtregel.md) |
| KPO-33 | De democlant en de proefserver | aan (script) | [kpo-33-democlant-en-proefserver.md](functionaliteiten/beheer/kpo-33-democlant-en-proefserver.md) |

**De klantlogin** (`functionaliteiten/login/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| KPO-34 | Aanmelden met e-mail, wachtwoord en code | flag `klantportaal` (false) | [kpo-34-aanmelden.md](functionaliteiten/login/kpo-34-aanmelden.md) |
| KPO-35 | Het account instellen met de eenmalige link | flag `klantportaal` (false) | [kpo-35-account-instellen-met-de-link.md](functionaliteiten/login/kpo-35-account-instellen-met-de-link.md) |
| KPO-36 | Eerste keer of wachtwoord vergeten: een code per mail | flag `klantportaal` (false); mail achter `klantlogin.mail` (false) | [kpo-36-code-per-mail-eerste-keer-of-vergeten.md](functionaliteiten/login/kpo-36-code-per-mail-eerste-keer-of-vergeten.md) |
| KPO-37 | Een nieuw toestel zonder MFA: code per mail en bekend toestel | flag `klantportaal` (false); mail achter `klantlogin.mail` (false) | [kpo-37-nieuw-toestel-zonder-mfa.md](functionaliteiten/login/kpo-37-nieuw-toestel-zonder-mfa.md) |
| KPO-38 | MFA is verplicht: de wizard in vier stappen | flag `klantportaal` (false) | [kpo-38-mfa-verplicht-de-wizard.md](functionaliteiten/login/kpo-38-mfa-verplicht-de-wizard.md) |
| KPO-39 | Herstelcodes | flag `klantportaal` (false) | [kpo-39-herstelcodes.md](functionaliteiten/login/kpo-39-herstelcodes.md) |
| KPO-40 | Passkeys: aanmelden, toevoegen en weghalen | flag `klantportaal` (false) | [kpo-40-passkeys.md](functionaliteiten/login/kpo-40-passkeys.md) |
| KPO-41 | Sign-in settings en de aangemelde inlogpagina | flag `klantportaal` (false) | [kpo-41-sign-in-settings-en-aangemeld.md](functionaliteiten/login/kpo-41-sign-in-settings-en-aangemeld.md) |
| KPO-42 | De sessie van Mijn DZT en afmelden | aan op `mijn.`; afmelden ook met de flag uit | [kpo-42-sessie-en-afmelden.md](functionaliteiten/login/kpo-42-sessie-en-afmelden.md) |
| KPO-43 | De DZT-login als uitgever voor andere apps | flag `klantportaal` (false) | [kpo-43-dzt-login-voor-apps.md](functionaliteiten/login/kpo-43-dzt-login-voor-apps.md) |
| KPO-44 | De klantmail: drie vaste mails, plafond en schaduw | schaduw zolang flag `klantlogin.mail` (false) uit staat | [kpo-44-de-klantmail.md](functionaliteiten/login/kpo-44-de-klantmail.md) |
| KPO-45 | De SMTP-relay en het beheerscript | aan | [kpo-45-de-smtp-relay.md](functionaliteiten/login/kpo-45-de-smtp-relay.md) |

**De offerte als webpagina** (`functionaliteiten/webofferte/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| KPO-46 | Een webversie publiceren bij het concept van een offerte | aan; zonder flag | [kpo-46-webversie-publiceren.md](functionaliteiten/webofferte/kpo-46-webversie-publiceren.md) |
| KPO-47 | De upload in twee stappen | aan; zonder flag | [kpo-47-upload-in-twee-stappen.md](functionaliteiten/webofferte/kpo-47-upload-in-twee-stappen.md) |
| KPO-48 | De webpagina van een offerte serveren | aan; voor klant en team achter flag `klantportaal` (false) | [kpo-48-de-webpagina-serveren.md](functionaliteiten/webofferte/kpo-48-de-webpagina-serveren.md) |
| KPO-49 | Wie de webofferte ziet | aan; voor klant en team achter flag `klantportaal` (false) | [kpo-49-wie-ziet-de-webofferte.md](functionaliteiten/webofferte/kpo-49-wie-ziet-de-webofferte.md) |
| KPO-50 | Opmerkingen op de webpagina | aan; voor de klant achter flag `klantportaal` (false) | [kpo-50-opmerkingen-op-de-webpagina.md](functionaliteiten/webofferte/kpo-50-opmerkingen-op-de-webpagina.md) |
| KPO-51 | Keuzes indienen of de offerte accepteren | aan; voor de klant achter flag `klantportaal` (false) | [kpo-51-keuzes-indienen-of-accepteren.md](functionaliteiten/webofferte/kpo-51-keuzes-indienen-of-accepteren.md) |
| KPO-52 | Melding: één ticket per versie met elke opmerking en elk besluit | aan | [kpo-52-melding-een-ticket-per-versie.md](functionaliteiten/webofferte/kpo-52-melding-een-ticket-per-versie.md) |
| KPO-53 | Een antwoord van DZT onder een vraag van de klant | aan; zonder flag | [kpo-53-antwoord-van-dzt-onder-een-vraag.md](functionaliteiten/webofferte/kpo-53-antwoord-van-dzt-onder-een-vraag.md) |
| KPO-54 | Een meekijker per offerte aanwijzen | aan; zonder flag | [kpo-54-meekijker-per-offerte.md](functionaliteiten/webofferte/kpo-54-meekijker-per-offerte.md) |
| KPO-55 | Het webakkoord als bewijs bij Akkoord bevestigen | aan | [kpo-55-akkoord-bevestigen-in-sales.md](functionaliteiten/webofferte/kpo-55-akkoord-bevestigen-in-sales.md) |
| KPO-56 | Een persoonlijke link maken en intrekken | aan; zonder flag | [kpo-56-persoonlijke-link-maken-en-intrekken.md](functionaliteiten/webofferte/kpo-56-persoonlijke-link-maken-en-intrekken.md) |
| KPO-57 | Binnenkomen met een persoonlijke link | aan; zonder flag voor een gast | [kpo-57-binnenkomen-met-een-persoonlijke-link.md](functionaliteiten/webofferte/kpo-57-binnenkomen-met-een-persoonlijke-link.md) |
| KPO-58 | Een code per mail bij accepteren via een persoonlijke link | flag `offertelink.mail` (false) | [kpo-58-code-per-mail-bij-accepteren-via-link.md](functionaliteiten/webofferte/kpo-58-code-per-mail-bij-accepteren-via-link.md) |
| KPO-59 | Offline lezen van een geopende offerte | aan voor de rol klant | [kpo-59-offline-lezen.md](functionaliteiten/webofferte/kpo-59-offline-lezen.md) |
| KPO-60 | Het sjabloon van een webofferte, de demo en de proef van de upload | aan (script) | [kpo-60-sjabloon-demo-en-proef.md](functionaliteiten/webofferte/kpo-60-sjabloon-demo-en-proef.md) |

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Gegevens | [gegevens.md](gegevens.md) |
| Regels en harde grenzen | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Achtergrondtaken | [achtergrondtaken.md](achtergrondtaken.md) |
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

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven is op 21 december 2026 bijgewerkt naar de nieuwe toewijzing. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `scripts/klantmail.mjs` | `uitrol-en-bewaking` | 1 | 1 |
