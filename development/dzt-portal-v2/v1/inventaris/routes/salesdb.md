# Routes: salesdb

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Overzicht van alle mappen: [routes.md](routes.md).

## `salesdb/kansen.mjs`

- `GET /api/kansen` (regel 278)
- `GET /api/kansen/:id` (regel 296)
- `POST /api/kansen` (regel 307)
- `PUT /api/kansen/:id` (regel 312)
- `POST /api/kansen/:id/contact` (regel 318)
- `POST /api/kansen/:id/actie` (regel 319)
- `POST /api/kansen/:id/notitie` (regel 320)
- `GET /api/kansklanten` (regel 332)
