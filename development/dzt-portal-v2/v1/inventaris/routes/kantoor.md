# Routes: kantoor

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Overzicht van alle mappen: [routes.md](routes.md).

## `kantoor/dashboardkeuze.mjs`

- `GET /api/dashboardkeuze` (regel 38)
- `POST /api/dashboardkeuze` (regel 51)

## `kantoor/dossier.mjs`

- `GET /api/offertes/:id/dossier` (regel 215)
- `POST /api/offertes/:id/dossier` (regel 221)

## `kantoor/feedback.mjs`

- `GET /api/feedback` (regel 159)
- `POST /api/feedback` (regel 194)
- `POST /api/feedbackstand` (regel 259)
- `POST /api/feedbackantwoord` (regel 291)
- `GET /api/feedbackbeeld` (regel 302)

## `kantoor/routes.mjs`

- `GET /api/kantoor` (regel 333)
- `POST /api/kantoor` (regel 495)

## `kantoor/tips.mjs`

- `GET /api/boardtips` (regel 418)
- `POST /api/boardtips` (regel 419)

## `kantoor/vraag.mjs`

- `GET /api/vraag` (regel 151)
- `POST /api/vraag` (regel 159)
