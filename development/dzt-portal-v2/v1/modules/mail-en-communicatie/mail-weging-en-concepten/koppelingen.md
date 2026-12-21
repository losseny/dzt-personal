# Mail-weging-en-concepten: koppelingen

**Module:** [Mail-weging-en-concepten](mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules: wat deze module van hen gebruikt

| Module | Wat | Vindplaats |
|---|---|---|
| mail-kern | De facade: alle routes van deze module staan in `mail/routes.mjs` (MLK-48, MLK-49, MLK-50, MLK-21); `AppError`, `once`, `uuid` | `mail/routes.mjs:18-43`, `mail/concepten.mjs:11` |
| mail-kern | De regeltabel en de vaste regels: `leesRegels`, `eersteRegel`, `wegingVanRegel`, `vanLeverancier`, `lijktUitnodiging`; de poort `mail_regel_stand` | `mail/weging.mjs:26-27`, `mail/acties.mjs:260`, `mail/concepten-ai.mjs:16` |
| mail-kern | De datumhulp uit het CC in `mail/cc-datum.js`: `volgendeMaandag` en `dagenTussen` voor de mailacties; `vandaagInAmsterdam` en `dagenTussen` voor de lezing van de dag (`mail/cc-dagzin.js`, MLW-46). `mail/cc-datum.js` hoort bij mail-kern (MLK-54) | `mail/acties.mjs:15`, `mail/cc-dagzin.js:3` |
| mail-kern | De Gmail-koppeling per persoon (`gmail.mjs`): `handtekeningVan`, `conceptGesprekken`, `conceptLees`, `conceptBijwerken`, `concept`, `pdfDelen`, `berichtLabels`; de normalisatie `htmlToText`, `parseAddressList`, `herstelMojibake`; de kluis `createVault`; `metTransactie` | `mail/stapel.mjs:19-20`, `mail/naar-gmail.mjs:10`, `mail/verwijder.mjs:31`, `mail/concepten-ai.mjs:17` |
| mail-kern | `relatieVan` (organisatie op de kaart), `workInboxMessageSql` | `mail/stapel.mjs:21`, `mail/stil.mjs:23` |
| mail-kern | `mailweergave.js` voor `mailSegmenten` en `conceptStapel.aantalVakken` | `mail/weging.mjs:53`, `mail/stapel.mjs:18`, `mail/samenvatting.mjs:17`, `mail/verstuur.mjs:79` |
| mail-naar-werk | `feestdag` uit het planblok | `mail/stil.mjs:21` |
| kantoor-hulp | Voor de offertewijziging (sinds 21 december 2026 in deze module, MLW-47 tot en met MLW-49): `LEVERANCIERS`, `klantWoorden`, `LOCATIE`, `losIn` uit `kantoor/prijsaanvraag.mjs`; `BEDRAG`, `eigenDeel` uit `kantoor/offerte-binnen.mjs` | `mail/offertewijziging.mjs:22-23` |
| kantoor | `herkenAanvraag` | `mail/acties.mjs:257` |
| klanten | `ALGEMEEN` (algemene maildomeinen); `feitenVan`, `klantOpDomein` (`vandaag/wie.mjs`) | `mail/acties.mjs:259`, `mail/stil.mjs:122` |
| inkoop, orders, ontvangst | `inkoopUitWeging`, `bijBevestiging`, `bijVerzendmail` | `mail/acties.mjs:261`, `mail/acties.mjs:339`, `mail/acties.mjs:346` |
| payroll | `overzichtPdf` voor een urenoverzicht als bijlage | `mail/naar-gmail.mjs:11`, `mail/naar-gmail.mjs:34-36` |
| dag | `lijktReis` | `mail/weging.mjs:414`, `mail/concepten-ai.mjs:364`, `mail/stapel.mjs:229`, `mail/wachten.mjs:80` |
| agenda | `vrijeMomenten`; `SOORTEN.verstuur` voor de toestemming | `mail/concepten-ai.mjs:19`, `mail/verstuur.mjs:30`, `mail/verwijder.mjs:29` |
| Drive en geheimen | `toegang` (token), `heeftGeheim` | `mail/verstuur.mjs:29`, `mail/verstuur.mjs:31` |
| push | `commandLink`, `stuurPush`, `werkStil`, `DAG_MAX` | `mail/stil.mjs:20` |
| AI-infrastructuur | `metRoute`, `modelVoor`, `foutSoort` (`ai-route.mjs`); `filterStap` (`privacyfilter.mjs`); `telModel` (`achtergrond.mjs`) | `mail/weging.mjs:22-24` |
| algemeen | `vlag`, `Fout` (`hulp.mjs`); `openDb` (`db.mjs`) voor het script `concept-meting` | `mail/weging.mjs:21`, `mail/adrescheck.mjs:13`, `scripts/concept-meting.mjs:3` |

## Andere modules: wat zij van deze module gebruiken

| Module | Wat | Vindplaats |
|---|---|---|
| mail-kern | `maakConcepten`, `verseConcept`, `zetInGmail`, `rapportFout`, `weigerNieuw`, `vraagConcept`, `voerConceptUit`, `opdrachtVorm`, `wachtLijst`, de stapelfuncties, `verstuur`, `verwijder`, `herstel`, `lijktPrive` | `mail/routes.mjs:18-43` |
| mail-kern (werklijst) | `wachtLijst`, `zetInGmail`, `momentenVoor`, `DAG_MAX`, `DAGEN`, `echteDag`, `ITEM_BEANTWOORD`, `datumUitZin`, `stilleZaken`, `maakConcepten`, `verseConcept`, de opdracht | `mail/werklijst.mjs:14-28` |
| mail-kern (regels) | `lijktPrive`, `schoonOnderwerp`, `EMAIL`, `AUTO_AFZENDER` | `mail/regeltabel.mjs:11-12`, `mail/filter.mjs:7` |
| mail-kern (`gmail.mjs`) | `HANDTEKENING_HTML`, `HANDTEKENING_TEKST`, `keurHandtekening`, `maakHandtekening`, `weigerTweeling` | `gmail.mjs:18-22` |
| mail-naar-werk | `schrijfAfsluiting`, `maakConcepten`, `lijktPrive` (uitvoerder); `voerWijzigingUit` uit `mail/offertewijziging.mjs` (uitvoerder, MLW-49) en `herkenWijziging`, `keurWijziging`, `stelVoor` (droogloop `scripts/droogloop-offertewijziging.mjs`); `nieuweTekst`, `isAutomaat`, `vraagClaudeCli` (mailronde, projectvoorstel); `lijktPrive` (planblok, koppelregel, projectlog, projectbijlage) | `mail/notion-todo.mjs:17-24`, `mail/notion-todo.mjs:214-216`, `scripts/droogloop-offertewijziging.mjs:5`, `mail/mailronde.mjs:18-19`, `mail/projectvoorstel.mjs:6-7`, `mail/planblok.mjs:27` |
| home, vandaag, dag | `nieuweTekst`, `TEKST_MAX`, `isAutomaat`, `wachtLijst`, `priveGesprekken` | `vandaag/context.mjs:9`, `vandaag/wie.mjs:12-13`, `vandaag/open.mjs:18`, `vandaag/overzicht.mjs:11-12`, `dag/routes.mjs:36-38`, `dag/voorbereiding.mjs:10` |
| concepten als voorstel | `maakConcepten` door care, verslag, beveiliging, voortgang, oplevering, salesapp, notitie-dossier | `care/ronde.mjs:13`, `verslag/verslag.mjs:24`, `beveiliging/melding.mjs:19`, `voortgang/routes.mjs:17`, `oplevering/oplevering.mjs:21`, `salesapp/routes.mjs:27`, `notitie-dossier.mjs:28` |
| payroll | `zetInGmail` (dynamisch) | `payroll/payroll.mjs:242` |
| inkoop, klanten, scherm | `lijktPrive`, `WOORDTOETS` | `inkoop/inkoop.mjs:9`, `klanten/nieuw.mjs:15`, `scherm/kern.mjs:8` |
| scherm | `priveGesprek` | `scherm/routes.mjs:21` |
| hr, orders, klanten, offboarding | `werkdagenTussen` | `hr/cijfers.mjs:10`, `orders/orders.mjs:27`, `klanten/inkoop.mjs:10`, `offboarding/kern.mjs:13` |
| groei, learning, kantoor, werk, salesapp, server | `vraagClaudeCli` als centrale AI-aanroep | `groei/leren.mjs:235`, `groei/rapport.mjs:195`, `learning/stof.mjs:212`, `kantoor/tips.mjs:302`, `kantoor/offerte-binnen.mjs:16`, `kantoor/prijsaanvraag.mjs:24`, `werk/projecten.mjs:258`, `werk/routes.mjs:114`, `werk/troubleshoot.mjs:139`, `salesapp/routes.mjs:29`, `server.mjs:67`, `server.mjs:1941` |
| salesapp | De stapel via `mail.route` | `server.mjs:1001` |
| home, sectie, volgende | De stapel en de teller via `/api/v1/concepten` | `portaal/portaal.js:166`, `sectie/sectie.mjs:163`, `volgende/volgende.mjs:39` |
| offertes (Sales) | Verstuur vanuit het offertescherm | `sales/schermen.js:2104-2116` |
| scripts | `SLEUTELS` en de schakelaars | `scripts/mail.mjs:99` |
| kantoor-motor | `meldingWijziging` uit `mail/offertewijziging.mjs`: de secretaris meldt een uitgevoerde offertewijziging (MLW-49) | `kantoor/motor.mjs:37`, `kantoor/motor.mjs:1143-1149` |
| kantoor (plan) | Een opdracht noemt `dagUitZin` uit `mail/cc-dagzin.js` voor de dag van een collega; in de code wordt de lezing alleen door `mail/acties.mjs` aangeroepen `[alleen documentatie]` | `docs/module-kantoor-opdracht.md:144`, `mail/acties.mjs:14` |

## Schermen van andere modules die deze functionaliteiten tonen

- Het scherm Concepten in het portaal staat in `portaal/portaal.js:1957-2210` (module home); zie MLW-45.
- Het losse mailvenster `/mail` (`mailclient/scherm.js`, module mail-kern) maakt en bewaart concepten, zet ze in Gmail en verstuurt (`mailclient/scherm.js:202-283`).
- Je wacht op, de werklijst, het gesprek met de knop AI-concept en de tags van de mailacties staan in schermen van mail-kern (`app.js:3436`, `app.js:4115-4121`, `app.js:4203-4215`, `app.js:5560`, `app.js:6065-6104`).
- De handtekening staat in de mailinstellingen van Command (`app.js:4399`, MLK-11).

## Extern

Het script `scripts/concept-meting.mjs` schrijft alleen tellingen naar de console, nooit een onderwerp of tekst (`scripts/concept-meting.mjs:2`, `scripts/concept-meting.mjs:10-17`). De lezing van de dag (MLW-46) roept niets extern aan.

| Dienst | Wat erheen gaat en terugkomt | Vindplaats |
|---|---|---|
| Claude-CLI (abonnement, eigen sleutel of Bedrock via de AI-route) | Prompts met mailtekst (na het privacyfilter); terug JSON met oordeel, tekst of samenvatting; bij de offertewijziging met `sonnet` de klanttekst en de vragen aan de leverancier (MLW-48) | `mail/weging.mjs:86-118`, `mail/offertewijziging.mjs:182` |
| Gmail API, `drafts.send` | Eén concept versturen; teruglezen van de labels | `mail/verstuur.mjs:36`, `mail/verstuur.mjs:47`, `mail/verstuur.mjs:102` |
| Gmail API, `drafts` (get raw, get minimal, DELETE, create) | Verwijder en Herstel | `mail/verwijder.mjs:36`, `mail/verwijder.mjs:54-62` |
| Gmail API via `gmail.mjs` | Concepten lezen, maken, bijwerken; PDF-delen | `mail/stapel.mjs:87`, `mail/stapel.mjs:329`, `mail/naar-gmail.mjs:97` |
| De openbare website | Het logo in de HTML-handtekening | `mail/concepten.mjs:111` |

## Claude (MCP)

De tools staan in `mcp-tools.mjs` (module assistent-en-gesprek) en gebruiken de routes van deze module:

| Tool | Wat | Vindplaats |
|---|---|---|
| `concepten_lezen` | De stapel en de voorstellen, zonder privé en verborgen | `mcp-tools.mjs:122-135` |
| `concept_maken` | Een antwoordconcept maken, vullen en in Gmail zetten; nooit versturen | `mcp-tools.mjs:137-170` |
| `concept_aanpassen` | De tekst van een Gmail-concept (Bewaar) of een voorstel (PATCH) vervangen | `mcp-tools.mjs:172-190` |

Het agent-account mag alleen de routes in `AGENT_ROUTES` (`server.mjs:379-382`).
