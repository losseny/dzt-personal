# Routes: oplevering

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Overzicht van alle mappen: [routes.md](routes.md).

## `oplevering/akkoord.mjs`

- `GET /api/oplevering/:id/uitnodigingen` (regel 110)
- `POST /api/oplevering/:id/uitnodigen` (regel 122)

## `oplevering/oplevering.mjs`

- `GET /api/oplevering/:id` (regel 301)
- `GET /api/oplevering/:id/pdf` (regel 311)
- `GET /api/projectdocrapport/:id` (regel 321)
- `PUT /api/oplevering/:id/punt` (regel 333)
- `POST /api/oplevering/:id/punten` (regel 351)
- `PUT /api/oplevering/:id` (regel 362)
- `POST /api/oplevering/:id/tekenen` (regel 374)
- `POST /api/oplevering/:id/afronden` (regel 388)
- `POST /api/oplevering/:id/heropen` (regel 395)
