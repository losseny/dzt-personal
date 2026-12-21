# Routes: inkoop

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Overzicht van alle mappen: [routes.md](routes.md).

## `inkoop/inkoop.mjs`

- `GET /api/inkoop` (regel 245)
- `GET /api/inkoopproject/:id` (regel 255)
- `POST /api/inkoopproject` (regel 264)
- `POST /api/inkoopexact` (regel 277)
- `POST /api/inkoop/:id/velden` (regel 287)
- `POST /api/inkoop/:id/iban` (regel 311)
- `POST /api/inkoopbetalen` (regel 322)
- `POST /api/inkoopbatch` (regel 337)
- `POST /api/inkoopverversen` (regel 367)
- `POST /api/inkoop/:id/pdf` (regel 381)
- `POST /api/inkoop/:id/status` (regel 392)
- `GET /api/inkoop/:id/bijlage` (regel 415)
