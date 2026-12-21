# Care: koppelingen

**Module:** [Care](care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wat Care van andere modules gebruikt

| Module | Wat | Vindplaats |
|---|---|---|
| server | Het inhaken van de routes, de taken, de statische paden, de sloten per host, `EIGENAAR`, `GELD_RECHT` en de relay | `server.mjs:60`, `server.mjs:136`, `server.mjs:144`, `server.mjs:267-268`, `server.mjs:300`, `server.mjs:316`, `server.mjs:322`, `server.mjs:650`, `server.mjs:965-966`, `server.mjs:1229`, `server.mjs:1760-1764` |
| server (`hulp.mjs`) | `audit`, `eis`, `isDatum`, `isEmail`, `isId`, `mag`, `tekst`, `vlag`, `klantInTekst` | `care.mjs:9`, `care/rapport.mjs:22`, `care/ronde.mjs:12` |
| facturen | `UREN_VANAF`, `BTW_BP`, `bedragVan`; de factuur-PDF (`maakPdf`, `ASSETS`, `POPPINS`) | `care.mjs:12`, `care/rapport.mjs:23-24` |
| offertes | `leesPdf` voor het voorstel uit de offerte | `care.mjs:13` |
| service | `TEAM`, `maakTicket`, `SCHRIJVER_VLAG` | `care.mjs:11`, `care/rapport.mjs:26-27`, `care/ronde.mjs:15-16` |
| klantportaal | `PORTAAL` (adres van My DZT) en `maakMail` voor de klaar-mail en de welkomstmail | `care/rapport.mjs:25` |
| mail-weging-en-concepten, mail-kern | `maakConcepten` en `metTransactie` voor de mailvoorstellen van de reis | `care/ronde.mjs:13-14` |
| achtergrond-en-ai | `elke` en `vraagClaudeCli` | `server.mjs:2176`, `server.mjs:2186`, `server.mjs:2200` |
| schil | `h`, `vul`, `toast`, `api` en de stijl `dzt-app.css` voor `/carerapport` | `care/rapport.html:5-6`, `care/rapport-scherm.js:4` |

## Wat andere modules van Care gebruiken

| Module | Wat | Vindplaats |
|---|---|---|
| facturen | Sales, Facturen, sectie Care-contracten met het venster en de knop Voorstel; Geld leest `GET /api/care`; uren van een Care-project uit het urenvoorstel; annuleren maakt een termijn vrij | `sales/schermen.js:1478`, `sales/schermen.js:1547`, `sales/schermen.js:1830-1891`, `sales/schermen.js:1048`, `facturen.mjs:180`, `facturen.mjs:545`, `facturen.mjs:702` |
| offertes | Het contract bij akkoord via `careContract`; het akkoordvenster leest het team uit `GET /api/carerapporten` | `server.mjs:924`, `sales.mjs:320-330`, `sales/schermen.js:203-229` |
| home | Het doorloopmenu Care-klant maken op `#caremaken/<project>` | `portaal/portaal.js:1511-1576`, `portaal/portaal.js:2802` |
| command, klanten | De klantkaart: blok Care-reis met de rapporten; de gouden rand en het label Care | `app.js:9012-9035`, `app.js:9120-9128` |
| klanten | Telling en lijst van contracten op de klantkaart en voor het team | `klanten/reis.mjs:69`, `klanten/routes.mjs:291`, `klanten/team.mjs:118`, `klanten/team.mjs:213` |
| klantportaal | Contracten met verbruik (`careUren`), `CONTACT` als supportgegevens, de keuze per maand of kwartaal door de klant, documenten met bron `care`, een democontract | `klantportaal/routes.mjs:17`, `klantportaal/routes.mjs:198`, `klantportaal/routes.mjs:290-295`, `klantportaal/routes.mjs:309`, `klantportaal/routes.mjs:521-528`, `klantportaal/demo.mjs:95` |
| regels-en-ketens | De regel `care_verloopt` (contract loopt af zonder vervolg) en de regel `care_moment` met de rij `contract` | `regels/routes.mjs:25-38`, `regels/kern.mjs:65-82`, `regels/kern.mjs:147-157` |
| vandaag-en-dag | Open: een rij Care factureren uit `GET /api/care` | `vandaag/open.mjs:374`, `vandaag/open.mjs:397`, `vandaag/open.mjs:545` |
| service | `CARE_SQL` (Care bovenaan, ook via de integrator), `KORT_SQL` bij escalatie, het lopende contract bij een ticket via `periodes` en `verdeling`, terugkerende tickets met `care_contract_id`, sorteren met `careEerst` | `werk/kern.mjs:17`, `werk/escalatie.mjs:41`, `werk/routes.mjs:11`, `werk/routes.mjs:340-346`, `werk/routes.mjs:153`, `werk/terugkerend.mjs:39`, `werk/scherm.js:193`, `werk/scherm.js:4911` |
| beveiliging | De techneut van een contract | `beveiliging/bot.mjs:129` |
| kantoor-motor | Tips over contracten | `kantoor/tips.mjs:57` |
| orders-en-po | Of een klant Care heeft | `orders/orders.mjs:201` |
| harvest-en-overstap | Care-projecten zonder contract | `overstap.mjs:43` |
| mail-kern | `HANDTEKENING_PLEK` in `bouwBericht` | `gmail.mjs:19`, `gmail.mjs:102` |
| uitrol-en-bewaking | Een proef met een Care-contract en rapport | `scripts/proef.mjs:104-119` |
| triage (service) | Een trigger kijkt of een klant een contract heeft | `migraties/1456-triage-filter.sql:13` |

Deze aanroepen zijn alleen op de genoemde regels gelezen; wat ze verder doen, beschrijft de module zelf.

## Extern

| Wat | Richting | Vindplaats |
|---|---|---|
| De Workspace-relay (SMTP) voor de klaar-mail en de welkomstmail; geheim `smtp-relay` (waarde niet gelezen) | uit | `server.mjs:1760-1764`, `care/rapport.mjs:490` |
| Het model via `vraagClaudeCli` (`sonnet`) voor de tekst | uit en terug | `server.mjs:2200` |
| Chrome via `maakPdf` voor de PDF | lokaal | `care/rapport.mjs:23`, `care/rapport.mjs:600` |
| Het logo op `mijn.dztechnologies.dev` en een link naar de website in de onboardingmail | in de mail | `care/onboardingmail.mjs:10`, `care/onboardingmail.mjs:42` |
| Gmail: het mailvoorstel van de reis staat in DZT Mail; versturen gaat via de module mail | geen directe aanroep | `care/ronde.mjs:75-83` |

## Claude (MCP)

Geen MCP-tool van deze module gevonden in [inventaris/mcp-tools.md](../../../inventaris/mcp-tools.md).
