# MKT-12 Cijfers en link na publicatie

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een gepubliceerde post de link naar LinkedIn en de cijfers met de hand invullen: impressions, bereik, reacties, comments, gedeeld, opgeslagen, kliks, profielbezoeken en nieuwe volgers.
- **Stand in v1:** aan, achter de flag `marketing` (MKT-01). `[gecontroleerd]`.
- **Wie:** iedereen in Marketing (`veldenBij` maakt geen verschil bij `gepubliceerd`, `marketing/kern.mjs:33`).
- **Schermen:** de velden Link naar de post en Cijfers op `/marketing#post/<id>`, alleen bij `gepubliceerd` (`marketing/scherm.js:238`, `marketing/scherm.js:167-168`).
- **Routes, functie of taak:** `PUT /api/marketing/:id` (`marketing/routes.mjs:91-104`).
- **Regels:** bij `gepubliceerd` zijn alleen `CIJFERS` en `post_url` te wijzigen (`marketing/kern.mjs:12`, `marketing/kern.mjs:33`). Een cijfer is leeg of een heel getal van 0 tot 2147483647 (`marketing/kern.mjs:41`, `marketing/kern.mjs:61`). De link moet naar linkedin.com gaan (`marketing/kern.mjs:42`, `marketing/kern.mjs:60`; database: `migraties/1160-marketing.sql:39`). Leeg betekent nog niet ingevuld (`migraties/1160-marketing.sql:41`, `marketing/scherm.js:115`). Er is geen koppeling die de cijfers ophaalt (`marketing/routes.mjs:8-9`).
- **Gegevens:** schrijft `marketing_post` (de negen cijferkolommen, `post_url`).
- **Toets:** `marketing/toets.mjs:159`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `CIJFERS`, `isGetal`, `isLinkedin` | `marketing/kern.mjs:12`, `marketing/kern.mjs:41`, `marketing/kern.mjs:42` |
