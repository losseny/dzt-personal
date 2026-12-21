# PRF-14 Het scherm Je dag in Command

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één pagina voor de medewerker met bovenaan een groet en hooguit drie kaarten Mijn prioriteiten van vandaag, een regel van het seizoen en daaronder blokken: Vraag DZT, Wacht op jou, Je dag, Triage, Doel van de week, Nieuws, Agenda, leren, Opdrachten, Klanten deze week, Uren, Team en Feedback.
- **Stand in v1:** doorgestuurd: op het portaal opent `jedag` het adres `/` (Home) (`app.js:117`, `app.js:389-390`); `app.dztechnologies.dev` stuurt online en zonder wachtrij door naar het portaal als het scherm daar een plek heeft (`app.js:129-143`, `app.js:6478`). `[gecontroleerd]`.
- **Wie:** het menu toont Je dag voor wie niet de eigenaar is (`app.js:240`).
- **Schermen:** Command, `#jedag` (`toonJeDag`, `app.js:1305-1458`).
- **Routes, functie of taak:** het scherm leest `GET /api/learning`, `GET /api/weken`, `GET /api/agenda`, `GET /api/jedag` en `GET /api/vraag` (`app.js:1307-1316`) en `GET /api/seizoen` (`app.js:1453`). Het schrijft naar `POST /api/jedag` (PRF-08, PRF-10, PRF-11, PRF-12), `POST /api/learning` (`app.js:1323`) en `POST /api/vraag` (`app.js:1428`).
- **Regels:** Uit deze module komen de blokken Wacht op jou, Je dag, Triage, Doel van de week, Nieuws en Klanten deze week (`app.js:1339-1375`, `app.js:1399-1401`) en de regel van het seizoen (`app.js:1452-1453`). De andere blokken horen bij andere modules (zie [koppelingen](../koppelingen.md)). Met een plan staat de agenda in het blok Je dag; zonder plan toont het scherm de agenda uit `GET /api/agenda` (`app.js:1378-1382`). De kaarten bovenaan zijn het eerste open ticket, het leren van vandaag en de week (`app.js:1447-1451`). Wacht op jou toont hooguit 8 regels (`app.js:1340-1341`).
- **Gegevens:** geen eigen gegevens.
- **Toets:** geen toets gevonden voor het scherm zelf; de routes in `learning/toets.mjs:1091`.
- **Zekerheid:** `[gecontroleerd]` voor de regels 1305 tot en met 1458; de blokken van andere modules zijn niet nagelopen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toonJeDag` | `app.js:1305` |
| `portaalPlek`, `naarPortaal`, `naarHetPortaal` | `app.js:117`, `app.js:115`, `app.js:136` |
| menuregel Je dag | `app.js:240` |
