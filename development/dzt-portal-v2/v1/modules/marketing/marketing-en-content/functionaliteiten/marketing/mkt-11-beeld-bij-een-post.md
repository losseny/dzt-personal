# MKT-11 Beeld bij een post

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** afbeeldingen bij een post toevoegen, tonen en weghalen.
- **Stand in v1:** aan, achter de flag `marketing` (MKT-01). `[gecontroleerd]`.
- **Wie:** iedereen in Marketing, zolang de tekst voor die persoon te wijzigen is (`beeldMag`, `marketing/kern.mjs:38`): een schrijver tot en met aanpassen, de eigenaar ook bij akkoord; bij gepubliceerd niemand.
- **Schermen:** het blok Beeld op `/marketing#post/<id>` (`marketing/scherm.js:244-248`), met knop Beeld toevoegen voor meer bestanden tegelijk (`marketing/scherm.js:219`) en een knop per beeld om het weg te halen (`marketing/scherm.js:246`).
- **Routes, functie of taak:** `POST /api/marketing/:id/beeld` (`marketing/routes.mjs:137-149`), `GET /api/marketingbeeld/:id` (`marketing/routes.mjs:150-155`), `DELETE /api/marketingbeeld/:id` (`marketing/routes.mjs:156-165`).
- **Regels:** de browser verkleint naar hooguit 1800 px aan de lange zijde, op een witte achtergrond, als JPEG met kwaliteit 0,9 (`marketing/scherm.js:137-146`). De server keurt het type op de eerste bytes: alleen JPEG of PNG (`marketing/routes.mjs:143-144`, `profiel/routes.mjs:16-20`); hooguit 5 MB (`marketing/kern.mjs:14`, `marketing/routes.mjs:142`, `migraties/1160-marketing.sql:64`) en hooguit 10 per post (`marketing/kern.mjs:14`, `marketing/routes.mjs:141`). Het verzoek mag hooguit 7.100.000 bytes zijn (`server.mjs:1621`). Erbij of eraf verhoogt `row_version` van de post, zodat een akkoord op de oude versie weigert (`marketing/routes.mjs:146`, `marketing/routes.mjs:162`). Lukt een beeld halverwege niet, dan meldt het scherm hoeveel er wel lukten (`marketing/scherm.js:212-218`). Lezen geeft het bestand met `cache: private, max-age=86400` (`marketing/routes.mjs:154`). Wordt de post weggehaald, dan gaan de beelden mee (`ON DELETE CASCADE`, `migraties/1160-marketing.sql:62`). Audit `marketing.beeld.erbij` en `marketing.beeld.weg` met alleen ids (`marketing/routes.mjs:147`, `marketing/routes.mjs:163`).
- **Gegevens:** schrijft `marketing_beeld`, `marketing_post` (`row_version`, `gewijzigd`).
- **Toets:** `marketing/toets.mjs:121`, `marketing/toets.mjs:151`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/marketing/:id/beeld'`, `'GET /api/marketingbeeld/:id'`, `'DELETE /api/marketingbeeld/:id'` | `marketing/routes.mjs:137`, `marketing/routes.mjs:150`, `marketing/routes.mjs:156` |
| `beeldMag`, `fotoSoort` | `marketing/kern.mjs:38`, `profiel/routes.mjs:16` |
| `verklein`, `beeldErbij` | `marketing/scherm.js:137`, `marketing/scherm.js:213` |
