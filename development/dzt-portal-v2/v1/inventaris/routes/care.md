# Routes: care

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Overzicht van alle mappen: [routes.md](routes.md).

## `care/rapport.mjs`

- `GET /api/carerapporten` (regel 504)
- `GET /api/carerapporten/:id` (regel 517)
- `POST /api/carerapporten/:id/verstuur` (regel 522)
- `GET /api/carecontract/:id/welkom` (regel 531)
- `POST /api/carecontract/:id/welkom` (regel 541)
- `GET /api/carerapporten/:id/pdf` (regel 550)
- `POST /api/carerapporten` (regel 559)
- `PUT /api/carerapporten/:id` (regel 571)
- `POST /api/carerapporten/:id/gecontroleerd` (regel 585)
- `POST /api/carerapporten/:id/goedkeuren` (regel 598)
- `POST /api/carerapporten/:id/heropen` (regel 626)
- `POST /api/carerapporten/:id/contract` (regel 635)
