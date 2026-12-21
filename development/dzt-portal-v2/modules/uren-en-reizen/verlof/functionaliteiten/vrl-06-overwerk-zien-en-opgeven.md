# VRL-06 Overwerk zien en opgeven

**Module:** [Verlof](../verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de medewerker ziet per week van de laatste acht weken wat hij schreef en hoeveel daarvan overwerk is; hij geeft het overwerk van een week op. Goedgekeurd wordt het saldo tijd-voor-tijd (VRL-13).
- **Stand in v1:** flag `verlof` (true) voor de eigenaar; voor het team achter `verlof.team` (false).
- **Wie:** iedereen voor wie Verlof aan staat, met een actieve HR-map en contracturen (`verlof/routes.mjs:115`, `verlof/routes.mjs:200`).
- **Schermen:** Uren-app › Verlof › Overwerk: een tabel van de weken met overwerk of een opgave, met de knop Opgeven of de stand (`urenapp/urenapp.js:1583`, `urenapp/urenapp.js:1598-1601`); zonder zulke weken "Geen overwerk in de laatste 8 weken." (`urenapp/urenapp.js:1601`). Het venster toont geschreven, verlof en overwerk van die week en het veld "Overwerk in uren" (`urenapp/urenapp.js:1555`).
- **Routes, functie of taak:** lezen: `GET /api/verlof`, het veld `weken` (`verlof/routes.mjs:149-161`, `verlof/routes.mjs:165`). Opgeven: `POST /api/verlof` met `soort: 'overwerk'` (`verlof/routes.mjs:114-120`, `verlof/routes.mjs:202-208`). Rekenregel `overwerkVan` (`verlof/routes.mjs:87`).
- **Regels:** overwerk = geschreven uren + goedgekeurd verlof in die week − contracturen − 300 minuten, nooit onder nul (`verlof/routes.mjs:22`, `verlof/routes.mjs:87`). Geschreven = de som van `uur.duur_min` per week (`date_trunc('week', datum)`) tot en met vandaag (`verlof/routes.mjs:151-152`). Goedgekeurd verlof = alle goedgekeurde dagen behalve overwerk, dus vakantie en vrije uren, ook die van het saldo (`verlof/routes.mjs:155-156`). Zonder contracturen is overwerk `null` (`verlof/routes.mjs:158`). De lijst gaat acht weken terug vanaf de huidige week (`verlof/routes.mjs:139`, `verlof/routes.mjs:150`, `verlof/routes.mjs:154`). Opgeven: `van` is de maandag van een week die al begonnen is (`verlof/routes.mjs:117-118`); geen `tot`, `deel` of saldo (`verlof/routes.mjs:116`). Voor een week ouder dan acht weken rekent de route de weken vanaf die week (`verlof/routes.mjs:203`). Is er geen overwerk, dan 400 (`verlof/routes.mjs:204`); staat er al een opgave die aangevraagd of goedgekeurd is, dan 409 (`verlof/routes.mjs:205`, unieke index `migraties/1550-verlof.sql:41`). Zonder `duur_min` neemt de route het berekende overwerk; een opgegeven duur in kwartieren mag niet hoger zijn (`verlof/routes.mjs:119`, `verlof/routes.mjs:206-207`). Het scherm vult het berekende overwerk in als standaard en als maximum (`urenapp/urenapp.js:1550`).
- **Gegevens:** leest `uur`, `verlof`, `hr_medewerker`; schrijft `verlof`, `audit_event`, `inbox`.
- **Toets:** `verlof/toets.mjs:20-22` (de rekenregel); `verlof/toets.mjs:49-50` (maandag, begonnen week); `verlof/toets.mjs:75`, `verlof/toets.mjs:103-106` (via de route, één opgave per week, zonder uren geen overwerk).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `weken`, `overwerkVan`, `VRIJ_PER_WEEK`, `WEKEN` | `verlof/routes.mjs:149`, `verlof/routes.mjs:87`, `verlof/routes.mjs:22`, `verlof/routes.mjs:139` |
| Opgave in de route | `verlof/routes.mjs:202-208` |
| Tabel Overwerk, `vAanvraag` (tak overwerk) | `urenapp/urenapp.js:1598`, `urenapp/urenapp.js:1555` |
| CHECK en unieke index | `migraties/1550-verlof.sql:37`, `migraties/1550-verlof.sql:41` |
