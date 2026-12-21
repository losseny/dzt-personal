# Module: Regels en ketens

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De module bestaat uit twee delen. **DZT Regels** (`regels/`) is een vaste regelmotor zonder AI: regels als data in `regels/werkstromen.json`, elk kwartier een ronde die signalen opent en sluit in `regel_treffer`; de signalen staan als rijen in de groep Signalen op Open van de eigenaar, urgent via de bestaande urgent-push. **Ketens** (`ketens/`) zijn de zakelijke ketens en stappen uit de ketens-database (eerst Notion, met de flag `ketens.postgres` in `crm_pagina`): lezen, de volgende stap en een kleur, afvinken, huidig maken, afronden, Pak op uit DZT Mail, Plan dit met een mailconcept plus drie rondes die stappen vanzelf verzetten (twee beginnen in de schaduw). Alles is alleen voor de eigenaar. Het eigen scherm Ketens (`#ketens` in Command) wordt op het portaal doorgestuurd naar Home; de ketens en signalen zijn in de praktijk te zien op Open en Vandaag.

## Afbakening en bestanden

Erbij: de regelmotor, de triggers, de ingestelde werkstromen, het wegvegen van een signaal en de leesroute; het lezen en beoordelen van ketens, de schrijfacties op ketens en stappen, Plan dit, Pak op, de rondes in `ketens/mailsync.mjs` (ook het sluiten van todo's na Klaar in DZT Mail), de laag die de ketens in PostgreSQL beantwoordt en de import.

Niet erbij (zie [koppelingen](koppelingen.md)): Open en Vandaag zelf en de urgent-push (Vandaag en dag); het Kantoor dat ketens leest en stappen voorstelt (Kantoor-motor); de mailregels van DZT Mail (`mail/regels.mjs`, `toonRegels` in `app.js`, Mail-kern); de bronnen van de triggers (Care, Orders en PO, Inkoop, Project-uitvoering voor pakbon en licentie, Achtergrond en AI); `crm_pagina` als tabel (Klanten); de Notion-lezer `leesNotionBron` (Geheimen en koppelingen); de MCP-tool (Assistent en gesprek); `kantoor_recht` uit migratie 301 (Kantoor-motor).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `regels/kern.mjs` | De triggers, de keuring van de definitie, de rij-id en de rijen voor Open | 194 |
| `regels/routes.mjs` | De bronnen, de ronde, de lezer voor Open en de routes `GET` en `POST /api/regels` | 125 |
| `regels/werkstromen.json` | De tien ingestelde regels | 72 |
| `regels/toets.mjs` | Toets van Regels | 348 |
| `ketens/kern.mjs` | Pagina naar rij, volgende stap, soort stap, kleur, het overzicht | 91 |
| `ketens/routes.mjs` | Lezen met geheugen, de routes `GET/POST /api/ketens` en `GET /api/ketenplan`, Pak op | 170 |
| `ketens/schrijf.mjs` | Afvinken, Pak op, Maak huidig, Keten afronden, een nieuwe stap | 257 |
| `ketens/plan.mjs` | Plan dit: team, duur, vrije momenten, mailgesprek, concepttekst | 79 |
| `ketens/mailsync.mjs` | Todo's na Klaar, de rondes beantwoord, wacht en volgende | 254 |
| `ketens/ketens-db.mjs` | De Notion-vormige fetch op PostgreSQL, de import en de overstap | 91 |
| `ketens/toets.mjs` | Toets van de ketens | 476 |
| `ketens/toets-db.mjs` | Toets van de ketens in PostgreSQL | 98 |
| `server.mjs` | Imports, `naKlaar`, de lezer voor Open, de routes erbij, de ketenconfiguratie, de taken `keten-beantwoord`, `keten-vanzelf` en `regels` | 2411 (deel) |
| `app.js` | Het scherm Ketens, Plan dit, Pak op, Afvinken, de tik en de veeg op een signaal, de doorsturing | 10624 (deel) |
| `scripts/ketens.mjs` | Schakelaars, droogloop en schaduw | 46 |
| `migraties/1042-regels.sql` | `regel_treffer`, flag `regels` | 24 |
| `migraties/1640-regel-link-https.sql` | De CHECK op `link` met adressen op het portaal | 7 |
| `migraties/302-keten-mail.sql` | `keten_mail` | 11 |
| `migraties/303-mail-sync.sql` | Flags `mail.klaar_todo`, `ketens.beantwoord` | 6 |
| `migraties/304-keten-vanzelf.sql` | Flags `ketens.wacht`, `ketens.volgende` | 6 |
| `migraties/1217-ketens-postgres.sql` | Flag `ketens.postgres` | 9 |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:200`, `server.mjs:216-219` (imports), `server.mjs:461-466` (`naKlaar`), `server.mjs:631-632` (de lezer voor Open), `server.mjs:980` en `server.mjs:997-998` (de routes), `server.mjs:1729-1737` (de ketenconfiguratie), `server.mjs:1818-1839` (de taken `keten-beantwoord` en `keten-vanzelf`), `server.mjs:2286-2289` (de taak `regels`); `app.js:115-143`, `app.js:368`, `app.js:389-390`, `app.js:535`, `app.js:4196-4201`, `app.js:5520-5527`, `app.js:7747`, `app.js:7811-7816`, `app.js:7976-8001`, `app.js:8440-8535`; `mcp-tools.mjs:276-279`.

Gelezen, helemaal: alle niet-toetsbestanden in `regels/` en `ketens/`, `scripts/ketens.mjs`, de zes migraties hierboven, `docs/module-ketens-opdracht.md`. Gelezen, deels: `server.mjs` (de regels hierboven); `app.js` (de regels hierboven); `regels/toets.mjs`, `ketens/toets.mjs`, `ketens/toets-db.mjs` (de kopregels van de blokken); `CLAUDE.md` (822-840, 922-932, 1868-1900, 1967-1985); `vandaag/open.mjs` (225-257, 676-686); `meldingen/bundel.mjs:50`; `achtergrond.mjs` (38-44); `fit/routes.mjs:17`; `koppeling.mjs:43-49`; `migraties/1216-crm.sql` (8-27); `migraties/1211-notion-archief.sql` (6-28); `migraties/301-ketens.sql`. Niet gelezen: `kantoor/motor.mjs`, `kantoor/bronnen.mjs`, `vandaag/doorzet.mjs`, `orders/orders.mjs`, `licentie/licentie.mjs`, `agenda.mjs`, `mail/werklijst.mjs`, `mail/notion-todo.mjs` (alleen de plek waar ze deze module gebruiken; ze horen bij andere modules), de plannen buiten de repo.

## Wie mag wat

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| De eigenaar (`cc.eigenaar` en e-mail gelijk aan `EIGENAAR`), niet de agent | `GET` en `POST /api/regels`; anders 404 `onbekend` | `regels/routes.mjs:101`, `fit/routes.mjs:17` |
| De eigenaar (`cc.eigenaar` en e-mail gelijk aan `EIGENAAR`) | `GET` en `POST /api/ketens`, `GET /api/ketenplan`; anders 403 | `ketens/routes.mjs:68` |
| De eigenaar | De signalen op Open; de lezer wordt alleen voor hem meegegeven | `server.mjs:631-632` |
| Het agent-account | Geen signalen op Open (gefilterd) en geen toegang tot `/api/regels` | `vandaag/open.mjs:679-685`, `regels/routes.mjs:101` |
| De eigenaar | Klaar in DZT Mail sluit todo's (met de flag) | `server.mjs:463` |
| De Ja van de eigenaar in het Kantoor | Afvinken (ook met maak huidig) en een nieuwe stap | `kantoor/motor.mjs:594`, `kantoor/motor.mjs:606` |
| De databaserol `eigenaar` op de server | De import, de overstap en de schakelaars | `ketens/ketens-db.mjs:80`, `scripts/ketens.mjs:20` |

De knoppen Pak op in het scherm kijken ook naar een hard e-mailadres (`app.js:4197`, namen niet overgenomen).

## Functionaliteiten

Meer dan dertig: gegroepeerd in vijf mappen. `regels/`: DZT Regels. `ketens-lezen/`: lezen, beoordelen en het scherm. `ketens-schrijven/`: de acties op een keten of stap. `ketens-rondes/`: wat vanzelf loopt naast DZT Mail. `ketens-opslag/`: PostgreSQL, import en de schakelaars.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| RGL-01 | Regels als data: lezen en keuren | aan | [rgl-01](functionaliteiten/regels/rgl-01-regels-als-data-lezen-en-keuren.md) |
| RGL-02 | De regelronde elk kwartier | flag `regels` (true) | [rgl-02](functionaliteiten/regels/rgl-02-de-regelronde-elk-kwartier.md) |
| RGL-03 | Signaal: een achtergrondtaak staat rood | aan | [rgl-03](functionaliteiten/regels/rgl-03-signaal-achtergrondtaak-staat-rood.md) |
| RGL-04 | Signaal: een AI-taak mislukt steeds | aan | [rgl-04](functionaliteiten/regels/rgl-04-signaal-ai-taak-mislukt-steeds.md) |
| RGL-05 | Signaal: de meldingen komen niet aan | aan | [rgl-05](functionaliteiten/regels/rgl-05-signaal-meldingen-komen-niet-aan.md) |
| RGL-06 | Signaal: een Care-contract loopt af | aan | [rgl-06](functionaliteiten/regels/rgl-06-signaal-care-contract-loopt-af.md) |
| RGL-07 | Signaal: een moment van de Care-reis staat klaar | aan | [rgl-07](functionaliteiten/regels/rgl-07-signaal-moment-van-de-care-reis.md) |
| RGL-08 | Signaal: factureren na een getekende pakbon | aan | [rgl-08](functionaliteiten/regels/rgl-08-signaal-factureren-na-getekende-pakbon.md) |
| RGL-09 | Signaal: een inkoopfactuur moet betaald | aan | [rgl-09](functionaliteiten/regels/rgl-09-signaal-inkoopfactuur-moet-betaald.md) |
| RGL-10 | Signaal: Care Plus van een licentie loopt af | aan | [rgl-10](functionaliteiten/regels/rgl-10-signaal-care-plus-licentie-loopt-af.md) |
| RGL-11 | Signaal: een order zit vast | aan | [rgl-11](functionaliteiten/regels/rgl-11-signaal-order-zit-vast.md) |
| RGL-12 | Signalen op Open en de urgent-push | flag `regels` (true) | [rgl-12](functionaliteiten/regels/rgl-12-signalen-op-open-en-de-urgent-push.md) |
| RGL-13 | Een signaal wegvegen | aan | [rgl-13](functionaliteiten/regels/rgl-13-een-signaal-wegvegen.md) |
| RGL-14 | De regels en hun treffers lezen | aan; geen scherm | [rgl-14](functionaliteiten/regels/rgl-14-de-regels-en-treffers-lezen.md) |
| RGL-15 | De ingestelde werkstromen | aan | [rgl-15](functionaliteiten/regels/rgl-15-de-ingestelde-werkstromen.md) |
| RGL-16 | Ketens lezen met een geheugen van vijf minuten | aan | [rgl-16](functionaliteiten/ketens-lezen/rgl-16-ketens-lezen-met-geheugen.md) |
| RGL-17 | De volgende stap en de kleur van een keten | aan | [rgl-17](functionaliteiten/ketens-lezen/rgl-17-volgende-stap-en-kleur-van-een-keten.md) |
| RGL-18 | Het overzicht van de ketens ophalen | aan | [rgl-18](functionaliteiten/ketens-lezen/rgl-18-het-overzicht-van-de-ketens-ophalen.md) |
| RGL-19 | Afgevinkte stappen sinds een datum | aan | [rgl-19](functionaliteiten/ketens-lezen/rgl-19-afgevinkte-stappen-sinds-een-datum.md) |
| RGL-20 | Het scherm Ketens | doorgestuurd | [rgl-20](functionaliteiten/ketens-lezen/rgl-20-het-scherm-ketens.md) |
| RGL-21 | Een stap afvinken | aan | [rgl-21](functionaliteiten/ketens-schrijven/rgl-21-een-stap-afvinken.md) |
| RGL-22 | Een stap huidig maken | aan | [rgl-22](functionaliteiten/ketens-schrijven/rgl-22-een-stap-huidig-maken.md) |
| RGL-23 | Een keten afronden | aan; knop op een doorgestuurd scherm | [rgl-23](functionaliteiten/ketens-schrijven/rgl-23-een-keten-afronden.md) |
| RGL-24 | Pak op: een mailgesprek wordt een keten | aan | [rgl-24](functionaliteiten/ketens-schrijven/rgl-24-pak-op-een-mailgesprek-wordt-een-keten.md) |
| RGL-25 | Plan dit: het voorstel | aan | [rgl-25](functionaliteiten/ketens-schrijven/rgl-25-plan-dit-het-voorstel.md) |
| RGL-26 | Plan dit: het concept in Gmail | aan | [rgl-26](functionaliteiten/ketens-schrijven/rgl-26-plan-dit-het-concept-in-gmail.md) |
| RGL-27 | Een nieuwe stap maken | aan; alleen via het Kantoor | [rgl-27](functionaliteiten/ketens-schrijven/rgl-27-een-nieuwe-stap-maken.md) |
| RGL-28 | Een beantwoorde mailstap gaat op Te bevestigen | flag `ketens.beantwoord` (false) | [rgl-28](functionaliteiten/ketens-rondes/rgl-28-beantwoord-stap-naar-te-bevestigen.md) |
| RGL-29 | Een wachtstap gaat op Te bevestigen bij een antwoord van buiten | schaduw (flag `ketens.wacht`, false) | [rgl-29](functionaliteiten/ketens-rondes/rgl-29-wachtstap-naar-te-bevestigen-bij-antwoord-van-buiten.md) |
| RGL-30 | De volgende stap vanzelf huidig | schaduw (flag `ketens.volgende`, false) | [rgl-30](functionaliteiten/ketens-rondes/rgl-30-volgende-stap-vanzelf-huidig.md) |
| RGL-31 | Klaar in DZT Mail zet de todo's op dat gesprek op Done | flag `mail.klaar_todo` (false) | [rgl-31](functionaliteiten/ketens-rondes/rgl-31-klaar-in-dzt-mail-zet-todos-op-done.md) |
| RGL-32 | Ketens en stappen in PostgreSQL | flag `ketens.postgres` (false) | [rgl-32](functionaliteiten/ketens-opslag/rgl-32-ketens-in-postgresql.md) |
| RGL-33 | Import en overstap uit het Notion-archief | aan; met de hand | [rgl-33](functionaliteiten/ketens-opslag/rgl-33-import-en-overstap-uit-het-notion-archief.md) |
| RGL-34 | Schakelaars, droogloop en schaduw nalezen | aan; met de hand | [rgl-34](functionaliteiten/ketens-opslag/rgl-34-schakelaars-droogloop-en-schaduw-nalezen.md) |

De beginwaarde van een flag komt uit de migratie; de stand in productie is `[onbekend]` (zie [open vragen](open-vragen.md)).

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Gegevens | [gegevens.md](gegevens.md) |
| Regels en harde grenzen | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Achtergrondtaken | [achtergrondtaken.md](achtergrondtaken.md) |
| Flags en instellingen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Koppelingen | [koppelingen.md](koppelingen.md) |
| Herkomst | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen en niet onderzocht | [open-vragen.md](open-vragen.md) |

Geen `offline-en-toestellen.md`: de module bewaart niets op het toestel en heeft geen wachtrij.

De ingangen voor het vervolgonderzoek staan onderaan elk bestand van een functionaliteit.

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven is op 21 december 2026 bijgewerkt naar de nieuwe toewijzing. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `scripts/ketens.mjs` | `uitrol-en-bewaking` | 2 | 1 |
