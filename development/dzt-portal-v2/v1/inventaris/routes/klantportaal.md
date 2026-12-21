# Routes: klantportaal

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Overzicht van alle mappen: [routes.md](routes.md).

## `klantportaal/routes.mjs`

- `GET /api/mijn` (regel 250)
- `GET /api/mijnsysteemdoc/:id` (regel 394)
- `GET /api/mijntekening/:id` (regel 405)
- `GET /api/mijnmodel/:id` (regel 417)
- `GET /api/mijndocument/:id` (regel 429)
- `GET /api/mijnofferte/:id` (regel 443)
- `GET /api/mijnfactuur/:id` (regel 452)
- `POST /api/mijnakkoord` (regel 466)
- `POST /api/mijnwachtwoord` (regel 496)
- `POST /api/mijnvoorkeur` (regel 521)
- `POST /api/mijnvraag` (regel 539)
- `POST /api/mijnreactie` (regel 566)
- `POST /api/zendingen` (regel 606)
- `PUT /api/zending/:id` (regel 616)
- `POST /api/projectkabels/:id` (regel 633)
- `GET /api/klanttoegang` (regel 661)
- `POST /api/klanttoegang` (regel 680)
- `POST /api/klanttoegang/:id/intrekken` (regel 695)
- `POST /api/klanttoegang/:id/afmelden` (regel 710)
- `POST /api/klanttoegang/:id/uitnodiging` (regel 721)
- `POST /api/klanttoegang/:id/uitnodigingmail` (regel 731)
