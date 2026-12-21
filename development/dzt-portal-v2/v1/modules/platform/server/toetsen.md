# Server: toetsen

**Module:** [server](server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De module server heeft geen eigen toetsbestand. De hoofdtoets `toets.mjs` (3108 regels, module toetsen-en-poorten) dekt het grootste deel; daarnaast importeren de moduletoetsen `maakServer` en de hostfuncties uit `server.mjs`. Van `toets.mjs` zijn de koppen van de blokken gelezen en de regels waar hieronder naar gewezen wordt, niet het hele bestand. "In de keten" betekent: het bestand staat in het script `toets:keten` (`package.json:18`).

## Wat de toetsen dekken

| Toetsbestand | In de keten | Wat het van deze module dekt |
|---|---|---|
| `toets.mjs:37-68` (blok FUND-01) | ja | `migreer` en `neemOver`: vanaf een database uit fase 1, opnieuw draaien geeft niets, een gewijzigde toegepaste migratie stopt de start (SRV-44, SRV-46) |
| `toets.mjs:72` (blok FUND-08, database) | ja | de runtime-rol kan audit en rechten niet wijzigen (SRV-37, SRV-43) |
| `toets.mjs:163` | ja | bouwt de server met `maakServer` en nepdiensten (SRV-25) |
| `toets.mjs:226-261` (blok identiteit) | ja | health zonder identiteit en zonder gegevens (`toets.mjs:227-228`), 401 en 403 op `/api/ik` (`toets.mjs:229-230`), `/`, een lettertype en een pad buiten de lijst van lettertypen (`toets.mjs:259-261`) (SRV-04, SRV-09, SRV-10, SRV-11, SRV-17, SRV-26) |
| `toets.mjs:263-270` (blok FUND-04) | ja | een datum buiten 2000 tot en met 2099 geeft 400 (SRV-36) |
| `toets.mjs:288-306` (blok FUND-05) | ja | de idempotentiebon; een POST zonder `Idempotency-Key` geeft 428 (`toets.mjs:306`) (SRV-19) |
| `toets.mjs:331-334` | ja | `GET /api/achtergrond`: alleen de eigenaar, de vorm van het antwoord (SRV-28) |
| `toets.mjs:336` (blok FUND-02) | ja | de rechtenmatrix, waaronder `GET /api/audit` (`toets.mjs:357`) (SRV-31, SRV-32, SRV-33) |
| `toets.mjs:377` (blok gebruikersbeheer) | ja | wijzigen, de koppeling met Access resetten, verwijderen (SRV-32) |
| `toets.mjs:437-443` (blok FUND-08, API) | ja | audit in dezelfde transactie (SRV-19, SRV-37) |
| `toets.mjs:445` (blok CSV) | ja | `csv` (SRV-35) |
| `toets.mjs:1467` | ja | een PDF krijgt geen `content-security-policy` (SRV-18, SRV-22) |
| `toets.mjs:2185` | ja | toegang per persoon: een module uit, nooit aan boven de rol (SRV-32, SRV-39) |
| `toets.mjs:2742-2750` (blok wie) | ja | `maakWie`: lokaal is de eigenaar, met een Cloudflare-kop niet, een onbekende host nooit, zonder AUD `onbereikbaar` (SRV-09) |
| `toets.mjs:2771` (blok Inloggen met Google) | ja | de Google-login via `/auth/`; de limiet van twintig pogingen (`toets.mjs:2884-2886`) (SRV-15, SRV-16) |
| `portaal/toets.mjs:3-17` | ja | `portaalMag` en `portaalEigenaarMag`: wat op het portaal voor iedereen bestaat en wat niet (SRV-07, SRV-13) |
| `urenapp/toets.mjs:45-49` | ja | de Uren-host: `/` is de Uren-schil, andere paden 404, `urenMag` (SRV-07) |
| `urenapp/toets.mjs:395` | ja | `stagiairMag` (SRV-12) |
| `urenapp/toets.mjs:815` | ja | de kop `x-dzt-als` van een ander account (SRV-19) |
| `eigenaarslot/toets.mjs` | ja | het tweede slot van de eigenaar; niet gelezen (SRV-14) |
| `urenmcp/toets.mjs` | ja | de team-MCP; niet gelezen (SRV-08) |
| `adresteller.mjs` | ja | de teller per adres toetst zichzelf; niet gelezen (SRV-06) |
| `werk/toets-partner.mjs`, `marketing/toets.mjs`, `klantportaal/toets.mjs`, `kantoorscherm/toets.mjs` | ja | de rollen met een eigen slot; niet gelezen wat ze precies beweren `[onbekend]` (SRV-12) |
| `werk/toets-service.mjs:14` | ja | importeert `maakServer`, `portaalMag` en `stagiairMag`; volgens `server.mjs:1119` de plek waar acht tickets tegelijk de grens van drie mutaties aan het licht brachten; niet gelezen (SRV-20) |

Met zoeken op de import van `server.mjs` in toetsbestanden (hoofdmap en één map diep) komen 76 bestanden naar voren: bijna elke moduletoets bouwt zijn eigen server met `maakServer`.

## Wat de toetsen niet dekken, voor zover te zien

- Het opstartblok (`server.mjs:1694-2411`) loopt alleen als het proces met `server.mjs` of `herstart.mjs` is gestart (`server.mjs:1694`); een toets importeert het bestand en komt er niet. Daarmee zijn niet gedekt: de volgorde van het starten (SRV-01), de nette afsluiting (SRV-02), de tweede luisteraar (SRV-03), het aansluiten van de teller (SRV-06) en de 85 aanmeldingen van achtergrondtaken met hun intervallen en voorwaarden (SRV-05).
- `GET /api/schakelaars` (SRV-27): geen toets gevonden met zoeken op het pad in `.mjs`- en `.js`-bestanden (alleen `server.mjs` en `app.js`).
- De CSRF-controle (SRV-21): geen blok met die naam in de koppen van `toets.mjs`; zoeken op `vreemde herkomst` en `415` in `toets.mjs` geeft niets.
- De grens op de body (413, `server.mjs:1105`) en de lijst van uitzonderingen (`server.mjs:1621`): geen toets gevonden in `toets.mjs`.
- De koppen in `KOPPEN` (SRV-22): alleen het ontbreken van de CSP op een PDF is getoetst (`toets.mjs:1467`).
- De limiet per IP voor de ingangen buiten de Google-login (webupload, klantlogin, offertelink, opleverakkoord, eigenaarslot): geen toets gevonden in `toets.mjs`; de moduletoetsen zijn niet gelezen `[onbekend]`.
- De wachttijd van 60.000 ms op een beurt (`server.mjs:1129`) en `geschrevenOp` (`server.mjs:1123`): niet gevonden in `toets.mjs`; `urenapp/toets.mjs` is alleen op `x-dzt-als` nagekeken `[onbekend]`.
- `terugMigratie` (SRV-45), `klantInTekst` (SRV-40) en `vrijePoort` (SRV-42) hebben geen eigen toets; ze worden in moduletoetsen gebruikt (zie de functionaliteiten).
- Of de lijsten van paden per host en per rol (`UREN_PAD`, `WERK_PAD`, `PORTAAL_PAD`, `PORTAAL_EIGENAAR_ROUTES`, `STAGIAIR_ROUTES`, `PARTNER_ROUTES`, `AGENT_ROUTES`) overeenkomen met de routes die bestaan, wordt niet als geheel getoetst; `portaal/toets.mjs` toetst een vaste reeks paden.
