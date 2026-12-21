# Routes: chat

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Overzicht van alle mappen: [routes.md](routes.md).

## `chat/routes.mjs`

- `GET /api/chat/:id/scherm` (regel 105)
- `POST /api/chat/:id/scherm` (regel 118)
- `GET /api/chat` (regel 160)
- `POST /api/chat` (regel 170)
- `GET /api/chat/:id` (regel 192)
- `POST /api/chat/:id/koppelbaar` (regel 214)
- `GET /api/chatkoppeling` (regel 231)
- `GET /api/chatkoppeling/:id` (regel 242)
- `POST /api/chat/:id` (regel 257)
