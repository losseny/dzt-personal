# Marketing en content: gegevens

**Module:** [Marketing en content](marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `marketing_post` | Eén post: titel, hook, tekst, notities, eerste comment, pilaar, segmenten, taal, visual, auteur, status, `gepland_op`, opmerking van de eigenaar, `post_url`, `gepubliceerd_op`, negen cijfers, `notion_id`, `gemaakt_door`, `row_version` | `migraties/1160-marketing.sql:25-58`; kolom `notities` in `migraties/1163-marketing-notities.sql:4` | `marketing/routes.mjs` (lezen, schrijven, verwijderen), `marketing/import.mjs` (schrijven), `sectie/sectie.mjs:136` (via `GET /api/marketing`) |
| `marketing_pilaar` | Naam (uniek), actief, `notion_id` | `migraties/1160-marketing.sql:18-23` | `marketing/routes.mjs`, `marketing/import.mjs` |
| `marketing_lid` | Wie van het team in Marketing werkt, wie dat zette en sinds wanneer | `migraties/1160-marketing.sql:12-16` | `marketing/routes.mjs` |
| `marketing_beeld` | Afbeelding bij een post als `bytea`, type JPEG of PNG, wie hem toevoegde; gaat mee bij het verwijderen van de post | `migraties/1160-marketing.sql:60-68` | `marketing/routes.mjs`, `marketing/import.mjs` |
| `content_item` | Eén video: eigenaar, titel, soort, `bytes`, `ontvangen`, status, `seconden`, `woorden`, `knippen`, `te_renderen`, `renders`, `bron_weg`, `fout_code`, `vertaling`, `vertaal_status`, `row_version` | `migraties/1141-content.sql:5-24`; `vertaling` en `vertaal_status` in `migraties/1142-content-vertaling.sql:3-5` | `content/routes.mjs` (routes, ruwe kant en ronde) |
| `gebruiker` | Accounts; de rol `marketing` kwam erbij | `migraties/001-basis.sql`; rol in `migraties/1160-marketing.sql:8-9` | gelezen door `marketing/routes.mjs`, `marketing/import.mjs`, `scripts/marketing.mjs` |
| `inbox` | Meldingen; soort `post` en app `marketing` kwamen erbij | `migraties/1080-inbox.sql:5`; `migraties/1160-marketing.sql:71-74` | geschreven via `inbox_meld` door `marketing/routes.mjs:50-51` |
| `feature_flag` | De flags `marketing` en `content` | `migraties/1160-marketing.sql:76-78`, `migraties/1141-content.sql:26-28` | via `vlag` (`marketing/routes.mjs:26`, `content/routes.mjs:39`, `server.mjs:661`) |
| `audit_event` | De audit-acties van Marketing (zie [regels en grenzen](regels-en-grenzen.md)) | `migraties/004-audit-en-idempotentie.sql:3` | via `audit` in `marketing/routes.mjs` |

**Rechten in de database.** De rol `dzt_uren` mag op `marketing_lid` en `marketing_beeld` lezen, toevoegen en verwijderen; op `marketing_pilaar` lezen, toevoegen en wijzigen; op `marketing_post` alles (`migraties/1160-marketing.sql:80-86`). Op `content_item` alles (`migraties/1141-content.sql:30-34`).

**Buiten de database.** De video's van de Content Hub staan op schijf in `<DZT_CONTENT>/<id>/`: `bron.<soort>`, per render `<sleutel>.mp4` en `<sleutel>.ass`, tijdelijk `geluid.ogg` en bij lokaal uitschrijven de map `lokaal` (`content/routes.mjs:23`, `content/routes.mjs:29-30`, `content/media.mjs:50`, `content/media.mjs:71`, `content/media.mjs:86-90`; commentaar `migraties/1141-content.sql:3`). De video's van Marketing staan in Google Drive en worden alleen gelezen (MKT-17).

## Eenheden en vaste afspraken

- Tijden in een video zijn seconden, afgerond op 3 decimalen (`r3`, `content/kern.mjs:19`); knippen en stukken liggen op een raster van 1/30 s (`content/kern.mjs:11`, `content/kern.mjs:20`). `seconden` is `numeric(9, 3)` (`migraties/1141-content.sql:13`).
- `woorden` is `[{w, s, e}]`, `knippen` is `[{s, e, reden, aan}]`, `renders` is `{"<sleutel>": bytes}` (`migraties/1141-content.sql:14-17`); `vertaling` is een lijst met één Engelse zin per zin uit `zinnen` (`migraties/1142-content-vertaling.sql:4`).
- Groottes in bytes (`content_item.bytes`, `ontvangen`; `marketing_beeld.bytes` met `octet_length` tot 5242880, `migraties/1160-marketing.sql:64`).
- Momenten als `timestamptz`; een datum zonder tijd uit Notion wordt 09:00 in Europe/Amsterdam (`marketing/import.mjs:153-154`). Het scherm toont datums in Europe/Amsterdam (`marketing/scherm.js:45`).
- Cijfers van een post zijn gehele getallen vanaf 0; leeg is nog niet ingevuld (`migraties/1160-marketing.sql:41-50`).
- `status = 'gepubliceerd'` en een gevulde `gepubliceerd_op` gaan altijd samen (`migraties/1160-marketing.sql:56`).
