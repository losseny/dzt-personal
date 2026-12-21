# HRO-02 Een map maken

**Module:** [HR en offboarding](../hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar maakt een map voor een medewerker, met of zonder account. Met account via de knop Map maken bij een collega zonder map; zonder account (bijvoorbeeld iemand die nog moet beginnen of een freelancer) via het formulier Nieuwe map met naam en soort.
- **Stand in v1:** aan (`hr/routes.mjs:63-75`).
- **Wie:** alleen de eigenaar.
- **Schermen:** portaal `/#hr`: knop Map maken (`portaal/portaal.js:2630-2633`) en formulier Nieuwe map (`portaal/portaal.js:2639-2645`). Na het maken gaat het scherm naar `#hr/<id>` (`portaal/portaal.js:2629`).
- **Routes, functie of taak:** `POST /api/hr` (`hr/routes.mjs:63`); keuring `keurMedewerker` (`hr/kern.mjs:29-49`).
- **Regels:**
  - Alleen de velden `naam`, `email`, `functie`, `soort`, `start`, `eind`, `actief`, `notitie`, `gebruiker_id`, `contract_min`, `verlofrecht_min` (en bij wijzigen `row_version`); een ander veld geeft 400 (`hr/kern.mjs:25`, `hr/kern.mjs:31`).
  - Naam verplicht, 2 tot 120 tekens (`hr/kern.mjs:33`); e-mail moet op een adres lijken en wordt in kleine letters bewaard (`hr/kern.mjs:34-37`); functie tot 200 en notitie tot 20000 tekens (`hr/kern.mjs:38-39`).
  - Soort is `vast`, `tijdelijk`, `stagiair`, `freelance` of `extern` (`hr/kern.mjs:13`, `hr/kern.mjs:40`); zonder soort `vast` (`hr/routes.mjs:70`).
  - Eind niet voor start (`hr/routes.mjs:66`; ook in de database, `migraties/1323-hr.sql:21`).
  - Een opgegeven account moet bestaan (400) en mag nog geen map hebben (409) (`hr/routes.mjs:35-40`, `hr/routes.mjs:67`; uniek in de database, `migraties/1323-hr.sql:9`).
  - De knop Map maken neemt naam, e-mail en account over en kiest `stagiair` als de rol stagiair is, anders `vast` (`portaal/portaal.js:2632`).
  - Audit `hr.map` met alleen het account-id (`hr/routes.mjs:73`).
- **Gegevens:** schrijft `hr_medewerker`; leest `gebruiker`.
- **Toets:** `hr/toets.mjs:10-14` (keuring), `hr/toets.mjs:100-106` (maken, één map per account, eind voor start).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/hr'`, `keurMedewerker`, `gebruikerVrij`, `maak` | `hr/routes.mjs:63`, `hr/kern.mjs:29`, `hr/routes.mjs:35`, `portaal/portaal.js:2629` |
