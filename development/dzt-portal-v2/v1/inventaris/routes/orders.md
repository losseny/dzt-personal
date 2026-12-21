# Routes: orders

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Overzicht van alle mappen: [routes.md](routes.md).

## `orders/orders.mjs`

- `GET /api/orders` (regel 275)
- `POST /api/orders/:id/po` (regel 351)
- `POST /api/orders/:id/project` (regel 374)
- `POST /api/orders/:id/inkooptaken` (regel 389)
- `POST /api/orderinkoop/:id/ongedaan` (regel 403)
