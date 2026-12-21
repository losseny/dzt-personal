# MKT-01 Toegang tot Marketing

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bepaalt wie de contentagenda ziet. Voor iedereen anders bestaat Marketing niet: elke route geeft 404 `onbekend`.
- **Stand in v1:** achter de flag `marketing` (beginwaarde false, `migraties/1160-marketing.sql:76-78`). Staat de flag uit, dan bestaat de module voor niemand, ook niet voor de eigenaar (`marketing/routes.mjs:26`). `[gecontroleerd]`.
- **Wie:** de eigenaar (`isFitEigenaar`: recht `cc.eigenaar` en e-mail gelijk aan `EIGENAAR`, `fit/routes.mjs:17`); de rol `marketing`; elk account in `marketing_lid` (`marketing/routes.mjs:25-29`). Nooit het agent-account (`marketing/routes.mjs:26`).
- **Schermen:** `/marketing` en `/marketing.js` (`server.mjs:1235`); bij een 404 toont het scherm dat Marketing voor dit account niet aanstaat (`marketing/scherm.js:300-301`).
- **Routes, functie of taak:** `magMarketing` (`marketing/routes.mjs:25`) is de ene plek voor de toegang; elke route roept `poort` aan (`marketing/routes.mjs:33`). Pilaren, leden en video's vragen daarnaast `alleenBaas`: de eigenaar en niet de agent, anders 403 (`marketing/routes.mjs:32`, `marketing/routes.mjs:34`). `GET /api/ik` geeft `marketing: true` aan wie erin mag (`server.mjs:668`).
- **Regels:** op het portaal-adres staan de paden `marketing`, `marketingbeeld`, `marketingpilaren` en `marketingleden` in `PORTAAL_PAD` en `/marketing` in `PORTAAL_SCHIL` (`server.mjs:267-268`); `GET /api/marketingvideo` staat daar alleen in de lijst van de eigenaar (`server.mjs:285`). Op welke andere adressen Marketing bereikbaar is, is niet nagelopen `[onbekend]`.
- **Gegevens:** leest `marketing_lid`, `feature_flag` (via `vlag`), `gebruiker`.
- **Toets:** `marketing/toets.mjs:77` (de schakelaar), `marketing/toets.mjs:82` (wie erin mag), `marketing/toets.mjs:178` (een lid dat eruit gaat).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `magMarketing`, `poort`, `alleenBaas`, `baas`, `VLAG` | `marketing/routes.mjs:25`, `marketing/routes.mjs:33`, `marketing/routes.mjs:34`, `marketing/routes.mjs:32`, `marketing/routes.mjs:19` |
| `isFitEigenaar` | `fit/routes.mjs:17` |
