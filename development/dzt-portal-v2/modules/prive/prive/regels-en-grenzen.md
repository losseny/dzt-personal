# Privé: regels en harde grenzen

**Module:** [Privé](prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Het slot van de eigenaar

- Elk onderdeel heeft een poort: recht `cc.eigenaar` én het e-mailadres van de eigenaar, plus de schakelaar van het onderdeel; anders
  404 `onbekend` (`fit/routes.mjs:17`, `fit/routes.mjs:22-24`, `verbouwing/routes.mjs:40`, `groei/routes.mjs:64`, `groei/leren.mjs:516`,
  `financien/routes.mjs:93`, `strategie/routes.mjs:20`). Strategie heeft geen schakelaar.
- De agent nooit: `AGENT_NOOIT` (`server.mjs:389-393`); de MCP-tools van deze module alleen in de lokale stdio-MCP van de eigenaar
  (`mcp.mjs:271-274`, `mcp-tools.mjs:438`, `mcp-tools.mjs:539`, `mcp-tools.mjs:569`).
- Op het portaal alleen Strategie en Financiën kort (`server.mjs:287`, `server.mjs:305`).

## Tweede slot: RLS in de database

- `personal_fit`, `personal_verbouwing` en `personal_groei` hebben FORCE RLS op `owner_id`, met de context `fit.owner_id`,
  `verbouwing.owner_id` of `groei.owner_id` die de code per transactie zet (`migraties/502-fit.sql:140-148`,
  `migraties/602-verbouwing.sql:45-54`, `migraties/605-groei.sql:62-63`; `fit/opslag.mjs:25`, `verbouwing/routes.mjs:41`,
  `groei/routes.mjs:65`, `groei/leren.mjs:381`, `groei/rapport.mjs:98`).
- Fit weigert te werken als de databaserol superuser is of RLS mag omzeilen (`fit/opslag.mjs:23-24`, `migraties/502-fit.sql:149-151`).
- Fit werkt in een eigen transactie per handeling, los van de mutatielaag van de server, met korte klokken (verbinden 5 s, statement
  2,5 s, lock 1,5 s) (`fit/opslag.mjs:2`, `fit/opslag.mjs:14`, `fit/opslag.mjs:20-22`).
- `finance` en `strategie_*` hebben geen RLS; de bescherming zit in de routes en, bij Strategie, in de rechten van de rol van de app:
  documenten en adviseurs alleen lezen, vragen zonder DELETE (`migraties/1297-strategie.sql:48-53`).

## Geen bon en geen audit met privé-inhoud

- Fit, Verbouwing, Groei, leren en de historie van Financiën staan in `ZONDER_BON`; de vraag over een leerstuk ook
  (`server.mjs:1112-1116`, `server.mjs:1137`).
- Fit, Verbouwing en Groei schrijven geen `audit_event` (`fit/routes.mjs:8`, `verbouwing/routes.mjs:8`, `groei/routes.mjs:10`;
  `migraties/602-verbouwing.sql:6`, `migraties/605-groei.sql:7`). Leren schrijft ook geen audit (`groei/leren.mjs:14`).
- Financiën schrijft audit zonder bedragen: `financien.instelling` (veldnamen), `financien.begroting` (aantal), `financien.poort`,
  `financien.terugkerend`, `financien.historie` (tellingen en sha256) (`financien/routes.mjs:134`, `153`, `159`, `165`, `205`).
- Strategie schrijft `strategie.nieuw` en `strategie.wijzig` met ids, veldnamen en status, nooit de inhoud (`strategie/routes.mjs:9`,
  `strategie/routes.mjs:59`, `strategie/routes.mjs:76`).

## Idempotentie en botsingen

- Een nieuwe kaart of stap draagt een uuid van het toestel; dubbel opslaan blijft één (`verbouwing/routes.mjs:150`, `groei/routes.mjs:92`).
- Een afvinkactie in Fit heeft een eigen `command_id`; herhaling geeft het eerste antwoord (`fit/opslag.mjs:86-91`).
- Een strategievraag heeft een `opdracht_id` (`strategie/routes.mjs:49-52`); een vraag over een leerstuk gebruikt de Idempotency-Key als
  sleutel van de rij (`groei/leren.mjs:591-593`).
- Wijzigen vraagt `row_version` of `version`, behalve het vinken van één punt in Groei (vaste stand) en de instellingen van Financiën
  (`groei/routes.mjs:210-211`, `financien/routes.mjs:133`).

## Privacy naar buiten

- Logregels alleen met codes en tellingen, nooit tekst, titels, adressen of bedragen (`fit/routes.mjs:10`, `fit/coach.mjs:10`,
  `verbouwing/routes.mjs:10`, `financien/routes.mjs:4`, `server.mjs:2241`, `server.mjs:2248`).
- Naar een model: de leerbatch krijgt nooit iets over de eigenaar uit `personal_groei` (`groei/leren.mjs:7-10`); de vraag over een stuk
  alleen het stuk en eerdere vragen over dat stuk (`groei/leren.mjs:373-376`); het rapport wel reflecties, kompas, doelen, gewoontes en
  actiecodes (`groei/rapport.mjs:1-8`, `groei/rapport.mjs:80-93`). Fit, Verbouwing, Financiën en Strategie sturen niets naar een model
  (`fit/coachkern.mjs:5`, `financien/routes.mjs:4`, `strategie/routes.mjs:4`).
- De push van de coach toont op het vergrendelscherm geen naam, plek of meting (`fit/coachkern.mjs:217-227`); de push van het rapport
  heeft geen inhoud (`groei/rapport.mjs:240-242`).
- De cijfers van Financiën en Leren vandaag komen niet in de lokale kopie op het toestel (`financien/scherm.js:5`, `app.js:9664`).

## Back-up

- `personal_fit`, `personal_verbouwing` en `personal_groei` gaan niet mee in de bedrijfsdump; elk krijgt een eigen lokale dump met RLS
  (`backup.mjs:135-158`, module Uitrol en bewaking).
- `finance` gaat wel mee in de bedrijfsback-up (`migraties/941-financien.sql:6`). Voor `strategie_*` is geen uitzondering gevonden
  [onbekend of dat bedoeld is].
