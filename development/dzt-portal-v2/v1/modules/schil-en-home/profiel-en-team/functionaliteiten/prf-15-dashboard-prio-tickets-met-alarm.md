# PRF-15 Dashboard: prio-tickets met alarm

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één scherm met de open tickets van prioriteit 1 en 2. Een prio 1 die nog niemand oppakte vult het hele scherm rood en geeft een toon tot iemand hem oppakt.
- **Stand in v1:** aan; geen flag (`kantoorscherm/routes.mjs:126-129`). De knop in de kop van de schil opent sinds 14 december 2026 `/tekst` en niet `/dashboard` (`dzt-schil.js:1007-1016`); in de gelezen schermbestanden is geen link naar `/dashboard` gevonden. Het schermaccount krijgt het scherm op `/` (PRF-18). `[gecontroleerd]`.
- **Wie:** wie `magDashboard` doorlaat: de rol `kantoorscherm`, de eigenaar, of iemand uit de eigen kring die geen stagiair is en het recht `werk.gebruiken` heeft; nooit de agent (`kantoorscherm/routes.mjs:60`). Ieder ander krijgt 404 (`kantoorscherm/routes.mjs:127`).
- **Schermen:** `/dashboard` (`kantoorscherm/scherm.html`, `kantoorscherm/scherm.js`), geserveerd in `server.mjs:1234`; op het portaal toegestaan via `PORTAAL_SCHIL` (`server.mjs:268`).
- **Routes, functie of taak:** `GET /api/dashboard` (`kantoorscherm/routes.mjs:126-129`), het veld `tickets`; `lees` (`kantoorscherm/routes.mjs:112-124`); `ticketsVoorScherm` (`kantoorscherm/routes.mjs:42-49`); `zonderKlant` (`kantoorscherm/routes.mjs:32-37`). Dezelfde route dient ook PRF-16, PRF-17 en PRF-19.
- **Regels:** In de lijst: `werkitem` met soort `ticket`, prioriteit 1 of 2, een status anders dan `klaar`, `geannuleerd` of `dubbel` en een klant die geen demo is; op prioriteit en ouderdom, hooguit 40 (`kantoorscherm/routes.mjs:26`, `kantoorscherm/routes.mjs:114-120`). Per ticket: nummer, titel, prioriteit, de voornaam van de eigenaar, het aantal uren sinds het ticket is gemaakt, de documentatie (het project van het ticket, anders het enige lopende project van de klant) en de namen van de toegangen uit `projectdoc` (`kantoorscherm/routes.mjs:44-46`, `kantoorscherm/routes.mjs:115-118`). Alarm: prioriteit 1 zonder eigenaar of met de status `triage` (`kantoorscherm/routes.mjs:27`, `kantoorscherm/routes.mjs:47`). Volgorde: alarm eerst, dan prioriteit, dan het oudste (`kantoorscherm/routes.mjs:48`). Het schermaccount krijgt de titel zonder de klantnaam en geen klant; een persoonlijk account krijgt beide (`kantoorscherm/routes.mjs:45`, `kantoorscherm/routes.mjs:123`). Het scherm ververst elke 30 seconden (`kantoorscherm/scherm.js:126`), speelt bij een alarm elke 10 seconden een toon nadat het scherm één keer is aangeraakt (`kantoorscherm/scherm.js:16-29`), houdt het scherm aan waar de browser dat kan (`kantoorscherm/scherm.js:32-34`) en toont op een persoonlijk account links naar het ticket en de documentatie, op het schermaccount geen (`kantoorscherm/scherm.js:42-50`, `kantoorscherm/scherm.js:113-114`). De route schrijft niets (`kantoorscherm/routes.mjs:112-124`).
- **Gegevens:** leest `werkitem`, `klant`, `gebruiker`, `project`, `projectdoc`.
- **Toets:** `kantoorscherm/toets.mjs:1`, `kantoorscherm/toets.mjs:121`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/dashboard'`, `lees`, `magDashboard` | `kantoorscherm/routes.mjs:126`, `kantoorscherm/routes.mjs:112`, `kantoorscherm/routes.mjs:60` |
| `ticketsVoorScherm`, `zonderKlant`, `ALARM_STATUS` | `kantoorscherm/routes.mjs:42`, `kantoorscherm/routes.mjs:32`, `kantoorscherm/routes.mjs:27` |
| `ververs`, `toon`, `tickets` | `kantoorscherm/scherm.js:95`, `kantoorscherm/scherm.js:17`, `kantoorscherm/scherm.js:37` |
| `dashKnop` | `dzt-schil.js:1009` |
