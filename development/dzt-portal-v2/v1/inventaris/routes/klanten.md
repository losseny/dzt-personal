# Routes: klanten

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Overzicht van alle mappen: [routes.md](routes.md).

## `klanten/documenten.mjs`

- `GET /api/klanten/:id/documenten` (regel 55)
- `POST /api/documenten` (regel 60)
- `GET /api/documenten/:id/pdf` (regel 79)
- `DELETE /api/documenten/:id` (regel 85)

## `klanten/nieuw.mjs`

- `GET /api/nieuweklant` (regel 127)
- `POST /api/nieuweklant` (regel 140)
- `POST /api/nieuweklantnee` (regel 184)

## `klanten/routes.mjs`

- `GET /api/klanten` (regel 240)
- `GET /api/klanten/:id` (regel 276)
- `GET /api/klanten/:id/logo` (regel 375)
- `POST /api/klanten/:id/samenvoegen` (regel 383)
- `POST /api/klanten/:id/profiel` (regel 392)
- `POST /api/werkklant/:id/technisch` (regel 399)
- `POST /api/klanten/:id/contact` (regel 406)
- `GET /api/klanten/:id/contact` (regel 417)

## `klanten/team.mjs`

- `GET /api/werkklanten` (regel 91)
- `GET /api/werkklant/:id` (regel 110)
- `GET /api/werkklant/:id/feiten` (regel 208)
- `GET /api/werkklant/:id/document` (regel 242)
- `POST /api/werkklant/:id/documentzicht` (regel 266)
- `POST /api/werkklant/:id/documenthtml` (regel 275)
- `GET /api/werkklant/:id/logo` (regel 297)
