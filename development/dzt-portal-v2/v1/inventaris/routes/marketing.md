# Routes: marketing

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Overzicht van alle mappen: [routes.md](routes.md).

## `marketing/routes.mjs`

- `GET /api/marketingvideo` (regel 68)
- `GET /api/marketing` (regel 69)
- `POST /api/marketing` (regel 77)
- `GET /api/marketing/:id` (regel 90)
- `PUT /api/marketing/:id` (regel 91)
- `POST /api/marketing/:id/status` (regel 106)
- `DELETE /api/marketing/:id` (regel 127)
- `POST /api/marketing/:id/beeld` (regel 137)
- `GET /api/marketingbeeld/:id` (regel 150)
- `DELETE /api/marketingbeeld/:id` (regel 156)
- `POST /api/marketingpilaren` (regel 167)
- `PUT /api/marketingpilaren/:id` (regel 174)
- `GET /api/marketingleden` (regel 182)
- `POST /api/marketingleden` (regel 188)
