# Routes: dag

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Overzicht van alle mappen: [routes.md](routes.md).

## `dag/routes.mjs`

- `POST /api/meetingvoorbereiding` (regel 614)
- `GET /api/meetingvoorbereiding` (regel 662)
- `GET /api/klantbriefing/:id` (regel 682)
- `GET /api/meeting` (regel 692)
- `POST /api/meeting` (regel 697)
- `GET /api/denktank` (regel 716)
- `GET /api/reis` (regel 730)
- `GET /api/reisbijlage` (regel 765)
- `GET /api/qr` (regel 792)
- `GET /api/lijst` (regel 824)
- `GET /api/moment` (regel 850)
- `GET /api/overzicht` (regel 866)
- `GET /api/dagtitels` (regel 953)
- `GET /api/routesteller` (regel 963)
- `GET /api/tegel` (regel 973)
- `POST /api/onderweg` (regel 998)
- `POST /api/afstand` (regel 1026)
- `POST /api/naarhuis` (regel 1052)
- `GET /api/dag` (regel 1083)
- `POST /api/voorbereiding` (regel 1152)
