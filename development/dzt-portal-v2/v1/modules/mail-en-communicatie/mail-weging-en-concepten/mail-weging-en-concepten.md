# Module: Mail-weging-en-concepten

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

Deze module is het denkende deel van DZT Mail. Een model weegt binnengekomen mail (bak, urgent, vraag, soort, privé, werkitems); de code keurt elk oordeel en legt mailacties vast. Daarnaast de centrale concepten met handtekening, AI-concepten (vanzelf als voorstel, op verzoek, als herinnering of als afsluiting), het zetten van een concept in Gmail, de conceptenstapel met Pas aan, Verstuur, Verwijder en Herstel op de eigen klik, de adrescontrole, Je wacht op, de samenvatting per mail en de stille klantzaak. Er zijn geen eigen routes: alles loopt via de facade `/api/v1/` van mail-kern (`mail/routes.mjs`) en via achtergrondtaken in `server.mjs`. De schermen zijn `#concepten` en `#concept/<id>` in Command (op het portaal doorgestuurd naar `/#concepten`) en Concepten in het portaal.

## Afbakening en bestanden

Erbij: de weging (`mail/weging.mjs`), de mailacties tot en met het vastleggen (`mail/acties.mjs`), concepten en handtekeningen (`mail/concepten.mjs`, `handtekening.mjs`), AI-concepten (`mail/concepten-ai.mjs`, `mail/concept-opdracht.mjs`), naar Gmail (`mail/naar-gmail.mjs`), de stapel (`mail/stapel.mjs`), Verstuur (`mail/verstuur.mjs`), Verwijder en Herstel (`mail/verwijder.mjs`), Je wacht op (`mail/wachten.mjs`), de samenvatting (`mail/samenvatting.mjs`), de stille klantzaak (`mail/stil.mjs`), de adrescontrole (`mail/adrescheck.mjs`), de lezing van de dag uit een zin voor de mailacties (`mail/cc-dagzin.js`), de conceptmeting (`scripts/concept-meting.mjs`), sinds 21 december 2026 de offertewijziging (`mail/offertewijziging.mjs`: herkennen, de twee concepten voorstellen, uitvoeren en melden) en de toets van de conceptvoorstellen (`voorstel-toets.mjs`).

Niet erbij (zie [koppelingen](koppelingen.md)): de facade met alle routes, de lijst, het gesprek, de werklijst, de regeltabel, de Gmail-sync en de tweede Gmail-koppeling `gmail.mjs` (mail-kern); het uitvoeren van mailacties (ook de tak die de offertewijziging aanroept), het planblok, de droogloop van de offertewijziging (`scripts/droogloop-offertewijziging.mjs`) en de todo's (mail-naar-werk); het scherm Concepten in het portaal (home, `portaal/`); de MCP-tools (assistent-en-gesprek, `mcp-tools.mjs`); de AI-route en het privacyfilter.

| Bestand | Rol | Aantal regels |
|---|---|---|
| `mail/weging.mjs` | De weegronde, de keuring, werkitems, vergeten mail, het afzendergeheugen en de centrale AI-aanroep `vraagClaudeCli` | 524 |
| `mail/acties.mjs` | Mailacties keuren en vastleggen, potlood, heropenen, de privé- en automaattoets | 354 |
| `mail/concepten.mjs` | Concepten en handtekeningen: maken, bewaren, weggooien, AI-concept opslaan | 313 |
| `mail/concepten-ai.mjs` | De conceptronde, AI-concept op verzoek, herinnering, afsluiting, keuring, privétoets, schaduwmeting | 501 |
| `mail/concept-opdracht.mjs` | Het AI-concept als opdracht met bewaarde stand en de ronde daarvoor | 98 |
| `mail/naar-gmail.mjs` | Een concept in Gmail zetten, met bijlage en de rapportcontrole | 112 |
| `mail/stapel.mjs` | De conceptenstapel, voorstellen, verbergen, Pas aan, oude systeemconcepten | 343 |
| `mail/verstuur.mjs` | Verstuur: de enige verzendaanroep | 114 |
| `mail/verwijder.mjs` | Verwijder, Herstel, de lijst Verwijderd, het wissen van kopieën | 189 |
| `mail/wachten.mjs` | Je wacht op: de lijst en het wachtoordeel | 122 |
| `mail/samenvatting.mjs` | De samenvatting per mail | 139 |
| `mail/stil.mjs` | De stille klantzaak en `werkdagenTussen` | 198 |
| `mail/adrescheck.mjs` | De adrescontrole | 69 |
| `mail/toets-adrescheck.mjs` | Toets van de adrescontrole | 43 |
| `mail/cc-dagzin.js` | De lezing van de dag uit een zin voor het agenda-item (kopie uit het CC; MLW-46) | 1362 |
| `scripts/concept-meting.mjs` | Beheerscript `npm run concept-meting`: uitkomsten en wachttijd van de AI-concepten, alleen lezen (MLW-21) | 18 |
| `handtekening.mjs` | De vaste handtekening voor concepten uit `gmail.mjs` | 17 |
| `mail/offertewijziging.mjs` | De offertewijziging: herkennen, de twee concepten voorstellen met de woordtoets, uitvoeren en melden (MLW-47 tot en met MLW-49) | 257 |
| `voorstel-toets.mjs` | Toets van de conceptvoorstellen: alleen in Command, pas op de klik naar Gmail (zie [toetsen](toetsen.md)) | 229 |
| `mail/routes.mjs` | De facaderoutes die deze code aanroepen (bestand van mail-kern) | 896 (deel) |
| `server.mjs` | De taken `mail-weging`, `mail-concept-opdracht`, `mail-samenvatting`, `mail-stil`, `conceptkopie-opruimen`; de koppelingen Verstuur en Verwijder; Access; agentroutes | (deel) |
| `app.js` | De schermen `#concepten` en `#concept/<id>`, de handtekening in de mailinstellingen | (deel) |
| `scripts/mail.mjs` | Het beleid van de mailacties en de schakelaars zetten | 207 (deel) |
| `migraties/106`, `113`, `114`, `116`, `118`-`125`, `127`-`131`, `135`-`137`, `599`, `600`, `606`, `1041`, `1044`, `1361`, `1577` | Tabellen, kolommen, flags en beleid van deze module | zie [gegevens](gegevens.md) |

Routes, taken en schermen van deze module in gedeelde bestanden: `mail/routes.mjs:543-562` (Verstuur, Verwijder, Herstel), `mail/routes.mjs:680-692` (herinnering, Je wacht op), `mail/routes.mjs:718-735` (AI-concept), `mail/routes.mjs:777-830` (stapel), `mail/routes.mjs:831-879` (drafts en signatures); `server.mjs:380-382` (agentroutes), `server.mjs:1595` (Access), `server.mjs:1725-1727` (koppelingen), `server.mjs:1857-1863`, `server.mjs:1887`, `server.mjs:1896-1919`, `server.mjs:2041-2047`, `server.mjs:2221` (taken); `app.js:113-140`, `app.js:341`, `app.js:368`, `app.js:532`, `app.js:4418-5080` (schermen), `app.js:4115-4121`, `app.js:4203-4215`, `app.js:6065-6104` (knoppen in het gesprek en de werklijst).

Gelezen, helemaal: alle vijftien bronbestanden hierboven (`handtekening.mjs` en de veertien in `mail/`); op 21 december 2026 ook `mail/cc-dagzin.js` en `scripts/concept-meting.mjs`; na de verplaatsing `mail/offertewijziging.mjs` en `voorstel-toets.mjs`; de migraties 106, 113, 114, 116, 118, 121, 122, 124, 125, 130, 135, 136, 137, 1044, 1361, 1577.

Gelezen, deels: `mail/routes.mjs` (145-150, 541-562, 676-744, 776-830 en zoektreffers); `server.mjs` (370-386, 999-1002, 1590-1612, 1715-1735, 1850-1925, 2035-2050, 2215-2225); `app.js` (108-145, 366-400, 3436-3440, 4110-4125, 4196-4216, 4395-4402, 4418-4481, 4578-4600, 5030-5036, 5055-5080, 5334-5354, 8010-8018 en zoektreffers); `portaal/portaal.js` (1957-1966, 2060-2066, 2786-2792 en zoektreffers); `mcp-tools.mjs` (120-190); `achtergrond.mjs` (38-46, 66-90); `scripts/mail.mjs` (1-11, 96-135, 170-194); `mail/acties.mjs` op 21 december 2026 opnieuw (1-215); `mail/concepten-ai.mjs` (320-400); `mail/toets.mjs` (1109-1138); `db.mjs` (16-22); `package.json` (40-46); `mail/domain.mjs` (39-50); `toets.mjs` (1795-1840); `mail/toets.mjs` (de kopregels van de blokken); `CLAUDE.md` (418-445, 2575-2610, 3907-3937); `docs/mail/IMPLEMENTATIESTATUS.md` (13, 148, 161); de migraties 119, 120, 123, 127, 128, 129, 131, 599, 600, 606, 1041, 1391, 1445 op de regels over deze tabellen.

Niet gelezen: `gmail.mjs` (mail-kern), `mail/notion-todo.mjs`, `mail/planblok.mjs` (mail-naar-werk), `mail/regeltabel.mjs`, `mail/regels.mjs`, `mail/werklijst.mjs` (mail-kern), `ai-route.mjs`, `privacyfilter.mjs`, `agenda.mjs`, `dag/reis.mjs`, `push.mjs`, `vandaag/wie.mjs`, `kantoor/prijsaanvraag.mjs`, `mailweergave.js` (buiten de afbakening of alleen aangeroepen); de plannen in `plannen/` en de root-`CLAUDE.md` waar de code naar verwijst (die staan buiten de repo).

## Wie mag wat

De rij rol per recht komt uit de migraties en de code. Welke rechten een rol in productie heeft, is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| `mail.gebruiken` | Elke route onder `/api/v1/`, dus ook de stapel en de teller | `server.mjs:1608`, `app.js:341` |
| Grant met rol `editor` op de mailbox | Concepten maken, bewaren, weggooien; handtekeningen; AI-concept op verzoek, als opdracht en als herinnering; Zet in Gmail; voorstellen lezen en aanpassen; Je wacht op | `mail/concepten.mjs:137`, `mail/concepten.mjs:148-153`, `mail/concepten.mjs:186`, `mail/concepten-ai.mjs:377`, `mail/concepten-ai.mjs:400`, `mail/concept-opdracht.mjs:31`, `mail/naar-gmail.mjs:79`, `mail/stapel.mjs:266`, `mail/stapel.mjs:278`, `mail/wachten.mjs:36` |
| Elke grant op de mailbox | Het bronbericht voor een antwoord; de context bij een kaart in de stapel; Open concept | `mail/concepten.mjs:234`, `mail/stapel.mjs:113`, `mail/routes.mjs:807` |
| Een eigen Gmail-koppeling voor concepten | De Gmail-concepten in de stapel; Pas aan en Bewaar; Zet in Gmail | `mail/stapel.mjs:125`, `mail/stapel.mjs:188`, `mail/naar-gmail.mjs:83` |
| De eigenaar via Cloudflare Access, niet lokaal, met de toestemming `verstuur` | Verstuur, Verwijder en Herstel | `mail/verstuur.mjs:64-66`, `mail/verstuur.mjs:72`, `mail/verwijder.mjs:72`, `mail/verwijder.mjs:86-87`, `server.mjs:1595` |
| De eigenaar | Oude systeemconcepten; de push van de stille klantzaak | `mail/routes.mjs:798`, `mail/stil.mjs:179-180` |
| Het agent-account | De stapel lezen, Bewaar, een concept maken, lezen, bijwerken en in Gmail zetten; nooit een voorstel naar Gmail en nooit naar een nieuw adres; geen Verstuur of Verwijder | `server.mjs:380-382`, `mail/routes.mjs:861-866`, `mail/adrescheck.mjs:54-58` |
| De databaserol `eigenaar` (script) | Het beleid van de mailacties zetten; de app kan dat niet | `scripts/mail.mjs:101`, `migraties/118-mail-acties.sql:34-36` |
| `ik.command` | Het scherm Concepten in het portaal | `portaal/portaal.js:2791` |

Achtergrondtaken handelen namens wie de Gmail-koppeling van de mailbox maakte (`mail/concepten-ai.mjs:201-205`) of de eerste editor van de mailbox (`mail/stil.mjs:84`).

## Functionaliteiten

Meer dan dertig functionaliteiten: in `functionaliteiten/` per onderdeel in een submap: `weging/`, `acties/`, `concepten/`, `ai-concepten/`, `stapel/`, `verstuur-en-verwijder/`, `wachten-samenvatting-stil/`, `schermen/` en `offertewijziging/`.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| MLW-01 | De weegronde: binnengekomen mail wegen met het model | flag `mail.weging` (false); live achter `mail.weging.live` (false) | [mlw-01](functionaliteiten/weging/mlw-01-de-weegronde.md) |
| MLW-02 | De keuring van een weging | aan binnen MLW-01 | [mlw-02](functionaliteiten/weging/mlw-02-de-keuring-van-een-weging.md) |
| MLW-03 | Werkitems uit de weging | aan binnen MLW-01 | [mlw-03](functionaliteiten/weging/mlw-03-werkitems-uit-de-weging.md) |
| MLW-04 | Vergeten mail wegen | aan binnen MLW-01 | [mlw-04](functionaliteiten/weging/mlw-04-vergeten-mail-wegen.md) |
| MLW-05 | Reisbevestiging en regeltabel: wegen zonder model | aan binnen MLW-01; per regel aan of schaduw | [mlw-05](functionaliteiten/weging/mlw-05-reis-en-regeltabel-zonder-model.md) |
| MLW-06 | Het afzendergeheugen | schaduw (flag `mail.afzender`, true); live achter `mail.afzender.live` (false) | [mlw-06](functionaliteiten/weging/mlw-06-het-afzendergeheugen.md) |
| MLW-07 | De centrale AI-aanroep (`vraagClaudeCli`) | aan | [mlw-07](functionaliteiten/weging/mlw-07-de-centrale-ai-aanroep.md) |
| MLW-08 | Dagbudgetten en pauze van de denk-taken | aan | [mlw-08](functionaliteiten/weging/mlw-08-dagbudgetten-en-pauze.md) |
| MLW-09 | Mailacties keuren en vastleggen | per sleutel uit, schaduw of aan (`mail_actie_beleid`; begin schaduw) | [mlw-09](functionaliteiten/acties/mlw-09-mailacties-keuren-en-vastleggen.md) |
| MLW-10 | Urgent en hoge prioriteit bij een offerteaanvraag van een klant | beleid `aanvraag`, `prijsaanvraag` (schaduw), `offerteconcept` | [mlw-10](functionaliteiten/acties/mlw-10-urgent-bij-een-offerteaanvraag.md) |
| MLW-11 | Potlood: een afspraak met een vaste datum keuren | beleid `potlood` (aan bij toevoegen) | [mlw-11](functionaliteiten/acties/mlw-11-potlood-keuren.md) |
| MLW-12 | De offertetodo heropenen | beleid `offertetodo` (schaduw) | [mlw-12](functionaliteiten/acties/mlw-12-offertetodo-heropenen.md) |
| MLW-13 | Inkoopfactuur, inkoopstatus, verzendmail en offertewijziging vanuit de actieronde | per beleidssleutel | [mlw-13](functionaliteiten/acties/mlw-13-inkoop-en-ontvangst-vanuit-de-actieronde.md) |
| MLW-14 | Het beleid van de mailacties zetten | aan (alleen script) | [mlw-14](functionaliteiten/acties/mlw-14-het-beleid-per-sleutel-zetten.md) |
| MLW-15 | Een concept maken | aan; scherm doorgestuurd | [mlw-15](functionaliteiten/concepten/mlw-15-een-concept-maken.md) |
| MLW-16 | Een concept bewaren met revisie en conflict | aan | [mlw-16](functionaliteiten/concepten/mlw-16-een-concept-bewaren.md) |
| MLW-17 | Een concept weggooien in DZT | aan | [mlw-17](functionaliteiten/concepten/mlw-17-een-concept-weggooien.md) |
| MLW-18 | Handtekeningen beheren en in een concept zetten | aan | [mlw-18](functionaliteiten/concepten/mlw-18-handtekeningen-beheren.md) |
| MLW-19 | De vaste handtekening onder offertes, facturen en opvolgmails | aan | [mlw-19](functionaliteiten/concepten/mlw-19-de-vaste-handtekening-voor-offertes-en-facturen.md) |
| MLW-20 | Een concept in Gmail zetten | aan | [mlw-20](functionaliteiten/concepten/mlw-20-een-concept-in-gmail-zetten.md) |
| MLW-21 | De automatische conceptronde: een antwoordvoorstel | flag `mail.concepten` (false) | [mlw-21](functionaliteiten/ai-concepten/mlw-21-de-automatische-conceptronde.md) |
| MLW-22 | AI-concept op verzoek | aan | [mlw-22](functionaliteiten/ai-concepten/mlw-22-ai-concept-op-verzoek.md) |
| MLW-23 | AI-concept als opdracht (de veeg en het bakje) | aan | [mlw-23](functionaliteiten/ai-concepten/mlw-23-ai-concept-als-opdracht.md) |
| MLW-24 | Een herinnering schrijven op Je wacht op | aan | [mlw-24](functionaliteiten/ai-concepten/mlw-24-herinnering-op-je-wacht-op.md) |
| MLW-25 | Het afsluitconcept bij een afgewezen offerte | beleid `afwijzing` (schaduw) | [mlw-25](functionaliteiten/ai-concepten/mlw-25-afsluitconcept-bij-een-afgewezen-offerte.md) |
| MLW-26 | De keuring en de context van een AI-concept | aan | [mlw-26](functionaliteiten/ai-concepten/mlw-26-de-keuring-en-context-van-een-ai-concept.md) |
| MLW-27 | Schaduwmeting met een lichter model | schaduw (flag `mail.concepten.schaduw`, false) | [mlw-27](functionaliteiten/ai-concepten/mlw-27-schaduwmeting-met-een-lichter-model.md) |
| MLW-28 | De privétoets voor gesprekken | aan | [mlw-28](functionaliteiten/ai-concepten/mlw-28-de-privetoets-voor-gesprekken.md) |
| MLW-29 | De conceptenstapel lezen | aan | [mlw-29](functionaliteiten/stapel/mlw-29-de-conceptenstapel-lezen.md) |
| MLW-30 | Een concept verbergen en weer tonen | aan | [mlw-30](functionaliteiten/stapel/mlw-30-verbergen-en-tonen.md) |
| MLW-31 | Pas aan: een concept laten herschrijven | aan | [mlw-31](functionaliteiten/stapel/mlw-31-pas-aan-herschrijven-met-het-model.md) |
| MLW-32 | Pas aan: de nieuwe tekst bewaren in het Gmail-concept | aan | [mlw-32](functionaliteiten/stapel/mlw-32-pas-aan-bewaren-in-gmail.md) |
| MLW-33 | Het concept bij een gesprek vinden (Open concept) | aan | [mlw-33](functionaliteiten/stapel/mlw-33-het-gmail-concept-bij-een-gesprek-zoeken.md) |
| MLW-34 | Oude systeemconcepten in Gmail | aan (alleen de eigenaar) | [mlw-34](functionaliteiten/stapel/mlw-34-oude-systeemconcepten.md) |
| MLW-35 | Verstuur: één concept versturen op de eigen klik | aan (Access, eigenaar, eigen toestemming) | [mlw-35](functionaliteiten/verstuur-en-verwijder/mlw-35-verstuur.md) |
| MLW-36 | Verwijder: één Gmail-concept weggooien op de eigen klik | aan (zelfde sloten plus kluis) | [mlw-36](functionaliteiten/verstuur-en-verwijder/mlw-36-verwijder.md) |
| MLW-37 | Herstel: een verwijderd concept terugzetten | aan | [mlw-37](functionaliteiten/verstuur-en-verwijder/mlw-37-herstel.md) |
| MLW-38 | De herstelkopieën na dertig dagen wissen | aan | [mlw-38](functionaliteiten/verstuur-en-verwijder/mlw-38-kopieen-opruimen.md) |
| MLW-39 | Adrescontrole bij concepten | aan | [mlw-39](functionaliteiten/verstuur-en-verwijder/mlw-39-adrescontrole.md) |
| MLW-40 | Je wacht op: de lijst met vaste regels | aan | [mlw-40](functionaliteiten/wachten-samenvatting-stil/mlw-40-je-wacht-op-de-lijst.md) |
| MLW-41 | Het wachtoordeel | flag `mail.weging` (false) | [mlw-41](functionaliteiten/wachten-samenvatting-stil/mlw-41-het-wachtoordeel.md) |
| MLW-42 | Samenvatting per mail | flag `mail.samenvatting` (false); kort achter `mail.samenvatting.kort` (true) | [mlw-42](functionaliteiten/wachten-samenvatting-stil/mlw-42-samenvatting-per-mail.md) |
| MLW-43 | De stille klantzaak | werkitem aan; push achter `cc.push.stil` (true) maar zonder sleutels, dus uit | [mlw-43](functionaliteiten/wachten-samenvatting-stil/mlw-43-de-stille-klantzaak.md) |
| MLW-44 | Concepten en het opstelscherm in Command | doorgestuurd | [mlw-44](functionaliteiten/schermen/mlw-44-concepten-en-opstellen-in-command.md) |
| MLW-45 | Concepten in het portaal | aan (`ik.command`); scherm van de module home | [mlw-45](functionaliteiten/schermen/mlw-45-concepten-in-het-portaal.md) |
| MLW-46 | De dag uit een zin lezen (agenda-item van een collega) | aan als bibliotheek binnen MLW-09; beleid `agenda` (schaduw) | [mlw-46](functionaliteiten/acties/mlw-46-de-dag-uit-een-zin-lezen.md) |
| MLW-47 | Een offertewijziging herkennen | beleid `offertewijziging` (`schaduw`) | [mlw-47](functionaliteiten/offertewijziging/mlw-47-een-offertewijziging-herkennen.md) |
| MLW-48 | De twee concepten voorstellen, met de woordtoets op de eindklant | via MLW-49 en de droogloop; schrijft niets | [mlw-48](functionaliteiten/offertewijziging/mlw-48-de-twee-concepten-voorstellen-met-de-woordtoets.md) |
| MLW-49 | De offertewijziging uitvoeren en melden | beleid `offertewijziging` op `aan` in de uitvoerder | [mlw-49](functionaliteiten/offertewijziging/mlw-49-de-offertewijziging-uitvoeren-en-melden.md) |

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
| `mail/cc-dagzin.js` | `mail-kern` | 0 | 1 |
| `scripts/concept-meting.mjs` | `uitrol-en-bewaking` | 0 | 1 |

- `mail/cc-dagzin.js`: Beschreven op 21 december 2026 in MLW-46 en MLW-09.
- `scripts/concept-meting.mjs`: Beschreven op 21 december 2026 in MLW-21.

**Erbij gekomen na het besluit "alles klopt" (21 december 2026):** besluit Losseny, 21 december 2026 (*"alles klopt"* op het advies van Claude; bij `voorstel-toets.mjs` liet Losseny de keuze aan Claude: *"kies de meest logische"*).

- `mail/offertewijziging.mjs` (257 regels) kwam van mail-naar-werk, omdat het zelf vooral bestanden van deze module gebruikt (`mail/concepten-ai.mjs`, `mail/concepten.mjs`, `mail/weging.mjs`; `mail/offertewijziging.mjs:24-26`). De beschrijvingen MLN-34, MLN-35 en MLN-36 zijn hier MLW-47, MLW-48 en MLW-49 geworden; in mail-naar-werk staat alleen nog een verwijzing. Het bestand is op 21 december 2026 helemaal gelezen. MLW-13 noemt de aanroep vanuit de actieronde.
- `voorstel-toets.mjs` (229 regels) kwam van offertes. Het toetst de conceptvoorstellen voor mail, die deze module beschrijft; het stond al in [toetsen](toetsen.md) en bij MLW-17, MLW-20, MLW-21, MLW-23, MLW-29 en MLW-31. Het bestand is op 21 december 2026 helemaal gelezen; de beschrijving staat in [toetsen](toetsen.md). Het is een toets en geen functionaliteit, daarom geen eigen MLW-nummer.
