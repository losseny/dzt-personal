# Routes: learning

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Overzicht van alle mappen: [routes.md](routes.md).

## `learning/kennis-aanpassen.mjs`

- `POST /api/learningkennisaanpassen` (regel 143)

## `learning/kennis.mjs`

- `GET /api/learningkennis` (regel 374)
- `POST /api/learningkennisschrijf` (regel 379)
- `GET /api/learningkennisbeeld` (regel 397)
- `POST /api/learningkennisvraag` (regel 406)
- `GET /api/learningkennisexport` (regel 428)
- `GET /api/learningkennisbijlagen` (regel 457)
- `GET /api/learningkennisbijlage` (regel 464)
- `POST /api/learningkennisbijlage` (regel 474)
- `POST /api/learningkennisbijlage/:id/vervallen` (regel 497)

## `learning/routes.mjs`

- `GET /api/learning` (regel 267)
- `GET /api/learning/:id` (regel 274)
- `GET /api/learningals/:id` (regel 289)
- `GET /api/learningstagepdf` (regel 308)
- `GET /api/learningstagepdf/:id` (regel 314)
- `GET /api/learningfoto/:id` (regel 327)
- `GET /api/learningstatus` (regel 336)
- `POST /api/learning/:id/vraag` (regel 345)
- `GET /api/learningpush` (regel 372)
- `POST /api/learningpush` (regel 379)
- `POST /api/learning` (regel 401)
