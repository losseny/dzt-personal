# MKT-26 De editor: knippen en woorden verbeteren

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de uitgeschreven tekst met de knippen erin: een knip met één tik aan of uit zetten, zelf een woord wegknippen, een verkeerd gehoord woord verbeteren, de titel aanpassen en het resultaat bekijken in een speler die over de knippen springt en de ondertitel toont zoals in de render.
- **Stand in v1:** achter de flag `content` (true) (MKT-20). `[gecontroleerd]`.
- **Wie:** de eigenaar.
- **Schermen:** `/content#<id>` (`item`, `content/scherm.js:138-275`): drie standen Afspelen, Knippen en Woord verbeteren (`content/scherm.js:162-164`), tellers origineel, na knippen, eruit en aantal knippen (`content/scherm.js:194-196`).
- **Routes, functie of taak:** `PUT /api/content/:id` (`content/routes.mjs:67-82`); `GET /api/content/:id` (`content/routes.mjs:66`).
- **Regels:** opslaan kan alleen bij status `review` of `klaar` (`content/routes.mjs:71`) en met de juiste `row_version`, anders 409 (`content/routes.mjs:46`, `content/routes.mjs:70`, `content/routes.mjs:79-80`). `keurKnippen`: hooguit 2000, bekende redenen, binnen de duur (`content/kern.mjs:138-148`). `keurWoorden`: evenveel woorden met dezelfde tijden, alleen de tekst anders, hooguit 60 tekens (`content/kern.mjs:151-160`). Titel 1 tot 120 tekens (`content/routes.mjs:75-76`). Het verzoek mag hooguit 2.000.000 bytes zijn (`server.mjs:1621`). Het scherm slaat 800 ms na een wijziging vanzelf op en laadt bij 409 opnieuw (`content/scherm.js:211`, `content/scherm.js:278-285`). Een tik in Knippen haalt een eigen knip weg, zet een voorgestelde knip uit of maakt een knip van het woord met 0,02 s rand (`content/scherm.js:206-208`). Een woord valt weg als zijn midden in een knip valt (`content/scherm.js:172`, `content/kern.mjs:68-80`). De voorbeeldregels rekenen in de browser met dezelfde regels als `content/kern.mjs` (`content/scherm.js:23-41`). De speler haalt de bron via `/api/contentvideo/<id>` (MKT-29, `content/scherm.js:158`). Er is geen audit in `content/routes.mjs`.
- **Gegevens:** leest en schrijft `content_item` (`knippen`, `woorden`, `titel`, `vertaling`).
- **Toets:** `content/toets.mjs:130`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/content/:id'`, `'GET /api/content/:id'` | `content/routes.mjs:67`, `content/routes.mjs:66` |
| `keurKnippen`, `keurWoorden`, `hertijd`, `regels` | `content/kern.mjs:138`, `content/kern.mjs:151`, `content/kern.mjs:69`, `content/kern.mjs:83` |
| `item`, `tikWoord`, `bewaar`, `houden` (browser) | `content/scherm.js:138`, `content/scherm.js:198`, `content/scherm.js:278`, `content/scherm.js:25` |
