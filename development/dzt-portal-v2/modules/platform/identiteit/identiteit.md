# Module: Identiteit

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent, in twee gangen: de eerste gang is afgebroken voor het hoofdbestand er was, de tweede gang heeft de bestanden tegen de code nagelopen en dit bestand geschreven), 20 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De module Identiteit stelt bij elke aanvraag vast wie het is en wat hij mag. Er zijn vier wegen naar een identiteit: de JWT van Cloudflare Access per adres, de eigen sessie na inloggen met Google (op `app.` en `uren.`), het lokale adres van de machine (dat geldt als de eigenaar) en de kop van het agent-account (`server.mjs:419-439`, `server.mjs:1485-1486`). Daarna volgen het account met de rechten van de rol, de sloten per adres en per rol en het tweede slot van het eigenaarsaccount (passkey, code-app of herstelcode, `eigenaarslot/slot.mjs`). De module heeft drie schermen: de inlogpagina (`login.html`), de ontgrendelpagina op `/slot` (`eigenaarslot/slot.html`) en het scherm Accounts in Command (`app.js`, `#instellingen/accounts`). Het grootste deel heeft geen scherm en loopt in de afhandeling van elk verzoek in `server.mjs`.

## Afbakening en bestanden

Erbij: het keuren van de Access-JWT; de Access-app per adres; lokaal als eigenaar; het agent-account als identiteit; inloggen en uitloggen met Google en de eigen sessie; de inlogpagina; de limiet per IP; van identiteit naar account met de eerste koppeling; `GET /api/ik` (de basisvelden); de pagina Geen toegang met `opslot.js`; rollen, rechten per rol, een module uit per persoon en de geldrechten van de eigenaar; accounts aanmaken, wijzigen, resetten en verwijderen met het scherm Accounts; de sloten per adres en per rol (het mechanisme); het tweede slot van de eigenaar.

Niet erbij (zie [koppelingen](koppelingen.md)): de inhoud van de lijsten per adres en per rol (bij de module van elke schil); de klantlogin op `mijn.` (module klantportaal); de tools van de koppeling op afstand en van de MCP-adressen (modules assistent-en-gesprek en uren-mcp); de mutatielaag, `csrf`, `STATISCH` en `GET /api/lijsten` (module server); `GET /api/audit` (niet als functionaliteit beschreven, zie [open vragen](open-vragen.md)); de vlagvelden in `GET /api/ik` (bij de modules van die onderdelen); het raamwerk van de achtergrondtaken (module achtergrond-en-ai); het script `scripts/eigenaar-slot.mjs` als bestand (module uitrol-en-bewaking, hier beschreven voor zover het `zetStand` en `herstel` aanroept).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `access.mjs` | De keuring van een RS256-JWT en het ophalen van de publieke sleutels (`keurAccessJwt`, `maakJwtCheck`, `maakAccessCheck`) | 93 |
| `google-login.mjs` | Inloggen met Google, de eigen sessie, uitloggen en `koekjes` | 112 |
| `login.html` | De inlogpagina met de knop Inloggen met Google | 38 |
| `opslot.js` | Het script van de pagina Geen toegang: wist de kopieën op het toestel | 44 |
| `eigenaarslot/slot.mjs` | Het tweede slot: de poort, de tien routes onder `/api/eigenaarslot/`, `zetStand` en `herstel` | 263 |
| `eigenaarslot/slot.html` | De ontgrendelpagina | 90 |
| `eigenaarslot/slot.js` | Het script van de ontgrendelpagina | 106 |
| `eigenaarslot/toets.mjs` | De toets van het tweede slot | 212 |
| `server.mjs` | `maakWie`, `gebruiker`, de sloten per adres en per rol, de routes onder `/auth/`, `/slot` en `/api/gebruikers`, `GET /api/ik`, de limiet per IP, de taak `opruimen` | 2411 (deel) |
| `hulp.mjs` | `mag`, `audit`, `MODULES`, `rechtenNa`, `modulesVan` | 87 (deel) |
| `achtergrond.mjs` | `ruimOp`: verlopen sessies verwijderen | 509 (deel) |
| `app.js` | Het scherm Accounts met het venster van een account; de knop Uitloggen | 10624 (deel) |
| `dzt-schil.js` | `dztOffline.opSlot`: laadt `/opslot.js` bij een 403 op `GET /api/ik` | 1428 (deel) |
| `scripts/eigenaar-slot.mjs` | Het commando voor de stand en het herstel van het tweede slot | 29 |
| `migraties/001-basis.sql` | De tabel `gebruiker` | 140 (deel) |
| `migraties/003-identiteit-en-rechten.sql` | `access_issuer`, `access_subject`, `rol_permissie` | 22 |
| `migraties/007-rechten-runtime-rol.sql` | De rol van de app mag `rol_permissie` niet wijzigen | 27 (deel) |
| `migraties/018-toegang-per-persoon.sql` | `gebruiker_uit` | 12 |
| `migraties/401-google-login.sql` | `gebruiker.google_subject`, `sessie` | 18 |
| `migraties/951-scherm.sql` | De rol en het account `agent` | 25 (deel) |
| `migraties/1014-rollen-team.sql` | De rol techlead | 12 |
| `migraties/1196-kantoorscherm.sql` | De rol kantoorscherm; de toegestane rollen op `gebruiker` | 6 |
| `migraties/1213-klant-login.sql` | `sessie.adres` | 28 (deel) |
| `migraties/1530-eigenaar-slot.sql` | De vier tabellen `eigenaar_*` en hun rechten in de database | 49 |
| `migraties/1560-techlead-rechten.sql` | De rechten van de rol techlead | 31 (deel) |
| `toets.mjs` | Het deel over identiteit, accounts, de Access-JWT en de Google-login | 3108 (deel) |

Routes, taken en schermen van deze module in gedeelde bestanden:

- `server.mjs`: de namen van de adressen en de lijsten per adres (`server.mjs:223-315`); `EIGENAAR`, `SLOT_PAD`, `SLOT_ADRESSEN`, `GELD_RECHT`, `LOKAAL`, `ROLLEN` (`server.mjs:316-324`); de lijsten per rol (`server.mjs:325-366`); het agent-account (`server.mjs:367-393`); `magRolGeven` en `accountVoor` (`server.mjs:395-407`); `maakWie` (`server.mjs:410-440`); `maakEigenaarSlot` en `gebruiker` (`server.mjs:479-525`); `GET /api/ik` (`server.mjs:654-680`); de vijf routes onder `/api/gebruikers` (`server.mjs:751-829`); `LOGIN_MELDING`, `bezoekerIp` en `binnenLimiet` (`server.mjs:1250-1273`); de sloten en de identiteit in de afhandeling van een verzoek (`server.mjs:1293-1348`, `server.mjs:1399-1421`, `server.mjs:1485-1595`); de inrichting bij de start (`server.mjs:1739`, `server.mjs:1752`, `server.mjs:1767`); de taak `opruimen` (`server.mjs:2208`).
- `app.js`: de knop Uitloggen en `uitloggen` (`app.js:303-321`); het scherm Accounts (`app.js:2851-2875`) en `accountVenster` (`app.js:2926-2962`); het menu (`app.js:574`, `app.js:3127`).
- `dzt-schil.js`: `opSlot` (`dzt-schil.js:357-360`, `dzt-schil.js:463`).
- `werk/scherm.js`: alleen de aanroep van `GET /api/ik` (`werk/scherm.js:102`); geen eigen deel van deze module.

Gelezen, helemaal: `access.mjs`, `google-login.mjs`, `login.html`, `opslot.js`, `eigenaarslot/slot.mjs`, `eigenaarslot/slot.js`, `migraties/1530-eigenaar-slot.sql`.

Gelezen, deels: `server.mjs` (de regels hierboven); `eigenaarslot/slot.html` (44-87); `eigenaarslot/toets.mjs` (de koppen van de blokken en de regels 136-150 en 182-183); `toets.mjs` (de koppen van de blokken die in [toetsen](toetsen.md) staan); `hulp.mjs` (11, 18, 40-61); `achtergrond.mjs` (270-276); `app.js` (de regels hierboven en 197, 5113); `dzt-schil.js` (357-360, 463); `scripts/eigenaar-slot.mjs`; de migraties 001, 003, 007, 018, 401, 951, 1014, 1139, 1160, 1189, 1196, 1213 en 1560 op de regels over rollen, rechten en sessies; `CLAUDE.md` (de regels die in [herkomst](herkomst.md) en [verschillen](verschillen-documentatie-en-code.md) staan); `docs/onderzoek-eigen-login.md`, `docs/FRONTEND_BACKEND_CONTRACT.md` (163-176), `docs/overdracht/2026-12-18-eigenaarslot.md`.

Niet gelezen: `klantportaal/login.mjs` en `klantportaal/webauthn.mjs` (de keuring van code-app, herstelcode en passkey; module klantportaal); `fit/routes.mjs` (`isFitEigenaar`); `werk/projectdoc.mjs` (de kluis); `mcp-http.mjs`; `migraties/terug/1530-eigenaar-slot.sql`; de toetsen van andere modules die de sloten gebruiken; de plannen waar de code naar verwijst (die staan buiten de repo).

## Wie mag wat

De rij rol per recht komt uit de migraties. Welke rechten een rol in productie heeft, is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| Iedereen zonder aanmelding | De inlogpagina, `GET /auth/google`, `GET /auth/google/terug`, `/opslot.js`, de stijl, de schil, het logo en de lettertypen | `server.mjs:1320-1326`, `server.mjs:1406-1421`, `server.mjs:1494-1495` |
| Iedereen met een actief account | `GET /api/ik`; `POST /auth/uit` met een eigen sessie | `server.mjs:654`, `server.mjs:1408-1411`, `server.mjs:518` |
| `beheer.accounts` (admin, techlead) | Accounts aanmaken, wijzigen, uitzetten, resetten en verwijderen; per persoon een module uit; de lijst accounts met de modules van de rol | `server.mjs:752`, `server.mjs:761`, `server.mjs:790`, `server.mjs:801`, `server.mjs:811`, `server.mjs:533-544`; rollen: `migraties/003-identiteit-en-rechten.sql:21`, `migraties/1560-techlead-rechten.sql:9` |
| De eigenaar (e-mailadres gelijk aan `EIGENAAR`, namen niet overgenomen) | De rol admin of techlead geven; het eigen account en het agent-account wijzigen; de geldrechten houden; op `portal.` wat niet in de lijst voor iedereen staat | `server.mjs:316`, `server.mjs:397-398`, `server.mjs:404-405`, `server.mjs:524`, `server.mjs:1550` |
| Het eigenaarsaccount via Access of de Google-login | De ontgrendelpagina en de routes onder `/api/eigenaarslot/`; ieder ander, lokaal, het agent-account en het adres `mijn.` krijgen 404 | `server.mjs:1516-1517` |
| Het eigenaarsaccount zonder ontgrendeling bij de stand `aan` | Het beperkte account: een ander e-mailadres en geen rechten die op `SLOT_RECHT` passen; op `portal.`, `app.` en `sales.` alleen de lijst voor iedereen | `eigenaarslot/slot.mjs:32-33`, `eigenaarslot/slot.mjs:43`, `server.mjs:1530-1540` |
| Lokaal (de machine zelf, zonder Cloudflare-koppen) | Geldt als het account van de eigenaar, zonder inloggen en zonder tweede slot | `server.mjs:426`, `server.mjs:516`, `eigenaarslot/slot.mjs:111` |
| Het agent-account (rol `agent`) | Alleen de routes in `AGENT_ROUTES`, met de rechten `cc.eigenaar` en `mail.gebruiken`, namens de eigenaar | `server.mjs:377`, `server.mjs:393`, `server.mjs:495`, `server.mjs:1542` |
| De rol stagiair op `app.` | Alleen de routes in `STAGIAIR_ROUTES` en de paden van Learning | `server.mjs:337`, `server.mjs:1589` |
| De rollen partner, marketing, klant en kantoorscherm | Op elk adres alleen de lijst van de eigen rol | `server.mjs:341-366`, `server.mjs:1554-1576` |
| Iedereen op `learning.`, `uren.`, `service.`, `projecten.`, `sales.`, `mijn.` en de MCP-adressen | Alleen de paden van dat adres; de rest is 404 | `server.mjs:1294-1295`, `server.mjs:1333-1348` |
| Iedereen op `portal.` | De lijst `portaalMag`; met `offerte.lezen` of `deal.lezen` ook de leesroutes in `PORTAAL_LEES_ROUTES` | `server.mjs:314-315`, `server.mjs:1404`, `server.mjs:1550-1552` |
| Een account met een module uit | Alle rechten met de voorvoegsels van die module vallen weg | `hulp.mjs:44-59`, `server.mjs:520-524` |
| Elk account behalve dat van de eigenaar | Geen rechten die met `geld.`, `bank.`, `factuur.` of `tarief.` beginnen | `server.mjs:322`, `server.mjs:524` |
| Wie het commando op de machine draait | De stand van het tweede slot zetten en het herstel doen | `eigenaarslot/slot.mjs:251-263`, `migraties/1530-eigenaar-slot.sql:44-48` |

## Functionaliteiten

Eén bestand per functionaliteit, in `functionaliteiten/`. De module heeft 40 functionaliteiten, in vier groepen:

- `functionaliteiten/inloggen/`: IDT-01 tot en met IDT-14, de identiteit, de sessie en het account.
- `functionaliteiten/rollen-en-rechten/`: IDT-15 tot en met IDT-23, rollen, rechten en het beheer van accounts.
- `functionaliteiten/sloten-per-adres-en-rol/`: IDT-24 tot en met IDT-27, wat op welk adres en voor welke rol bestaat.
- `functionaliteiten/eigenaarslot/`: IDT-28 tot en met IDT-40, het tweede slot van de eigenaar.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| IDT-01 | Een Access-JWT keuren | aan | [idt-01-een-access-jwt-keuren.md](functionaliteiten/inloggen/idt-01-een-access-jwt-keuren.md) |
| IDT-02 | Per adres een eigen Access-app | aan; zonder `aud` 503 | [idt-02-per-adres-een-eigen-access-app.md](functionaliteiten/inloggen/idt-02-per-adres-een-eigen-access-app.md) |
| IDT-03 | Lokaal is de eigenaar | aan | [idt-03-lokaal-is-de-eigenaar.md](functionaliteiten/inloggen/idt-03-lokaal-is-de-eigenaar.md) |
| IDT-04 | Het agent-account | aan; het account begint inactief | [idt-04-het-agent-account.md](functionaliteiten/inloggen/idt-04-het-agent-account.md) |
| IDT-05 | Inloggen met Google | aan op `app.` en `uren.` en lokaal | [idt-05-inloggen-met-google.md](functionaliteiten/inloggen/idt-05-inloggen-met-google.md) |
| IDT-06 | De eigen sessie | aan op `app.` en `uren.` en lokaal | [idt-06-de-eigen-sessie.md](functionaliteiten/inloggen/idt-06-de-eigen-sessie.md) |
| IDT-07 | Uitloggen op dit toestel | aan | [idt-07-uitloggen-op-dit-toestel.md](functionaliteiten/inloggen/idt-07-uitloggen-op-dit-toestel.md) |
| IDT-08 | De inlogpagina | aan op `app.` en `uren.` en lokaal | [idt-08-de-inlogpagina.md](functionaliteiten/inloggen/idt-08-de-inlogpagina.md) |
| IDT-09 | Limiet op pogingen per IP | aan | [idt-09-limiet-op-pogingen-per-ip.md](functionaliteiten/inloggen/idt-09-limiet-op-pogingen-per-ip.md) |
| IDT-10 | Van identiteit naar account | aan | [idt-10-van-identiteit-naar-account.md](functionaliteiten/inloggen/idt-10-van-identiteit-naar-account.md) |
| IDT-11 | Wie ben ik | aan | [idt-11-wie-ben-ik.md](functionaliteiten/inloggen/idt-11-wie-ben-ik.md) |
| IDT-12 | Geen actief account: Geen toegang en opruimen op het toestel | aan | [idt-12-geen-actief-account-geen-toegang.md](functionaliteiten/inloggen/idt-12-geen-actief-account-geen-toegang.md) |
| IDT-13 | Verlopen sessies opruimen | aan | [idt-13-verlopen-sessies-opruimen.md](functionaliteiten/inloggen/idt-13-verlopen-sessies-opruimen.md) |
| IDT-14 | Access-bevestiging naast de sessie voor gevoelige routes | aan | [idt-14-access-bevestiging-naast-de-sessie.md](functionaliteiten/inloggen/idt-14-access-bevestiging-naast-de-sessie.md) |
| IDT-15 | Rechten per rol | aan | [idt-15-rechten-per-rol.md](functionaliteiten/rollen-en-rechten/idt-15-rechten-per-rol.md) |
| IDT-16 | Toegang per persoon: een module uit | aan | [idt-16-toegang-per-persoon-een-module-uit.md](functionaliteiten/rollen-en-rechten/idt-16-toegang-per-persoon-een-module-uit.md) |
| IDT-17 | Geldrechten alleen bij het account van de eigenaar | aan | [idt-17-geldrechten-alleen-bij-de-eigenaar.md](functionaliteiten/rollen-en-rechten/idt-17-geldrechten-alleen-bij-de-eigenaar.md) |
| IDT-18 | Een account aanmaken | aan | [idt-18-een-account-aanmaken.md](functionaliteiten/rollen-en-rechten/idt-18-een-account-aanmaken.md) |
| IDT-19 | Een account wijzigen of uitzetten | aan | [idt-19-een-account-wijzigen.md](functionaliteiten/rollen-en-rechten/idt-19-een-account-wijzigen.md) |
| IDT-20 | De koppeling resetten en overal uitloggen | aan | [idt-20-koppeling-resetten-en-overal-uitloggen.md](functionaliteiten/rollen-en-rechten/idt-20-koppeling-resetten-en-overal-uitloggen.md) |
| IDT-21 | Een account verwijderen | aan | [idt-21-een-account-verwijderen.md](functionaliteiten/rollen-en-rechten/idt-21-een-account-verwijderen.md) |
| IDT-22 | Bescherming van het eigenaarsaccount, het agent-account en de hoge rollen | aan | [idt-22-bescherming-van-eigenaar-agent-en-hoge-rollen.md](functionaliteiten/rollen-en-rechten/idt-22-bescherming-van-eigenaar-agent-en-hoge-rollen.md) |
| IDT-23 | Het scherm Accounts | aan in Command | [idt-23-het-scherm-accounts.md](functionaliteiten/rollen-en-rechten/idt-23-het-scherm-accounts.md) |
| IDT-24 | Slot per adres: op elk adres bestaat alleen zijn eigen deel | aan | [idt-24-slot-per-adres.md](functionaliteiten/sloten-per-adres-en-rol/idt-24-slot-per-adres.md) |
| IDT-25 | Het portaal: de lijst voor iedereen en de lijst voor de eigenaar | aan | [idt-25-het-portaal-twee-sloten.md](functionaliteiten/sloten-per-adres-en-rol/idt-25-het-portaal-twee-sloten.md) |
| IDT-26 | Slot voor de rol stagiair op app. | aan | [idt-26-slot-voor-de-rol-stagiair.md](functionaliteiten/sloten-per-adres-en-rol/idt-26-slot-voor-de-rol-stagiair.md) |
| IDT-27 | Slot voor de rollen partner, marketing, klant en kantoorscherm | aan | [idt-27-slot-voor-partner-marketing-klant-kantoorscherm.md](functionaliteiten/sloten-per-adres-en-rol/idt-27-slot-voor-partner-marketing-klant-kantoorscherm.md) |
| IDT-28 | De poort: zonder ontgrendeling is het eigenaarsaccount een gewone medewerker | schaduw (`eigenaar_slot.stand` begint op `schaduw`) | [idt-28-de-poort-van-het-tweede-slot.md](functionaliteiten/eigenaarslot/idt-28-de-poort-van-het-tweede-slot.md) |
| IDT-29 | De ontgrendelpagina | aan in elke stand van het slot | [idt-29-de-ontgrendelpagina.md](functionaliteiten/eigenaarslot/idt-29-de-ontgrendelpagina.md) |
| IDT-30 | De status van het slot lezen | aan in elke stand van het slot | [idt-30-de-status-van-het-slot-lezen.md](functionaliteiten/eigenaarslot/idt-30-de-status-van-het-slot-lezen.md) |
| IDT-31 | Een code-app instellen | aan in elke stand van het slot | [idt-31-een-code-app-instellen.md](functionaliteiten/eigenaarslot/idt-31-een-code-app-instellen.md) |
| IDT-32 | Een passkey toevoegen | aan in elke stand van het slot | [idt-32-een-passkey-toevoegen.md](functionaliteiten/eigenaarslot/idt-32-een-passkey-toevoegen.md) |
| IDT-33 | Ontgrendelen met een passkey | aan in elke stand van het slot | [idt-33-ontgrendelen-met-een-passkey.md](functionaliteiten/eigenaarslot/idt-33-ontgrendelen-met-een-passkey.md) |
| IDT-34 | Ontgrendelen met de code-app | aan in elke stand van het slot | [idt-34-ontgrendelen-met-de-code-app.md](functionaliteiten/eigenaarslot/idt-34-ontgrendelen-met-de-code-app.md) |
| IDT-35 | Ontgrendelen met een herstelcode | aan in elke stand van het slot | [idt-35-ontgrendelen-met-een-herstelcode.md](functionaliteiten/eigenaarslot/idt-35-ontgrendelen-met-een-herstelcode.md) |
| IDT-36 | Blokkade na foute pogingen | aan in elke stand van het slot | [idt-36-blokkade-na-foute-pogingen.md](functionaliteiten/eigenaarslot/idt-36-blokkade-na-foute-pogingen.md) |
| IDT-37 | Vergrendel nu | aan in elke stand van het slot | [idt-37-vergrendel-nu.md](functionaliteiten/eigenaarslot/idt-37-vergrendel-nu.md) |
| IDT-38 | Nieuwe herstelcodes maken | aan in elke stand van het slot | [idt-38-nieuwe-herstelcodes.md](functionaliteiten/eigenaarslot/idt-38-nieuwe-herstelcodes.md) |
| IDT-39 | Een passkey weghalen | aan in elke stand van het slot | [idt-39-een-passkey-weghalen.md](functionaliteiten/eigenaarslot/idt-39-een-passkey-weghalen.md) |
| IDT-40 | De stand zetten en herstel op de pc | aan als commando; geen route | [idt-40-de-stand-zetten-en-herstel-op-de-pc.md](functionaliteiten/eigenaarslot/idt-40-de-stand-zetten-en-herstel-op-de-pc.md) |

Routes per functionaliteit: `GET /auth/google` en `GET /auth/google/terug` (IDT-05), `POST /auth/uit` (IDT-07), `GET /api/ik` (IDT-11), `GET /opslot.js` (IDT-12), `POST /api/gebruikers` (IDT-18), `PUT /api/gebruikers/:id` (IDT-19), `POST /api/gebruikers/:id/toegang` (IDT-16), `POST /api/gebruikers/:id/ontkoppel` (IDT-20), `DELETE /api/gebruikers/:id` (IDT-21), `GET /slot` en `GET /eigenaarslot.js` (IDT-29), `GET /api/eigenaarslot/status` (IDT-30), `POST /api/eigenaarslot/codeapp/start` en `codeapp/bevestig` (IDT-31), `POST /api/eigenaarslot/passkey/opties` en `passkey/nieuw` (IDT-32), `POST /api/eigenaarslot/ontgrendel/opties` (IDT-33), `POST /api/eigenaarslot/ontgrendel` (IDT-33, IDT-34, IDT-35 en IDT-36, elk een tak), `POST /api/eigenaarslot/vergrendel` (IDT-37), `POST /api/eigenaarslot/herstelcodes` (IDT-38), `POST /api/eigenaarslot/passkey/weg` (IDT-39). De eigen bronbestanden van de module bevatten alleen de tien routes onder `/api/eigenaarslot/` (`eigenaarslot/slot.mjs:118-238`); de andere staan in `server.mjs`.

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

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven toont nog de toewijzing van het moment van schrijven. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `scripts/eigenaar-slot.mjs` | `uitrol-en-bewaking` | 1 | 1 |
