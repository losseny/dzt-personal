# PDO-19 De foto van een model

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één foto per model die geldt voor elk apparaat van dat model in elk project; zonder eigen foto de foto uit de productcatalogus als die eenduidig is.
- **Stand in v1:** aan (`werk/projectdoc.mjs:492-525`). `[gecontroleerd]`.
- **Wie:** lezen: `werk.gebruiken` of de partner van het project (`werk/projectdoc.mjs:494`). Zetten: alleen `werk.gebruiken` (`werk/projectdoc.mjs:504`). Weghalen: alleen de eigenaar (`werk/projectdoc.mjs:521`).
- **Schermen:** Werk, apparaatprofiel, het beeld in de kop met "+ Foto van model" of "Andere modelfoto" (niet voor een partner) (`werk/scherm.js:3034-3047`).
- **Routes, functie of taak:** `GET /api/projectdocmodel/:id` (`werk/projectdoc.mjs:492`), `PUT /api/projectdocmodel/:id` (`werk/projectdoc.mjs:501`), `DELETE /api/projectdocmodel/:id` (`werk/projectdoc.mjs:517`); `modelFoto` (`werk/projectdoc.mjs:37-44`), `modelSleutel` (`werk/projectdoc.mjs:28-31`).
- **Regels:** de sleutel van een model is de modelnaam in kleine letters zonder tekens en zonder merknamen en woorden als "network" en "camera" uit `MODEL_RUIS`, 2 tot 120 tekens (`werk/projectdoc.mjs:27-31`). De catalogusfoto telt alleen als precies één product met foto de sleutel in zijn naam heeft (`werk/projectdoc.mjs:34-35`, `werk/projectdoc.mjs:42`). Zonder model 400 (`werk/projectdoc.mjs:506`). Foto zoals bij PDO-18: JPEG, PNG of WebP, hooguit 4.000.000 bytes (`werk/projectdoc.mjs:507-511`). Openen met cache `private, max-age=300` (`werk/projectdoc.mjs:498`). Audit `projectdoc.modelfoto` en `projectdoc.modelfotoweg` (`werk/projectdoc.mjs:514`, `werk/projectdoc.mjs:523`).
- **Gegevens:** schrijft en leest `projectdoc_modelfoto`; leest `projectdoc`, `product`, `product_media`.
- **Toets:** `werk/toets-projectdoc.mjs:12`, `werk/toets-projectdoc.mjs:317`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `modelSleutel`, `MODEL_RUIS`, `CATALOGUS`, `modelFoto` | `werk/projectdoc.mjs:28`, `werk/projectdoc.mjs:27`, `werk/projectdoc.mjs:34`, `werk/projectdoc.mjs:37` |
