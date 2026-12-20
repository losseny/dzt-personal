# Routes: urenapp

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Overzicht van alle mappen: [routes.md](routes.md).

## `urenapp/routes.mjs`

- `POST /api/urenstuk` (regel 112)
- `GET /api/urentaken` (regel 163)
- `GET /api/urenkopie` (regel 176)
- `POST /api/urenkopie` (regel 177)
- `DELETE /api/urenstuk/:id` (regel 192)
- `GET /api/urenrapport` (regel 201)
- `POST /api/urenzeg` (regel 284)
- `GET /api/urenbij` (regel 308)
- `POST /api/urenbij` (regel 310)
- `POST /api/urenklaar` (regel 317)
- `GET /api/urenoffline` (regel 341)
- `GET /api/urenreis` (regel 342)
- `POST /api/urenreis` (regel 371)
- `POST /api/urenplek` (regel 413)
- `GET /api/urenpush` (regel 430)
- `POST /api/urenpush` (regel 436)
