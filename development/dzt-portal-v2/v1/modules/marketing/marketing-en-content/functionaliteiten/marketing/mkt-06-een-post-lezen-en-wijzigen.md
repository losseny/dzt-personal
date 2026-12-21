# MKT-06 Een post lezen en wijzigen

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een post openen en de velden aanpassen die bij de status en de persoon horen. Wat vastligt, staat op slot in het formulier en de server weigert het.
- **Stand in v1:** aan, achter de flag `marketing` (MKT-01). `[gecontroleerd]`.
- **Wie:** iedereen die in Marketing mag; wat te wijzigen is, hangt af van eigenaar of schrijver (`marketing/kern.mjs:32-36`).
- **Schermen:** `/marketing#post/<id>` (`post`, `marketing/scherm.js:149-250`), met een voorbeeld van de tekst en het eerste comment (`marketing/scherm.js:249`) en een teller tegen 3000 tekens (`marketing/scherm.js:169-171`).
- **Routes, functie of taak:** `GET /api/marketing/:id` (`marketing/routes.mjs:90`), `PUT /api/marketing/:id` (`marketing/routes.mjs:91-104`).
- **Regels:** `veldenBij` (`marketing/kern.mjs:32-36`): bij `gepubliceerd` alleen de cijfers en `post_url` (MKT-12); bij `akkoord` de eigenaar de inhoud en `gepland_op`, een schrijver alleen `gepland_op`; bij elke andere status de inhoud en `gepland_op`. Een veld dat nu niet mag geeft 409, een ongeldig veld 400 (`marketing/routes.mjs:95-96`); zonder wijziging 400 (`marketing/routes.mjs:98`). De post wordt vergrendeld gelezen (`FOR UPDATE`, `marketing/routes.mjs:35-37`) en `row_version` moet gelijk zijn, anders 409 (`marketing/routes.mjs:41`, `marketing/routes.mjs:94`). Pilaar en auteur keurt `keurRelaties` (`marketing/routes.mjs:99`). Regeleinden worden `\n` (`marketing/kern.mjs:54`). LinkedIn kapt af op 3000 tekens; de server staat 6000 toe en het scherm kleurt de teller daarboven (`marketing/kern.mjs:15-16`, `marketing/scherm.js:170`). Het scherm stuurt alleen wat veranderde en wat mag (`marketing/scherm.js:174-184`) en toont bij 409 een link Ververs (`marketing/scherm.js:194`). Audit `marketing.post.gewijzigd` met alleen de namen van de velden (`marketing/routes.mjs:102`).
- **Gegevens:** leest en schrijft `marketing_post`; leest `marketing_beeld` (ids), `marketing_pilaar`, `gebruiker`, `marketing_lid`.
- **Toets:** `marketing/toets.mjs:109`, `marketing/toets.mjs:148` (na akkoord).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/marketing/:id'`, `'PUT /api/marketing/:id'`, `post` (lezen met slot), `versie` | `marketing/routes.mjs:90`, `marketing/routes.mjs:91`, `marketing/routes.mjs:36`, `marketing/routes.mjs:41` |
| `veldenBij`, `keurVelden`, `LINKEDIN_MAX` | `marketing/kern.mjs:32`, `marketing/kern.mjs:48`, `marketing/kern.mjs:16` |
| `waarden`, `bewaar`, `doe` | `marketing/scherm.js:175`, `marketing/scherm.js:185`, `marketing/scherm.js:191` |
