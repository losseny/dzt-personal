# Samenwerking: gegevens

**Module:** [Samenwerking](samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Tabellen

| Tabel | Wat erin staat | Gemaakt in | Gelezen of geschreven door |
|---|---|---|---|
| `release` | Eén rij per release note: `versie` (uniek, patroon `jjjj.mm.dd.n`), `op`, `titel` (3 tot 120 tekens), `punten` (1 tot 8), `voor` (`team` of `eigenaar`), `feedback` (lijst id's van meldingen) | `migraties/1199-releases.sql:9-17` | Geschreven door `nieuweRelease` (`releases/releases.mjs:60`), aangeroepen uit `releases/release.mjs:25` en `kantoor/feedback-claude.mjs:81`. Gelezen door `GET /api/releases` (`releases/releases.mjs:20`, `releases/releases.mjs:23-27`), `POST /api/releases` (`releases/releases.mjs:36`), `releases/release.mjs:27` en `kantoor/feedback.mjs:153` |
| `release_gezien` | Per gebruiker tot welke release hij Wat is er nieuw heeft gezien: `gebruiker_id` (sleutel), `release_id`, `op` | `migraties/1199-releases.sql:19-23` | Geschreven door `POST /api/releases` (`releases/releases.mjs:38-39`); gelezen door `GET /api/releases` (`releases/releases.mjs:26`) |
| `codex_publicatie` | Eén rij per aanvraag van Codex: `branch`, `sha` (uniek), `basis`, `bestanden` (1 tot 40 paden), `titel`, `stand`, de tijdstippen `review_op`, `goedgekeurd_op`, `gepubliceerd_op`, `teruggedraaid_op`, `merge_sha`, `reden`, `aangemaakt` | `migraties/1506-codex-publicatie.sql:6-18` | Geschreven door `scripts/codex.mjs` (`:49`, `:58`, `:73`, `:80`, `:83`, `:91`) en door `POST /api/codexpublicatie` (`codex/publicatie.mjs:41-42`); gelezen door `GET /api/codexpublicatie` (`codex/publicatie.mjs:31-32`) en `scripts/codex.mjs:21`, `scripts/codex.mjs:101` |
| `feature_flag` | De rij `codex.publicatie` | `migraties/1506-codex-publicatie.sql:19-21` | Gelezen door `vlag` in `codex/publicatie.mjs:33` en door `scripts/codex.mjs:63`, `scripts/codex.mjs:99`; geschreven door `scripts/codex.mjs:95` |
| `feedback` | Meldingen van het team (module kantoor-hulp). Migratie 1199 voegt de kolom `uitvoer_op` toe | `migraties/1062-feedback.sql` volgens de inventaris; de kolom in `migraties/1199-releases.sql:25` | Gelezen door `GET /api/releases` voor `jouw` (`releases/releases.mjs:24`) |
| `klant` | De klantnamen (module klanten) | niet nagezocht | Gelezen door `klantInTekst` (`hulp.mjs:28`) bij een release note voor het team (`releases/releases.mjs:55`) |
| `audit_event` | De auditregels | niet nagezocht | Geschreven door `POST /api/codexpublicatie` (`codex/publicatie.mjs:44`, `hulp.mjs:18-20`) |

De standen van `codex_publicatie.stand`: `aangevraagd`, `gereviewd`, `goedgekeurd`, `afgewezen`, `gepubliceerd`, `teruggedraaid`, `mislukt` (`migraties/1506-codex-publicatie.sql:13`).

## Rechten van de rol van de app

- `release`: alleen `SELECT` (`migraties/1199-releases.sql:34-35`). Schrijven kan alleen met de eigenaarsrol.
- `release_gezien`: `SELECT`, `INSERT`, `UPDATE` (`migraties/1199-releases.sql:36`).
- `codex_publicatie`: `SELECT`, `INSERT`, `UPDATE` en het gebruik van de reeks (`migraties/1506-codex-publicatie.sql:22-25`).

## Terugmigratie

- 1199: `migraties/terug/1199-releases.sql:3-5` haalt `feedback.uitvoer_op`, `release_gezien` en `release` weg.
- 1506: in `migraties/terug/` staat geen bestand voor 1506 `[gecontroleerd]`.

## Eenheden en vaste afspraken

- Een versie is `jjjj.mm.dd.n`: de datum in `Europe/Amsterdam` en het volgnummer van die dag (`releases/releases.mjs:57-61`, `migraties/1199-releases.sql:11`).
- Een commit is de volledige hash van veertig hexadecimale tekens (`migraties/1506-codex-publicatie.sql:9-10`, `codex/publicatie.mjs:40`).
- Tijdstippen zijn `timestamptz`; de route en de opdrachtregel tonen ze in `Europe/Amsterdam` (`releases/releases.mjs:12`, `releases/release.mjs:27`).
- Een uitrolvenster is in minuten sinds middernacht, in `Europe/Amsterdam` (`codex/publicatie.mjs:18-22`).
