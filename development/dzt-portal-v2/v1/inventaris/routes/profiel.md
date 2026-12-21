# Routes: profiel

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Overzicht van alle mappen: [routes.md](routes.md).

## `profiel/routes.mjs`

- `GET /api/profiel` (regel 52)
- `GET /api/profiel/:id` (regel 53)
- `GET /api/profielen` (regel 59)
- `PUT /api/profiel` (regel 66)
- `POST /api/profielfoto` (regel 75)
- `DELETE /api/profielfoto` (regel 87)
- `DELETE /api/profielfoto/:id` (regel 88)
- `GET /api/profielfoto/:id` (regel 90)
