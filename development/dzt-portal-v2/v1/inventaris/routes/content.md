# Routes: content

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Overzicht van alle mappen: [routes.md](routes.md).

## `content/routes.mjs`

- `GET /api/content` (regel 49)
- `POST /api/content` (regel 54)
- `GET /api/content/:id` (regel 66)
- `PUT /api/content/:id` (regel 67)
- `POST /api/content/:id/render` (regel 83)
- `POST /api/content/:id/vertaal` (regel 100)
- `POST /api/content/:id/opruimen` (regel 109)
- `POST /api/content/:id/opnieuw` (regel 119)
- `DELETE /api/content/:id` (regel 128)
