# Module: Achtergrond en AI

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent; een eerdere afgebroken poging is nagelopen en aangevuld), 20 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

Deze module is gereedschap van de server en heeft op één scherm na geen gebruikersdeel. Zij bestaat uit vier onderdelen: het register waar elke terugkerende taak van de server doorheen loopt (`achtergrond.mjs`), de AI-route die bepaalt met welke toegang de CLI van het model wordt gestart (`ai-route.mjs`), het privacyfilter dat namen van derden door codes vervangt voordat een tekst naar het model gaat (`privacyfilter.mjs`) en web push naar aangemelde toestellen (`push.mjs`). Het enige scherm is Instellingen, tabblad "AI en automatisering" in Command (`#instellingen/achtergrond`), alleen voor de eigenaar. De stand van de AI-route en van het privacyfilter wordt alleen vanaf de opdrachtregel op de server gezet.

## Afbakening en bestanden

Erbij: het register (`elke`, `ronde`, `wek`, `wekNa`, `legVast`, het oordeel, de opslag van de stand), de telling van modelaanroepen en de meetregel in het serverlog, de uurtaak `opruimen` voor zover hij in `achtergrond.mjs` staat, de standen van de AI-route met terugval en proef, het privacyfilter met zijn drie standen, het versturen van een pushbericht, het keuren van een inschrijving, de VAPID-sleutels, de stille uren en de vraag-push uit de mail.

Niet erbij (zie [koppelingen](koppelingen/andere-modules.md)): de rondes van de andere taken (elk bij hun eigen module), de startfuncties van het model (`vraagClaudeCli` bij mail-weging-en-concepten, `vraagClaudeStroom` en `vraagClaudeOnderzoek` bij kantoor-motor, `vraagMetBeelden` bij learning, `vraagBeeld` bij vandaag-en-dag), de routes die een toestel aanmelden of wissen (mail-kern, learning, uren), de servicewerker die een melding toont (`sw.js`, module command), de rust van de eigenaar (`locatie/routes.mjs`, module werknemers-en-locatie), de triggers `achtergrond_rood`, `model_faalt` en `push_verlopen` (module regels-en-ketens), de geheimenstore (module geheimen-en-koppelingen) en het script `scripts/ai-meting.mjs` (module uitrol-en-bewaking).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `achtergrond.mjs` | Het register van achtergrondtaken, de lijst `SOORT`, het oordeel, de telling van het model, de meetregel, `ruimOp`; het toetsblok vanaf regel 278 | 509 |
| `ai-route.mjs` | De standen van de AI-route, `metRoute` met terugval, `laadRoute`, de proef, het blok voor de opdrachtregel (193-248); het toetsblok vanaf regel 250 | 337 |
| `privacyfilter.mjs` | Maskeren en terugzetten, `filterStap`, `bouwFilter`, `laadFilter`, het blok voor de opdrachtregel (251-271); het toetsblok vanaf regel 273 | 419 |
| `push.mjs` | Versleutelen en versturen van web push, `keurInschrijving`, `maakVapidSleutels`, stille uren, `pushRonde`, `commandLink` | 166 |
| `server.mjs` | De route `GET /api/achtergrond`; het maken van het register; de taken `privacyfilter`, `ai-route` en `opruimen`; de stap `pushRonde` in de taak `mail-weging`; het lezen van het geheim `vapid` | 2411 (deel) |
| `app.js` | Het scherm AI en automatisering (`achtergrondTab`) | 10624 (deel) |
| `migraties/117-push-vraag.sql` | De tabellen `push_toestel` en `push_bericht`, de vlag `cc.push.vraag` | 24 |
| `toets.mjs` | Het register als runtime-rol en `ruimOp` | 3108 (deel) |

Routes, taken en schermen van deze module in gedeelde bestanden: de route `GET /api/achtergrond` (`server.mjs:686-696`); het register (`server.mjs:1742-1743`) en het bewaren bij afsluiten (`server.mjs:1787`); de taken `privacyfilter` (`server.mjs:1746-1747`), `ai-route` (`server.mjs:1749-1750`) en `opruimen` (`server.mjs:2208`); de stap `pushRonde` en `wegingStand` in de taak `mail-weging` (`server.mjs:1907-1908`, `server.mjs:1915`); het geheim `vapid` (`server.mjs:1728`); het scherm in `app.js:3132` en `app.js:3192-3312`. De vier bronbestanden zelf bevatten geen route.

Gelezen, helemaal: `achtergrond.mjs`, `ai-route.mjs`, `privacyfilter.mjs`, `push.mjs` (ook de toetsblokken), `migraties/117-push-vraag.sql`.

Gelezen, deels: `server.mjs` (21-24, 69, 684-696, 1715-1750, 1767, 1787, 1896-1915, 2104, 2208, 2225-2231, 2270, 2287-2310 en de regels die zoeken op de namen van de module oplevert); `app.js` (571, 3130-3133, 3190-3312); `toets.mjs` (306-328); `mail/toets.mjs` (1030-1036, 1090-1095); `CLAUDE.md` (1040-1099, 3694, 3937-3970); `package.json` (18, 123-126); `scripts/mail.mjs` (50-60); `scripts/ai-meting.mjs` (1-30); `sw.js` (86-108); `regels/kern.mjs` (28-56); `fit/routes.mjs` (15-18); `locatie/routes.mjs` (62-71); `migraties/011-facturen.sql` (14-21); van de aanroepers in andere modules alleen de regels met de import of de aanroep (zie [koppelingen](koppelingen/andere-modules.md)).

Niet gelezen: `geheimen.mjs`, `db.mjs`, `hulp.mjs` (alleen als koppeling genoemd); de volledige code van de startfuncties en van de rondes die pushen; `docs/` buiten de regels die zoeken op de namen van de vier bestanden en van de route opleverde (zie [open vragen](open-vragen.md) punt 18); de plannen in `plannen/` waar de code naar verwijst (die staan buiten de repo); de 85 aanroepen van `elke(` in `server.mjs` een voor een.

Geen bestand `offline-en-toestellen.md`: de module bewaart niets op het toestel en heeft geen wachtrij; wat er over toestellen te zeggen is (de inschrijving voor push) staat in [flags-en-instellingen](flags-en-instellingen.md) en bij ACH-29.

## Wie mag wat

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| De eigenaar (het recht `cc.eigenaar` en het e-mailadres van de eigenaar) | Het scherm AI en automatisering en de route `GET /api/achtergrond`; een ander krijgt 403 | `server.mjs:687`, `fit/routes.mjs:17`, `app.js:3132`, `app.js:3198` |
| Wie op de server een opdrachtregel heeft | De stand van de AI-route lezen en zetten, een sleutel bewaren, de proef draaien; het script opent de database met de rol `eigenaar` | `ai-route.mjs:193-248`, `ai-route.mjs:217`, `package.json:126` |
| Wie op de server een opdrachtregel heeft | De stand van het privacyfilter lezen en zetten; een tekst gemaskeerd op het scherm tonen | `privacyfilter.mjs:251-271`, `package.json:125` |
| Wie op de server een opdrachtregel heeft | De VAPID-sleutels maken (één keer) | `scripts/mail.mjs:51-59` |
| Een gebruiker met de rol `editor` op een mailbox en een eigen toestel dat niet verlopen is | Ontvangt de vraag-push van die mailbox; de eigenaar niet (de server geeft `zonderEigenaar: true` mee) | `push.mjs:127`, `push.mjs:141`, `server.mjs:1907` |
| De code van andere modules | Taken aanmelden, wekken, een uitkomst vastleggen, een aanroep via de route doen, een prompt door het filter halen, een pushbericht sturen; zonder rechtencontrole in deze module | `achtergrond.mjs:244`, `achtergrond.mjs:249`, `achtergrond.mjs:267`, `ai-route.mjs:93`, `privacyfilter.mjs:199`, `push.mjs:70` |

Er is geen route waarmee een gebruiker een taak start, stopt of wijzigt en geen route om de stand van de route of het filter te zetten (`server.mjs:686-696`, `achtergrond.mjs:244`).

## Functionaliteiten

Eén bestand per functionaliteit, in vier groepen onder `functionaliteiten/`: `achtergrond/` (ACH-01 tot en met ACH-14), `ai-route/` (ACH-15 tot en met ACH-21), `privacyfilter/` (ACH-22 tot en met ACH-27) en `push/` (ACH-28 tot en met ACH-33).

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| ACH-01 | Een taak aanmelden op een vast interval | aan | [ach-01](functionaliteiten/achtergrond/ach-01-een-taak-aanmelden-op-een-vast-interval.md) |
| ACH-02 | Een ronde draaien: nooit twee tegelijk, met time-out en foutcode | aan | [ach-02](functionaliteiten/achtergrond/ach-02-een-ronde-draaien-nooit-twee-tegelijk.md) |
| ACH-03 | Uitkomst, reeks en modelfout per ronde | aan | [ach-03](functionaliteiten/achtergrond/ach-03-uitkomst-reeks-en-modelfout-per-ronde.md) |
| ACH-04 | De soort per taak: regel of AI | aan | [ach-04](functionaliteiten/achtergrond/ach-04-de-soort-per-taak-regel-of-ai.md) |
| ACH-05 | Het oordeel per taak: rood, oranje, groen of grijs | aan | [ach-05](functionaliteiten/achtergrond/ach-05-het-oordeel-per-taak-rood-oranje-groen-grijs.md) |
| ACH-06 | De stand bewaren en na een herstart teruglezen | aan | [ach-06](functionaliteiten/achtergrond/ach-06-de-stand-bewaren-en-na-een-herstart-teruglezen.md) |
| ACH-07 | Een ronde meteen wekken | aan | [ach-07](functionaliteiten/achtergrond/ach-07-een-ronde-meteen-wekken.md) |
| ACH-08 | Een uitkomst buiten een ronde vastleggen | aan | [ach-08](functionaliteiten/achtergrond/ach-08-een-uitkomst-buiten-een-ronde-vastleggen.md) |
| ACH-09 | Modelaanroepen en tokens per taak tellen | aan | [ach-09](functionaliteiten/achtergrond/ach-09-modelaanroepen-en-tokens-per-taak-tellen.md) |
| ACH-10 | De meetregel ai-meting in het serverlog | aan | [ach-10](functionaliteiten/achtergrond/ach-10-de-meetregel-ai-meting-in-het-serverlog.md) |
| ACH-11 | Periodetaken overslaan als de AI uit staat | aan; werkt alleen bij de stand `uit` van de AI-route | [ach-11](functionaliteiten/achtergrond/ach-11-periodetaken-overslaan-als-de-ai-uit-staat.md) |
| ACH-12 | De stand van mail-weging uit haar stappen | aan | [ach-12](functionaliteiten/achtergrond/ach-12-de-stand-van-mail-weging-uit-haar-stappen.md) |
| ACH-13 | Het scherm AI en automatisering (Instellingen, Achtergrond) | aan; alleen de eigenaar | [ach-13](functionaliteiten/achtergrond/ach-13-het-scherm-ai-en-automatisering.md) |
| ACH-14 | Opruimen elk uur | aan | [ach-14](functionaliteiten/achtergrond/ach-14-opruimen-elk-uur.md) |
| ACH-15 | De standen van de AI-route en de omgeving per route | aan; zonder instelling de stand `max` | [ach-15](functionaliteiten/ai-route/ach-15-de-standen-van-de-ai-route-en-de-omgeving-per-route.md) |
| ACH-16 | De route laden bij de start en elke tien minuten | aan | [ach-16](functionaliteiten/ai-route/ach-16-de-route-laden-bij-de-start-en-elke-tien-minuten.md) |
| ACH-17 | Een aanroep van het model via de route, met terugval | aan | [ach-17](functionaliteiten/ai-route/ach-17-een-aanroep-via-de-route-met-terugval.md) |
| ACH-18 | De AI uit: elke aanroep geeft meteen `ai_uit` | aan als mogelijkheid; de stand begint niet op `uit` | [ach-18](functionaliteiten/ai-route/ach-18-de-ai-uit-de-code-ai-uit.md) |
| ACH-19 | Het model per route kiezen | aan | [ach-19](functionaliteiten/ai-route/ach-19-het-model-per-route-kiezen.md) |
| ACH-20 | De proef van een route | aan; alleen vanaf de opdrachtregel | [ach-20](functionaliteiten/ai-route/ach-20-de-proef-van-een-route.md) |
| ACH-21 | De route zetten vanaf de opdrachtregel | aan | [ach-21](functionaliteiten/ai-route/ach-21-de-route-zetten-vanaf-de-opdrachtregel.md) |
| ACH-22 | Namen en patronen in een tekst vervangen door codes | aan als functie; naar het model alleen bij de stand `aan` van ACH-25 | [ach-22](functionaliteiten/privacyfilter/ach-22-namen-en-patronen-in-een-tekst-vervangen-door-codes.md) |
| ACH-23 | De schrijfwijzen van een naam en wat nooit een code wordt | aan, als onderdeel van ACH-22 | [ach-23](functionaliteiten/privacyfilter/ach-23-de-schrijfwijzen-van-een-naam-en-wat-nooit-een-code-wordt.md) |
| ACH-24 | Codes terugzetten, ook in tekst die nog binnenstroomt | aan als functie; via ACH-25 alleen bij de stand `aan` | [ach-24](functionaliteiten/privacyfilter/ach-24-codes-terugzetten-ook-in-tekst-die-nog-binnenstroomt.md) |
| ACH-25 | De stap voor één modelaanroep: uit, schaduw of aan | instelling `privacyfilter`; zonder rij `uit`; schaduw rekent mee en verandert niets | [ach-25](functionaliteiten/privacyfilter/ach-25-de-stap-voor-een-modelaanroep-uit-schaduw-of-aan.md) |
| ACH-26 | De namenlijst laden en verversen | aan; bij de stand `uit` worden de namen niet gelezen | [ach-26](functionaliteiten/privacyfilter/ach-26-de-namenlijst-laden-en-verversen.md) |
| ACH-27 | De stand van het filter zetten en een tekst proeven vanaf de opdrachtregel | aan | [ach-27](functionaliteiten/privacyfilter/ach-27-de-stand-van-het-filter-zetten-en-een-tekst-proeven.md) |
| ACH-28 | Eén pushbericht versturen naar één toestel | aan als functie; alleen met VAPID-sleutels | [ach-28](functionaliteiten/push/ach-28-een-pushbericht-versturen-naar-een-toestel.md) |
| ACH-29 | De inschrijving van een toestel keuren | aan | [ach-29](functionaliteiten/push/ach-29-de-inschrijving-van-een-toestel-keuren.md) |
| ACH-30 | VAPID-sleutels maken en laden | aan; zonder sleutels geen push | [ach-30](functionaliteiten/push/ach-30-vapid-sleutels-maken-en-laden.md) |
| ACH-31 | Stille uren en rust | stille uren aan; de rust alleen als de aanwezigheid in de andere module aan staat | [ach-31](functionaliteiten/push/ach-31-stille-uren-en-rust.md) |
| ACH-32 | Push bij een vraag aan jou in de mail | achter de flag `cc.push.vraag` (false); nooit naar de eigenaar | [ach-32](functionaliteiten/push/ach-32-push-bij-een-vraag-aan-jou-in-de-mail.md) |
| ACH-33 | De link naar Command in een melding | aan | [ach-33](functionaliteiten/push/ach-33-de-link-naar-command-in-een-melding.md) |

Routes: de enige route van de module is `GET /api/achtergrond` (ACH-13). De vier bronbestanden bevatten geen route ([inventaris/routes/hoofdmap.md](../../../inventaris/routes/hoofdmap.md) regel 194).

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Gegevens | [gegevens.md](gegevens.md) |
| Regels en harde grenzen | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Achtergrondtaken | [achtergrondtaken.md](achtergrondtaken.md) |
| Flags en instellingen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Koppelingen met andere modules en Claude (MCP) | [koppelingen/andere-modules.md](koppelingen/andere-modules.md) |
| Koppelingen naar buiten | [koppelingen/extern.md](koppelingen/extern.md) |
| Herkomst | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen en niet onderzocht | [open-vragen.md](open-vragen.md) |

De ingangen voor het vervolgonderzoek staan onderaan elk bestand van een functionaliteit.
