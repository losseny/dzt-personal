# URN-36 Het adres van een plek vastleggen

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een bestemming zonder route vult de medewerker één keer het adres in; daarna rekent de routeberekening ermee. De plek is van het team.
- **Stand in v1:** achter de flag `uren.reisrij`, beginwaarde false (`migraties/1185-reisrij.sql:27`); voor anderen dan de eigenaar ook achter `uren.reisrij.team`, beginwaarde false (`migraties/1185-reisrij.sql:28`). De controle staat op `urenapp/routes.mjs:50` en `urenapp/routes.mjs:415`; het scherm toont het adresvak alleen met de reisrij aan (`urenapp/urenapp.js:1047`). `[gecontroleerd]`; de stand van de flags in productie is `[onbekend]`.
- **Wie:** `rit.eigen`, niet het agent-account, reisrij aan (`urenapp/routes.mjs:414-415`).
- **Schermen:** Uren-app, in het stukvenster als de route een 404 geeft (`urenapp/urenapp.js:897-902`, `urenapp/urenapp.js:1047`).
- **Routes, functie of taak:** `POST /api/urenplek` (`urenapp/routes.mjs:413-427`).
- **Regels:** naam 2 tot 200 tekens, adres 4 tot 200 tekens (`urenapp/routes.mjs:417-418`). Een bestaand adres verandert alleen wie het zette of de eigenaar, anders 409 (`urenapp/routes.mjs:421-424`). Het antwoord bevat alleen het id; de audit `plek.adres` bevat geen adres (`urenapp/routes.mjs:425-426`).
- **Gegevens:** schrijft `plek`.
- **Toets:** `urenapp/toets.mjs:398-583` (het adres van een plek, zie `urenapp/toets.mjs:18`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/urenplek'` | `urenapp/routes.mjs:413` |
