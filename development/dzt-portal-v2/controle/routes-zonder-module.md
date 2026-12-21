# Controle: routes zonder module

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026). Gemaakt met `scripts/controle.py`; overzicht in [controle.md](controle.md).

Routes in de code: 749. Niet teruggevonden in een module: 50.

Gezocht is op de letterlijke tekst van de route, of op het pad alleen. Een route die anders is opgeschreven telt hier als gemist.


## `content/routes.mjs`

- `POST /api/content/:id/opnieuw`
- `POST /api/content/:id/opruimen`
- `POST /api/content/:id/render`
- `POST /api/content/:id/vertaal`

## `dag/routes.mjs`

- `GET /api/denktank`
- `GET /api/moment`
- `GET /api/qr`
- `GET /api/reis`
- `GET /api/reisbijlage`
- `GET /api/routesteller`
- `GET /api/tegel`
- `POST /api/voorbereiding`

## `fit/routes.mjs`

- `GET /api/fitexport`

## `groei/leren.mjs`

- `GET /api/leren/:id/werkblok`
- `GET /api/lerenkort`
- `POST /api/leren/:id/werkblok`

## `groei/rapport.mjs`

- `GET /api/groeirapport`

## `kantoor/tips.mjs`

- `GET /api/boardtips`
- `POST /api/boardtips`

## `ketens/routes.mjs`

- `GET /api/ketenplan`

## `learning/kennis.mjs`

- `GET /api/learningkennisexport`
- `POST /api/learningkennisbijlage/:id/vervallen`
- `POST /api/learningkennisvraag`

## `learning/routes.mjs`

- `GET /api/learningals/:id`
- `GET /api/learningfoto/:id`
- `GET /api/learningpush`
- `GET /api/learningstagepdf`
- `GET /api/learningstagepdf/:id`
- `POST /api/learningpush`

## `marketing/routes.mjs`

- `DELETE /api/marketingbeeld/:id`
- `GET /api/marketingbeeld/:id`
- `GET /api/marketingleden`
- `GET /api/marketingvideo`
- `POST /api/marketingleden`
- `POST /api/marketingpilaren`
- `PUT /api/marketingpilaren/:id`

## `notion-notities.mjs`

- `GET /api/notionnotities`
- `PUT /api/notionnotities`

## `offboarding/routes.mjs`

- `GET /api/offboarding`
- `POST /api/offboarding`

## `regels/routes.mjs`

- `GET /api/regels`
- `POST /api/regels`

## `scherm/routes.mjs`

- `GET /api/gespreknotities`
- `POST /api/gespreknotities`

## `strategie/routes.mjs`

- `PUT /api/strategie/:id`

## `vandaag/doorzet.mjs`

- `POST /api/doorzetten`

## `verbouwing/routes.mjs`

- `GET /api/verbouwing`
- `POST /api/verbouwing`

## `vraagdzt/vraag.mjs`

- `GET /api/vraagdztboom`
- `GET /api/vraagdztregels`
