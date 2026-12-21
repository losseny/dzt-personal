# MKT-08 Beoordelen door de eigenaar: akkoord, aanpassen en gepubliceerd

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar geeft akkoord, vraagt een aanpassing met een opmerking of zet een post op gepubliceerd nadat hij hem zelf op LinkedIn plaatste.
- **Stand in v1:** aan, achter de flag `marketing` (MKT-01). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`baas`, `marketing/routes.mjs:32`; `marketing/kern.mjs:24-27`).
- **Schermen:** de knoppen uit `STAPPEN.baas` op `/marketing#post/<id>` (`marketing/scherm.js:35-37`); bij Aanpassen een venster met een verplichte opmerking (`marketing/scherm.js:198`); bij Staat op LinkedIn een venster voor de link, leeg mag (`marketing/scherm.js:199-202`). De auteur ziet de opmerking bovenaan de post (`marketing/scherm.js:225`).
- **Routes, functie of taak:** `POST /api/marketing/:id/status` (`marketing/routes.mjs:106-125`).
- **Regels:** de eigenaar mag elke overgang, met drie grenzen: naar `gepubliceerd` alleen vanaf `akkoord` (`marketing/kern.mjs:24`); vanaf `gepubliceerd` alleen terug naar `akkoord` (`marketing/kern.mjs:25`); `aanpassen` vraagt een opmerking (`marketing/kern.mjs:26`), hooguit 2000 tekens (`marketing/routes.mjs:110-111`). Bij `aanpassen` wordt de opmerking bewaard, bij `akkoord` gewist (`marketing/routes.mjs:116`). `gepubliceerd_op` wordt nu bij `gepubliceerd` en leeg bij elke andere status (`marketing/routes.mjs:117`; de database eist dat samen, `migraties/1160-marketing.sql:56`). Een link mag alleen bij `gepubliceerd` en moet naar linkedin.com gaan; zonder link blijft de oude staan (`marketing/routes.mjs:114-115`, `marketing/routes.mjs:117`, `marketing/kern.mjs:42`). Akkoord geldt voor de versie die de eigenaar zag: de route vraagt `row_version` (`marketing/routes.mjs:109`) en een ander beeld verhoogt die ook (`marketing/routes.mjs:146`). Na akkoord ligt de inhoud vast voor een schrijver (MKT-06). Audit `marketing.post.status` (`marketing/routes.mjs:119`). Aanpassen en akkoord melden de auteur (MKT-09).
- **Gegevens:** schrijft `marketing_post` (`status`, `opmerking`, `gepubliceerd_op`, `post_url`).
- **Toets:** `marketing/toets.mjs:130`, `marketing/toets.mjs:148`, `marketing/toets.mjs:159`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `statusFout` (tak van de eigenaar), `isLinkedin` | `marketing/kern.mjs:24-26`, `marketing/kern.mjs:42` |
| De UPDATE van de status | `marketing/routes.mjs:116-118` |
| `vraag` (het venster) | `marketing/scherm.js:126` |
