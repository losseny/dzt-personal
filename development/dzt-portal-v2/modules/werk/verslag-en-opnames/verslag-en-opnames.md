# Module: Verslag en opnames

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de
hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

Vier stromen die gesproken of opgenomen tekst in het portaal brengen, alle vier zonder eigen scherm. De Wispr-lezer haalt elk kwartier
de afgeronde meetings van de eigenaar uit Wispr Flow en zet ze als klantnotitie neer (`wispr/lezer.mjs`). Daarna maakt de verslagronde
van zo'n meeting een verslag in huisstijl op de klantkaart, de actiepunten als projecttaak en een recap-mail als voorstel in DZT Mail
(`verslag/verslag.mjs`). Stemnotities komen als tekst van een laptopapp met een eigen sneltoets binnen en worden na maskeren en een
modeloordeel een gewone notitie bij de juiste klant, of privé en te beoordelen (`stemnotitie/`). De idee-recorder neemt een opname van
een iPhone-opdracht aan, schrijft die op de server uit met Whisper, laat een model er een notitie van maken en zet beide in Google
Drive (`idee/`). De enige plekken in Command zijn het menu-item Wispr koppelen (`app.js:575`) en de kaart van een ingesproken notitie in
het scherm Notities (`app.js:2099-2122`).

## Afbakening en bestanden

Erbij: de Wispr-koppeling en de Wispr-ronde; de verslagronde en het eenmalige script voor de webversie; de laptopapp, de routes, de
ronde, de beoordeling en het opruimen van stemnotities; de route, de ronde, het uitschrijven en het uitwerken van de idee-recorder.

Niet erbij (zie [koppelingen](koppelingen.md)): de notitiemodule zelf en het klantdossier dat een notitie leest (module `notities`);
de klantkaart en het tonen of bewerken van een verslag als webpagina (module `klanten`, `klantportaal`); DZT Mail en het concept
(modules `mail-weging-en-concepten` en `mail-kern`); projecttaken en de projectmeetings (module `projecten`); de Google-agenda (`agenda.mjs`); Google Drive (`drive.mjs`);
de geheimen (`geheimen.mjs`); de achtergrondtaken zelf (`achtergrond.mjs`); de beheerscripts in `scripts/` (module
`uitrol-en-bewaking`, zie hieronder).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `wispr/lezer.mjs` | Koppeling met Wispr (MCP over HTTP met OAuth), de ronde die meetings als notitie neerzet, de twee login-routes | 180 |
| `wispr/toets.mjs` | Moduletoets van de Wispr-lezer | 130 |
| `verslag/verslag.mjs` | Van Wispr-meeting naar verslag, taken en recap-voorstel; de verslagronde | 251 |
| `verslag/webversie.mjs` | Eenmalig script: oude verslagen krijgen alsnog hun HTML | 33 |
| `verslag/toets.mjs` | Moduletoets van het verslag | 186 |
| `stemnotitie/kern.mjs` | Maskeren, kandidaten, prompt, keuring en besluit (puur) | 128 |
| `stemnotitie/routes.mjs` | Toestelsleutel, ontvangen, status, de ronde, opruimen en de beoordelingsroute | 188 |
| `stemnotitie/laptop/dzt_stem.py` | De laptopapp (Python): sneltoets, opnemen, uitschrijven, wachtrij, melding | 254 |
| `stemnotitie/laptop/LEESMIJ.md` | Handleiding van de laptopapp | 61 |
| `stemnotitie/laptop/test_dzt_stem.py` | Toets van de laptopapp | 106 |
| `stemnotitie/fase0-bewijs.md` | Bewijs per acceptatiecriterium (29 oktober 2026) | 20 |
| `stemnotitie/regressie.json` | Vaste regressieset met verzonnen klanten | 48 |
| `stemnotitie/toets.mjs` | Moduletoets van de stemnotities | 228 |
| `idee/kern.mjs` | Audio lezen, knippen, prompt, keuring, Doc-HTML (puur) | 165 |
| `idee/routes.mjs` | Toestelsleutel, ontvangen, de ronde naar Drive | 105 |
| `idee/spraak.mjs` | Uitschrijven met Whisper via sherpa-onnx in een eigen proces | 59 |
| `idee/toets.mjs` | Moduletoets van de idee-recorder | 228 |
| `server.mjs` | Imports, het aanmaken, de routes vóór de identiteit, de registratie van de routes, de vijf achtergrondtaken | 2411 (deel) |
| `app.js` | Het menu-item Wispr koppelen, de kaart van een ingesproken notitie | 10624 (deel) |
| `notities.mjs` | Leest de stand van de stemnotitie en de geheimen bij een notitie | 330 (deel) |
| `achtergrond.mjs` | De soort van de taken in `SOORT` | 509 (deel) |
| `scripts/idee.mjs` | Sleutels, stand, opnieuw en proef van de idee-recorder (ingedeeld bij `uitrol-en-bewaking`) | 54 |
| `scripts/stemnotitie.mjs` | Sleutels en stand van de stemnotities (ingedeeld bij `uitrol-en-bewaking`) | 35 |
| `migraties/971-idee.sql` | `idee_toestel`, `idee_opname` | 25 |
| `migraties/1040-stemnotitie.sql` | `stem_toestel`, `stem_notitie` | 39 |
| `migraties/1050-wispr.sql` | `wispr_meeting`, vlag `wispr` | 13 |
| `migraties/1056-verslag.sql` | Kolommen van het verslag op `wispr_meeting`, bron `verslag` op `klant_document`, `projectstap.dossier_item_id`, vlag `verslag` | 27 |
| `migraties/1246-klant-document-html.sql` | `klant_document.html` | 4 |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:197-211` (imports), `server.mjs:958` (`maakStemRoutes`),
`server.mjs:996` (`maakWisprRoutes`), `server.mjs:1088-1100` (`maakIdee`, `stemNu`, `maakStemnotitie`), `server.mjs:1453-1472`
(`POST /api/idee`, `POST /api/stemnotitie`, `GET /api/stemnotitie/:uuid` vóór de identiteit), `server.mjs:1685` (`stemNu` naar buiten),
`server.mjs:1758` (`maakWispr`), `server.mjs:1768` (`stemModel`), `server.mjs:2274-2285` (`wispr`), `server.mjs:2290-2292` (`idee`),
`server.mjs:2314-2315` (`stemnotitie`, `stemnotitie-opruimen`), `server.mjs:2335-2343` (`verslag`); `app.js:534`, `app.js:575`,
`app.js:2095-2122`, `app.js:2268`; `notities.mjs:46-47`, `notities.mjs:121-123`; `achtergrond.mjs:40`, `achtergrond.mjs:46`.

Gelezen, helemaal: `wispr/lezer.mjs`, `verslag/verslag.mjs`, `verslag/webversie.mjs`, `stemnotitie/kern.mjs`, `stemnotitie/routes.mjs`,
`stemnotitie/fase0-bewijs.md`, `stemnotitie/laptop/LEESMIJ.md`, `stemnotitie/laptop/dzt_stem.py`, `idee/kern.mjs`, `idee/routes.mjs`,
`idee/spraak.mjs`, `scripts/idee.mjs`, `scripts/stemnotitie.mjs`, de vijf migraties hierboven, `docs/idee-iphone.md`.

Gelezen, deels: `server.mjs` (197-211, 955-960, 994-997, 1080-1105, 1405-1500, 1600-1640, 1683-1687, 1755-1775, 2270-2345);
`app.js` (565-576, 2094-2125 en de regels die `wispr` of `stemnotitie` opleveren); `notities.mjs` (40-50, 115-126, 238-239);
`notitie-dossier.mjs` (270-300); `werk/projectnotitie.mjs` (170-182); `achtergrond.mjs` (36-48); `fit/routes.mjs:17`;
`uren.mjs:135`, `uren.mjs:217`; `werk/projecten.mjs:39`; `locatie/kern.mjs:58`; `migraties/1006-notitie-verwerken.sql` (1-30);
`migraties/1044-concept-voorstel.sql` (10-11); `migraties/1275-reisbudget-verslag-web.sql` (1-30); `stemnotitie/regressie.json` (kop);
de vier toetsbestanden en `stemnotitie/laptop/test_dzt_stem.py` (de kopregels van de blokken); `CLAUDE.md` (550-578, 1458-1494,
2928-2944, 3090-3097); `docs/cc-v4-migratieplan.md` (1-8, 60-66, 158-180); `docs/handboek/moduleoverzicht.md` (64-72);
`package.json` (18, 148-173).

Niet gelezen: `mail/concepten.mjs` (`maakConcepten`), `mail/gmail-dienst.mjs`, `factuur_pdf.mjs` (behalve de regel van `maakPdf`),
`drive.mjs`, `agenda.mjs`, `geheimen.mjs`, `koppeling.mjs` (`normaliseer`), `kantoor/werkwoord.mjs` (`jsonUit`), de rest van
`notities.mjs` en `notitie-dossier.mjs` (buiten de afbakening; alleen als koppeling genoemd); het bouwdocument van de stemnotities en
`plannen/va-broekzak-bouwplan.md` (staan buiten de repo).

## Wie mag wat

Geen van de vier stromen heeft een eigen recht in `rol_permissie`. Wat de module afschermt, staat hieronder.

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| De eigenaar (`cc.eigenaar` en e-mail gelijk aan `EIGENAAR`), niet het agent-account | Wispr koppelen (`GET /api/wisprkoppel`, `GET /api/wisprterug`); voor ieder ander bestaan de routes niet (404) | `wispr/lezer.mjs:165`, `fit/routes.mjs:17`, `server.mjs:996` |
| De eigenaar | Alleen zijn eigen meetings worden gelezen; alleen notities die hij maakte krijgen een verslag | `server.mjs:2276`, `wispr/lezer.mjs:141`, `verslag/verslag.mjs:238` |
| Een laptop met een geldige, actieve sleutel in `stem_toestel` | Een stemnotitie sturen en de uitkomst van zijn eigen notities opvragen; een ingetrokken sleutel krijgt 403 | `stemnotitie/routes.mjs:26-40`, `stemnotitie/routes.mjs:62`, `server.mjs:1467-1471` |
| Een iPhone met een geldige, actieve sleutel in `idee_toestel` | Een opname sturen; een ingetrokken of onbekende sleutel valt door | `idee/routes.mjs:31-41`, `server.mjs:1455` |
| De maker van de notitie | Een ingesproken notitie wissen, vrijgeven, bewaren of koppelen; de gemaskeerde geheimen zien (niet als agent) | `stemnotitie/routes.mjs:164-166`, `notities.mjs:122-123` |
| De databaserol van de eigenaar (`openDb({ rol: 'eigenaar' })`) | Sleutels maken en intrekken; de app-rol `dzt_uren` mag geen rij in `idee_toestel` of `stem_toestel` invoegen | `scripts/idee.mjs:32`, `scripts/stemnotitie.mjs:16`, `migraties/971-idee.sql:24-25`, `migraties/1040-stemnotitie.sql:38-39` |
| De gebruiker op wiens naam een laptopsleutel staat | De stemnotities komen op zijn naam; het script zet elke nieuwe sleutel op de gebruiker met het e-mailadres `DZT_EIGENAAR` of een vast adres (namen niet overgenomen) | `stemnotitie/routes.mjs:111-112`, `scripts/stemnotitie.mjs:9`, `scripts/stemnotitie.mjs:19-22` |

Welke rollen in productie `cc.eigenaar` hebben, is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

## Functionaliteiten

Eén bestand per functionaliteit, in `functionaliteiten/`.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| VSL-01 | Wispr koppelen | aan; route alleen als `wispr` is meegegeven | [vsl-01-wispr-koppelen.md](functionaliteiten/vsl-01-wispr-koppelen.md) |
| VSL-02 | Wispr-meetings als klantnotitie | flag `wispr` (true) | [vsl-02-wispr-meetings-als-klantnotitie.md](functionaliteiten/vsl-02-wispr-meetings-als-klantnotitie.md) |
| VSL-03 | De klant bij een Wispr-notitie | flag `wispr` (true) | [vsl-03-de-klant-bij-een-wispr-notitie.md](functionaliteiten/vsl-03-de-klant-bij-een-wispr-notitie.md) |
| VSL-04 | Het verslag op de klantkaart | flag `verslag` (true) | [vsl-04-het-verslag-op-de-klantkaart.md](functionaliteiten/vsl-04-het-verslag-op-de-klantkaart.md) |
| VSL-05 | Actiepunten als projecttaak | flag `verslag` (true) | [vsl-05-actiepunten-als-projecttaak.md](functionaliteiten/vsl-05-actiepunten-als-projecttaak.md) |
| VSL-06 | De recap-mail als voorstel | flag `verslag` (true) | [vsl-06-de-recap-mail-als-voorstel.md](functionaliteiten/vsl-06-de-recap-mail-als-voorstel.md) |
| VSL-07 | De verslagronde: wachten, herkansen, fout | flag `verslag` (true) | [vsl-07-de-verslagronde.md](functionaliteiten/vsl-07-de-verslagronde.md) |
| VSL-08 | Webversie voor oude verslagen | eenmalig script | [vsl-08-webversie-voor-oude-verslagen.md](functionaliteiten/vsl-08-webversie-voor-oude-verslagen.md) |
| VSL-09 | Inspreken en uitschrijven op de laptop | aan (laptopapp) | [vsl-09-inspreken-en-uitschrijven-op-de-laptop.md](functionaliteiten/vsl-09-inspreken-en-uitschrijven-op-de-laptop.md) |
| VSL-10 | Wachtrij en melding op de laptop | aan (laptopapp) | [vsl-10-wachtrij-en-melding-op-de-laptop.md](functionaliteiten/vsl-10-wachtrij-en-melding-op-de-laptop.md) |
| VSL-11 | De laptopapp instellen | aan (laptopapp) | [vsl-11-de-laptopapp-instellen.md](functionaliteiten/vsl-11-de-laptopapp-instellen.md) |
| VSL-12 | Een stemnotitie ontvangen | aan; geen flag | [vsl-12-een-stemnotitie-ontvangen.md](functionaliteiten/vsl-12-een-stemnotitie-ontvangen.md) |
| VSL-13 | De uitkomst van een stemnotitie opvragen | aan; geen flag | [vsl-13-de-uitkomst-van-een-stemnotitie-opvragen.md](functionaliteiten/vsl-13-de-uitkomst-van-een-stemnotitie-opvragen.md) |
| VSL-14 | Wachtwoorden en sleutels maskeren | aan; geen flag | [vsl-14-wachtwoorden-en-sleutels-maskeren.md](functionaliteiten/vsl-14-wachtwoorden-en-sleutels-maskeren.md) |
| VSL-15 | Een stemnotitie verwerken | aan; alleen met `stemModel` | [vsl-15-een-stemnotitie-verwerken.md](functionaliteiten/vsl-15-een-stemnotitie-verwerken.md) |
| VSL-16 | Een tegengehouden notitie beoordelen | aan; geen flag | [vsl-16-een-tegengehouden-notitie-beoordelen.md](functionaliteiten/vsl-16-een-tegengehouden-notitie-beoordelen.md) |
| VSL-17 | Een klantvoorstel koppelen | aan; geen flag | [vsl-17-een-klantvoorstel-koppelen.md](functionaliteiten/vsl-17-een-klantvoorstel-koppelen.md) |
| VSL-18 | Gemaskeerde geheimen tonen aan de maker | aan; geen flag | [vsl-18-gemaskeerde-geheimen-tonen-aan-de-maker.md](functionaliteiten/vsl-18-gemaskeerde-geheimen-tonen-aan-de-maker.md) |
| VSL-19 | Opruimen na de bewaartermijn | aan; geen flag | [vsl-19-opruimen-na-de-bewaartermijn.md](functionaliteiten/vsl-19-opruimen-na-de-bewaartermijn.md) |
| VSL-20 | Laptopsleutels beheren | aan (script) | [vsl-20-laptopsleutels-beheren.md](functionaliteiten/vsl-20-laptopsleutels-beheren.md) |
| VSL-21 | Een idee-opname ontvangen | aan; geen flag | [vsl-21-een-idee-opname-ontvangen.md](functionaliteiten/vsl-21-een-idee-opname-ontvangen.md) |
| VSL-22 | Uitschrijven met Whisper op de server | aan; alleen met het model op schijf | [vsl-22-uitschrijven-met-whisper-op-de-server.md](functionaliteiten/vsl-22-uitschrijven-met-whisper-op-de-server.md) |
| VSL-23 | Een idee uitwerken tot notitie | aan; geen flag | [vsl-23-een-idee-uitwerken-tot-notitie.md](functionaliteiten/vsl-23-een-idee-uitwerken-tot-notitie.md) |
| VSL-24 | De idee-ronde naar Google Drive | aan; alleen met Drive gekoppeld | [vsl-24-de-idee-ronde-naar-google-drive.md](functionaliteiten/vsl-24-de-idee-ronde-naar-google-drive.md) |
| VSL-25 | De idee-recorder beheren | aan (script) | [vsl-25-de-idee-recorder-beheren.md](functionaliteiten/vsl-25-de-idee-recorder-beheren.md) |
| VSL-26 | De iPhone-opdracht Idee | alleen documentatie | [vsl-26-de-iphone-opdracht-idee.md](functionaliteiten/vsl-26-de-iphone-opdracht-idee.md) |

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
| `scripts/idee.mjs` | `uitrol-en-bewaking` | 1 | 1 |
| `scripts/stemnotitie.mjs` | `uitrol-en-bewaking` | 1 | 1 |
