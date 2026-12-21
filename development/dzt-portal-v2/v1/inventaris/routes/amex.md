# Routes: amex

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Overzicht van alle mappen: [routes.md](routes.md).

## `amex/amex.mjs`

- `GET /api/amexmaand` (regel 368)
- `GET /api/amexperioden` (regel 386)
- `POST /api/amexindelen` (regel 404)
- `POST /api/amexvoorstel` (regel 435)
- `POST /api/amexvoorstelnee` (regel 446)
- `GET /api/amexoverzicht` (regel 455)
- `POST /api/amexfleur` (regel 464)
- `GET /api/amexbetaling` (regel 480)
- `POST /api/amexvergoeding` (regel 493)
- `POST /api/amexinstelling` (regel 515)
