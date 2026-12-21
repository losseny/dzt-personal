# Routes: groei

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Overzicht van alle mappen: [routes.md](routes.md).

## `groei/leren.mjs`

- `GET /api/leren` (regel 568)
- `GET /api/leren/:id` (regel 571)
- `POST /api/leren/:id/vraag` (regel 583)
- `GET /api/leren/:id/werkblok` (regel 607)
- `POST /api/leren/:id/werkblok` (regel 611)
- `GET /api/lerenkort` (regel 620)
- `POST /api/leren` (regel 626)

## `groei/rapport.mjs`

- `GET /api/groeirapport` (regel 252)

## `groei/routes.mjs`

- `GET /api/groei` (regel 97)
- `POST /api/groei` (regel 113)
