# Routes: mail

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: een tekst `'METHODE /pad'` gevolgd door `(` of `:` in een `.mjs`-bestand dat geen toets is. Dat is hoe een module een route aanbiedt (`async 'GET /api/x'({ ik }) {`).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Overzicht van alle mappen: [routes.md](routes.md).

## `mail/mailronde.mjs`

- `GET /api/mailronde` (regel 241)
- `POST /api/mailronde/:id/verplaats` (regel 254)

## `mail/regeltabel.mjs`

- `GET /api/mailregels` (regel 109)
- `POST /api/mailregels` (regel 110)
- `POST /api/mailregels/:id/stand` (regel 121)
- `POST /api/mailregelvolgorde` (regel 129)
- `DELETE /api/mailregels/:id` (regel 141)

## `mail/routes.mjs`

- `GET /mailboxes` (regel 564)
- `POST /mailboxes` (regel 566)
- `POST /mailboxes/:id/oauth/start` (regel 596)
- `GET /gmail/oauth/callback` (regel 606)
- `GET /mailboxes/:id/status` (regel 621)
- `POST /mailboxes/:id/sync` (regel 626)
- `POST /mailboxes/:id/disconnect` (regel 633)
- `GET /push` (regel 636)
- `POST /push` (regel 638)
- `DELETE /push/:id` (regel 647)
- `GET /vangnet` (regel 653)
- `POST /vangnet/vergelijk` (regel 655)
- `GET /werklijst` (regel 657)
- `POST /werkitems/:id/agenda` (regel 659)
- `GET /werkblok` (regel 662)
- `POST /werkblok` (regel 664)
- `POST /werkblok/weg` (regel 667)
- `POST /werkitems/:id` (regel 669)
- `POST /threads/:id/herinnering` (regel 681)
- `POST /threads/:id/werkitems` (regel 688)
- `POST /werkitems/:id/ongedaan` (regel 689)
- `GET /relaties` (regel 690)
- `GET /waiting` (regel 691)
- `GET /inbox` (regel 693)
- `GET /mailboxes/:id/labels` (regel 695)
- `POST /mailboxes/:id/labels` (regel 696)
- `GET /board` (regel 697)
- `GET /threads/:id` (regel 698)
- `POST /threads/:id/projectvoorstel` (regel 701)
- `POST /threads/:id/projectvoorstel/beslis` (regel 706)
- `POST /threads/:id/folder` (regel 714)
- `POST /threads/:id/ai-draft` (regel 718)
- `POST /threads/:id/actions/undo` (regel 737)
- `POST /threads/:id/done` (regel 744)
- `POST /threads/:id/project` (regel 752)
- `POST /threads/:id/time-entries` (regel 753)
- `POST /threads/:id/linear` (regel 754)
- `GET /threads/:id/tickets` (regel 755)
- `POST /threads/:id/read` (regel 756)
- `POST /threads/:id/unread` (regel 760)
- `POST /threads/:id/route` (regel 761)
- `POST /threads/:id/classification` (regel 762)
- `POST /threads/:id/acknowledge` (regel 764)
- `POST /threads/:id/work-items` (regel 766)
- `GET /work-items` (regel 772)
- `POST /work-items/:id/done` (regel 773)
- `GET /concepten` (regel 777)
- `GET /concepten/oud` (regel 797)
- `GET /concepten/zoek` (regel 804)
- `POST /concepten/toon` (regel 820)
- `POST /concepten/verberg` (regel 820)
- `POST /concepten/bewaar` (regel 824)
- `POST /concepten/herschrijf` (regel 824)
- `GET /drafts` (regel 831)
- `POST /drafts` (regel 832)
- `GET /drafts/:id` (regel 833)
- `PATCH /drafts/:id` (regel 834)
- `POST /drafts/:id/signature` (regel 857)
- `POST /drafts/:id/gmail` (regel 859)
- `POST /drafts/:id/discard` (regel 876)
- `GET /signatures` (regel 877)
- `POST /signatures` (regel 878)
- `PATCH /signatures/:id` (regel 879)
- `POST /attachments` (regel 880)
