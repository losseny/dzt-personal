# Routes: webofferte

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Overzicht van alle mappen: [routes.md](routes.md).

## `webofferte/link.mjs`

- `POST /api/offertes/:id/links` (regel 90)
- `POST /api/offertelinks/:id/intrek` (regel 101)

## `webofferte/webofferte.mjs`

- `POST /api/offertes/:id/web` (regel 253)
- `POST /api/offertes/:id/webupload` (regel 258)
- `POST /api/webuploads/:id/publiceer` (regel 270)
- `POST /api/offertes/:id/webantwoord` (regel 284)
- `POST /api/offertes/:id/meekijker` (regel 304)
