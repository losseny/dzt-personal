# Module: Gedeeld uit WhatsApp

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De eigenaar deelt een bericht (bijvoorbeeld uit WhatsApp) naar het portaal: vanaf de iPhone met een opdracht die met een eigen toestelsleutel `POST /api/deel` aanroept, of vanaf Android via het deelmenu dat de Werk-app opent (`share_target`). Een achtergrondtaak (`deel`, soort AI) laat het model er een ticketvoorstel van maken: titel, klant uit de lijst van actieve klanten, omschrijving, prioriteit en waarom. De eigenaar ziet de berichten in Werk op het scherm `#gedeeld` (titel "Gedeeld uit WhatsApp") en met een kaartje bovenaan Mijn werk; hij past het voorstel aan en maakt het ticket met Maak ticket, of legt het weg. Er is geen koppeling met WhatsApp zelf: alleen wat gedeeld wordt, komt binnen (`migraties/1152-deel.sql:3`, `deel/kern.mjs:1-3`, `deel/routes.mjs:1-14`).

## Afbakening en bestanden

Erbij: de ontvangst van een gedeeld bericht (iPhone en Android, ook vanuit de wachtrij van Werk), de keuring van de tekst, de ronde met het voorstel, de lijst en het scherm, Maak ticket, Weg, Opnieuw, de toestelsleutels en het script dat ze beheert.

Niet erbij (zie [koppelingen](koppelingen.md)): het maken van een ticket zelf (`maakTicket`, module `service`), de schakelaars `werk` en `werk.schrijver`, de wachtrij en de opbouw van de Werk-app (module `werk-scherm`), het register van achtergrondtaken en het wekken (`achtergrond.mjs`), de aanroep van het model (`vraagClaudeStroom`, Kantoor), de hostsloten en de identiteit in `server.mjs`.

| Bestand | Rol | Aantal regels |
|---|---|---|
| `deel/kern.mjs` | Pure kern: de tekst uit het lichaam (`tekstUit`), de prompt (`deelPrompt`), de keuring van het voorstel (`keurVoorstel`) | 63 |
| `deel/routes.mjs` | De ontvangst met toestelsleutel en rem (`maakDeel`), de herstart (`deelHerstart`), de ronde (`deelRonde`) en de vijf routes voor de eigenaar (`maakDeelRoutes`) | 141 |
| `deel/toets.mjs` | Moduletoets | 204 |
| `migraties/1152-deel.sql` | De tabellen `deel_toestel` en `deelbericht`, bron `deel` op `werkitem`, rechten van de runtime | 31 |
| `scripts/deel.mjs` | Toestelsleutels maken, intrekken en de stand tonen (ingedeeld bij `uitrol-en-bewaking`, zie hieronder) | 31 |
| `server.mjs` | Import, de route `POST /api/deel` vóór de identiteit, het samenvoegen van de routes, de taak `deel` en de herstart | 2411 (deel) |
| `werk/scherm.js` | Het scherm `#gedeeld`, het kaartje bij Mijn werk, de ontvangst van het Android-deelmenu | 5067 (deel) |
| `werk/offline.js` | De soort `gedeeld` in de wachtrij van Werk | 448 (deel) |
| `werk/werk.webmanifest` | `share_target` voor het deelmenu | 21 |
| `docs/deel-iphone.md` | Handleiding voor de opdracht op de iPhone, Cloudflare en de sleutel | 102 |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:204` (import), `server.mjs:1063-1064` (routes), `server.mjs:1089` (`maakDeel`), `server.mjs:1459-1464` (`POST /api/deel`), `server.mjs:1597-1602` (het manifest van Werk per adres), `server.mjs:2305-2311` (herstart en taak); `werk/scherm.js:923-995` (scherm en kaartje), `werk/scherm.js:415`, `werk/scherm.js:421` (het kaartje in Mijn werk), `werk/scherm.js:4970-4983` (Android), `werk/scherm.js:4995`, `werk/scherm.js:4998`, `werk/scherm.js:5006`, `werk/scherm.js:5022-5023` (router), `werk/scherm.js:5044-5047`, `werk/scherm.js:5054` (aanroep bij de start); `werk/offline.js:34`, `werk/offline.js:308`; `achtergrond.mjs:40` (soort `ai`).

Gelezen, helemaal: `deel/kern.mjs`, `deel/routes.mjs`, `migraties/1152-deel.sql`, `scripts/deel.mjs`, `docs/deel-iphone.md`, `werk/werk.webmanifest`.

Gelezen, deels: `deel/toets.mjs` (de kopregels van de blokken en de meldingen bij de beweringen); `server.mjs` (204, 250, 270-280, 316, 1055-1095, 1119-1124, 1325-1352, 1404, 1450-1475, 1595-1626, 2295-2315); `werk/scherm.js` (150-156, 410-421, 915-995, 4949, 4960-5056); `werk/offline.js` (20-60, 280-315); `werk/routes.mjs` (12, 36, 94-111); `werk/spiegel.mjs` (16-24); `achtergrond.mjs` (38-45, 245-262); `hulp.mjs` (9-11, 18-20, 33); `locatie/kern.mjs:58`; `kantoor/werkwoord.mjs` (242-246); `package.json` (18, 149-150); `CLAUDE.md` (1040-1052); `werk/toets-offline.mjs` en `werk/toets.mjs` (de regels die op `gedeeld` of `share_target` zoeken oplevert).

Niet gelezen: `kantoor/motor.mjs` (`vraagClaudeStroom`), `werk/kern.mjs` (`TEAM`), `werk/sw.js`, `dzt-schil.js`, `app.js` (geen verwijzing naar deze module gevonden met zoeken op `gedeeld` en `/api/deel`), de migratie van de schakelaars `werk` en `werk.schrijver`.

`scripts/deel.mjs` staat volgens [indeling.md](../../../aanpak/indeling.md) bij `uitrol-en-bewaking` (`scripts/`). Het script beheert alleen de toestelsleutels van deze module; het staat daarom ook hier als DEL-11.

## Wie mag wat

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| De eigenaar (e-mail gelijk aan `EIGENAAR`, recht `cc.eigenaar`, geen agent) | Alle vijf routes onder `/api/gedeeld`: lijst, nieuw bericht, Maak ticket, Weg, Opnieuw | `deel/routes.mjs:81`, `server.mjs:1064`; `EIGENAAR` op `server.mjs:316` (adres niet overgenomen) |
| Iedereen anders, ook de agent | Niets: de routes geven 404 `onbekend`, hetzelfde als een route die niet bestaat | `deel/routes.mjs:80-81`, `deel/toets.mjs:110-113`, `deel/toets.mjs:184-185` |
| Een toestel met een actieve sleutel in `deel_toestel` (kop `X-DZT-Toestel`) | Alleen een bericht neerleggen met `POST /api/deel`; geen identiteit, geen andere route | `deel/routes.mjs:5-7`, `deel/routes.mjs:29-37`, `server.mjs:1461-1463` |
| `werk.gebruiken` (in het scherm `alles`) | Ziet in Werk de route `#gedeeld` en vraagt het kaartje op; zonder eigenaarschap geeft de server 404 en toont het scherm "Dit bestaat niet (meer), of het is niet voor jou." | `werk/scherm.js:930`, `werk/scherm.js:4995`, `werk/scherm.js:5022-5023`, `werk/scherm.js:5031` |
| Databaserol `dzt_uren` (de runtime) | Op `deelbericht` alleen lezen, toevoegen en wijzigen; op `deel_toestel` geen schrijven | `migraties/1152-deel.sql:26-31`, `deel/toets.mjs:51-52` |
| Databaserol eigenaar (het script) | Sleutels maken en intrekken | `scripts/deel.mjs:1`, `scripts/deel.mjs:16` |

## Functionaliteiten

Eén bestand per functionaliteit, in `functionaliteiten/`.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| DEL-01 | Een bericht delen vanaf de iPhone (opdracht Naar DZT) | aan | [del-01-een-bericht-delen-vanaf-de-iphone.md](functionaliteiten/del-01-een-bericht-delen-vanaf-de-iphone.md) |
| DEL-02 | Een bericht delen vanaf Android via de Werk-app | aan | [del-02-een-bericht-delen-vanaf-android.md](functionaliteiten/del-02-een-bericht-delen-vanaf-android.md) |
| DEL-03 | Delen zonder verbinding: de wachtrij van Werk | aan | [del-03-delen-zonder-verbinding.md](functionaliteiten/del-03-delen-zonder-verbinding.md) |
| DEL-04 | Het model maakt een ticketvoorstel (de ronde `deel`) | aan | [del-04-het-model-maakt-een-ticketvoorstel.md](functionaliteiten/del-04-het-model-maakt-een-ticketvoorstel.md) |
| DEL-05 | Herstel na een herstart | aan | [del-05-herstel-na-een-herstart.md](functionaliteiten/del-05-herstel-na-een-herstart.md) |
| DEL-06 | De lijst Gedeeld uit WhatsApp | aan | [del-06-de-lijst-gedeeld-uit-whatsapp.md](functionaliteiten/del-06-de-lijst-gedeeld-uit-whatsapp.md) |
| DEL-07 | Het kaartje bovenaan Mijn werk | aan | [del-07-het-kaartje-bovenaan-mijn-werk.md](functionaliteiten/del-07-het-kaartje-bovenaan-mijn-werk.md) |
| DEL-08 | Maak ticket | aan; alleen als de schakelaars `werk` en `werk.schrijver` aan staan | [del-08-maak-ticket.md](functionaliteiten/del-08-maak-ticket.md) |
| DEL-09 | Een bericht wegleggen | aan | [del-09-een-bericht-wegleggen.md](functionaliteiten/del-09-een-bericht-wegleggen.md) |
| DEL-10 | Opnieuw laten voorstellen | aan | [del-10-opnieuw-laten-voorstellen.md](functionaliteiten/del-10-opnieuw-laten-voorstellen.md) |
| DEL-11 | Toestelsleutels maken, intrekken en de stand tonen | aan (script op de server) | [del-11-toestelsleutels-beheren.md](functionaliteiten/del-11-toestelsleutels-beheren.md) |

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

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven toont nog de toewijzing van het moment van schrijven. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `scripts/deel.mjs` | `uitrol-en-bewaking` | 1 | 1 |
