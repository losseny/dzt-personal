# Routes: hr

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Overzicht van alle mappen: [routes.md](routes.md).

## `hr/routes.mjs`

- `GET /api/hr` (regel 43)
- `POST /api/hr` (regel 63)
- `GET /api/hr/:id` (regel 77)
- `PUT /api/hr/:id` (regel 87)
- `POST /api/hr/:id/item` (regel 104)
- `PUT /api/hritem/:id` (regel 123)
- `GET /api/hritem/:id/bestand` (regel 141)
