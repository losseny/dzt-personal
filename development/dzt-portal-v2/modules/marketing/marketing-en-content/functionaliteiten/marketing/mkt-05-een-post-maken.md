# MKT-05 Een post maken

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een nieuwe post beginnen met een titel en eventueel tekst, hook, eerste comment, notities, pilaar, segmenten, taal, visual, auteur en geplande datum. Hij begint als idee.
- **Stand in v1:** aan, achter de flag `marketing` (MKT-01). `[gecontroleerd]`.
- **Wie:** iedereen die in Marketing mag, ook de rol `marketing` (`server.mjs:348`).
- **Schermen:** `/marketing#nieuw` (knop Nieuwe post, `marketing/scherm.js:63`; formulier `post(null)`, `marketing/scherm.js:149-151`, `marketing/scherm.js:187`).
- **Routes, functie of taak:** `POST /api/marketing` (`marketing/routes.mjs:77-89`).
- **Regels:** de toegestane velden zijn die van de status idee: de inhoud plus `gepland_op` (`marketing/routes.mjs:79`, `marketing/kern.mjs:13`, `marketing/kern.mjs:35`). De titel is verplicht (`marketing/routes.mjs:81`). Zonder auteur wordt de maker de auteur (`marketing/routes.mjs:82`). De pilaar moet bestaan en actief zijn; de auteur moet een actief account zijn dat in Marketing werkt (de eigenaar, de rol `marketing` of een lid) en geen agent (`marketing/routes.mjs:43-49`). De velden keurt `keurVelden` (`marketing/kern.mjs:48-63`): titel 1 tot 200 tekens, hook 500, tekst 6000, eerste comment 1500, notities 20000 (`marketing/kern.mjs:14`); segmenten uit `SEGMENTEN`, ontdubbeld; taal `nl` of `en`; visual uit `VISUALS` (`marketing/kern.mjs:10-11`, `marketing/kern.mjs:56-58`); `gepland_op` als ISO-moment met tijdzone (`marketing/kern.mjs:43`). De status begint als `idee` (standaard in `migraties/1160-marketing.sql:36`). Een `POST` vraagt een `Idempotency-Key` (`server.mjs:1133-1138`). Audit `marketing.post.nieuw` (`marketing/routes.mjs:87`).
- **Gegevens:** schrijft `marketing_post`; leest `marketing_pilaar`, `gebruiker`, `marketing_lid`.
- **Toets:** `marketing/toets.mjs:10` (de regels), `marketing/toets.mjs:109`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/marketing'`, `keurRelaties` | `marketing/routes.mjs:77`, `marketing/routes.mjs:46` |
| `keurVelden`, `veldenBij`, `MAX`, `INHOUD` | `marketing/kern.mjs:48`, `marketing/kern.mjs:32`, `marketing/kern.mjs:14`, `marketing/kern.mjs:13` |
| `post` (het formulier) | `marketing/scherm.js:149` |
