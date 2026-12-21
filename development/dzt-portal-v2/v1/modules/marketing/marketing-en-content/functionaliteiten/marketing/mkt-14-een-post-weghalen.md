# MKT-14 Een post weghalen

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een idee of concept verwijderen.
- **Stand in v1:** aan, achter de flag `marketing` (MKT-01). `[gecontroleerd]`.
- **Wie:** wie de post maakte (`gemaakt_door`) of de eigenaar (`marketing/routes.mjs:131`); niet de auteur als die de post niet maakte (commentaar `marketing/routes.mjs:126`).
- **Schermen:** knop Weghalen op `/marketing#post/<id>`, met een bevestiging (`marketing/scherm.js:242-243`). Het scherm toont de knop ook aan de auteur (`marketing/scherm.js:242`); zie [knelpunten](../../knelpunten.md).
- **Routes, functie of taak:** `DELETE /api/marketing/:id` (`marketing/routes.mjs:127-135`).
- **Regels:** alleen bij status `idee` of `concept`, anders 409 (`marketing/routes.mjs:130`); van een ander 403 (`marketing/routes.mjs:131`). De post wordt vergrendeld gelezen (`marketing/routes.mjs:129`). De beelden gaan mee (`migraties/1160-marketing.sql:62`). Audit `marketing.post.weg` (`marketing/routes.mjs:133`).
- **Gegevens:** verwijdert uit `marketing_post` en daardoor uit `marketing_beeld`.
- **Toets:** `marketing/toets.mjs:171`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'DELETE /api/marketing/:id'` | `marketing/routes.mjs:127` |
| Knop Weghalen | `marketing/scherm.js:242` |
