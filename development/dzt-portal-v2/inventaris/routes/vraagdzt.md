# Routes: vraagdzt

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Overzicht van alle mappen: [routes.md](routes.md).

## `vraagdzt/vraag.mjs`

- `POST /api/vraagdzt` (regel 112)
- `POST /api/vraagdzt/:id/ai` (regel 130)
- `POST /api/vraagdztduim` (regel 149)
- `GET /api/vraagdztregels` (regel 162)
- `POST /api/vraagdztregel` (regel 178)
- `GET /api/vraagdztboom` (regel 191)
- `GET /api/werk/:id/weten` (regel 204)
