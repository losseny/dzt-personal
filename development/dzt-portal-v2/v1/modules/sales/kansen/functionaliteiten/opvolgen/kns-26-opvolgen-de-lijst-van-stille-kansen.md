# KNS-26 Opvolgen: de lijst van stille kansen

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de kansen in Proposal of Negotiation waar 10 dagen of langer niets op gebeurde, langst stil eerst, met de gekoppelde offerte, een klaarstaand opvolgconcept, een voorbeeld van de vaste opvolgmail en de open offertedossiers.
- **Stand in v1:** achter de flag `cc.opvolgen` (beginwaarde false, `migraties/504-opvolgen.sql:16-17`). Het scherm Opvolgen in Command is op het portaal doorgestuurd naar `/salesapp#vandaag` (`app.js:121`, `app.js:389-390`); op `app.dztechnologies.dev` gaat de eigenaar naar het portaal (`app.js:129-143`, `app.js:6478`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`cc.eigenaar` en het adres van de eigenaar) met de flag `cc.opvolgen` aan; anders 404 (`opvolgen/routes.mjs:25-27`).
- **Schermen:** Command `#opvolgen` (`app.js:8565-8773`, menu `app.js:245`, `app.js:540`, teller `app.js:342`); de stille kansen ook in DZT Sales (Pijplijn, Bord, Stand, Vandaag) via `GET /api/salesapp` (`salesapp/routes.mjs:53`); het Kantoor leest dezelfde lijst (`server.mjs:633`).
- **Routes, functie of taak:** `GET /api/opvolgen` (`opvolgen/routes.mjs:38-63`); `opTeVolgen` (`opvolgen/kern.mjs:56-71`).
- **Regels:** alleen Proposal en Negotiation (`opvolgen/kern.mjs:59`). Stil = dagen sinds het laatste van verzonden, laatste contact en het laatste mailcontact met de klant; zonder een van die datums staat de kans er niet in (`opvolgen/kern.mjs:63-66`, `opvolgen/routes.mjs:51-52`). Drempel `OPVOLGEN_NA_DAGEN` = 10 (`opvolgen/kern.mjs:13`). Tot de vroegste deadline van een open vervolgactie staat de kans er niet in (`opvolgen/routes.mjs:43`, `opvolgen/kern.mjs:60`). Sortering: langst stil, dan grootste waarde, dan naam (`opvolgen/kern.mjs:70`). De gekoppelde offerte en de offertedossiers alleen met `offerte.lezen` (`opvolgen/routes.mjs:46-47`, `opvolgen/routes.mjs:62`). Lukt het lezen van de kansen niet, dan `gelezen: false` en een lege lijst (`opvolgen/routes.mjs:24`, `opvolgen/routes.mjs:53-54`). Het voorbeeld van het concept bevat geen adres (`opvolgen/routes.mjs:58-59`). In Command groepeert het scherm in Net stil, Afgekoeld en Bijna vergeten (vanaf 10, 30 en 90 dagen) (`app.js:8560`).
- **Gegevens:** leest `deal`, `deal_actie`, `deal_opvolging`, `offerte`, `klant`; het laatste mailcontact via de module Klanten (`server.mjs:592`).
- **Toets:** `opvolgen/toets.mjs:15` (kern), `opvolgen/toets.mjs:38` (mailcontact telt mee), `opvolgen/toets.mjs:105` (offerte per kans).
- **Zekerheid:** `[gecontroleerd]`. De teksten in het Command-scherm noemen Notion (zie [verschillen](../../verschillen-documentatie-en-code.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakOpvolgRoutes`, `'GET /api/opvolgen'`, `poort` | `opvolgen/routes.mjs:22`, `opvolgen/routes.mjs:38`, `opvolgen/routes.mjs:25` |
| `opTeVolgen`, `OPVOLGEN_NA_DAGEN`, `STATUSSEN` | `opvolgen/kern.mjs:56`, `opvolgen/kern.mjs:13`, `opvolgen/kern.mjs:14` |
| `toonOpvolgen`, `STILTE` | `app.js:8565`, `app.js:8560` |
