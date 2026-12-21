# PDO-48 De documentatie offline op het toestel

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een project met zijn documentatie en tekeningen op een klik op het toestel zetten, zodat het zonder verbinding te zien is; wijzigingen aan een regel en foto's wachten tot er verbinding is.
- **Stand in v1:** aan; het offline-deel van Werk staat in `werk/offline.js`, dat bij het scherm van Werk hoort (`werk/offline.js:1-19`). Zie [offline en toestellen](../../offline-en-toestellen.md). `[gecontroleerd]`.
- **Wie:** wie de documentatie mag lezen.
- **Schermen:** Werk `#doc/<project>`: knop Offline beschikbaar (`offlineKnop`, `werk/scherm.js:131-140`, `werk/scherm.js:2384`, `werk/scherm.js:2441`); het label "wijziging wacht op verbinding" in het profiel (`werk/scherm.js:3097`); "Wacht op verbinding" bij een foto (`werk/scherm.js:3184`).
- **Routes, functie of taak:** `OFFLINE.bewaarProject` bewaart `/api/projectdoc/:id` en `/api/projectdoctekeningen/:id` (`werk/offline.js:37`); de wachtrij kent `PUT /api/projectdocrij/:id` (soort `doc`) en `POST /api/projectdocrij/:id/foto` (soort `foto`) (`werk/offline.js:29-31`).
- **Regels:** nooit login, wachtwoord, IP of kabels op het toestel, geen toegangsregels en nooit een pad met "wachtwoord" (`werk/offline.js:23-24`, `werk/offline.js:42`, `werk/offline.js:47-51`). Een wijziging met login of nieuw wachtwoord wacht nooit (`werk/offline.js:287-288`). Een kopie telt 14 dagen na de laatste keer met verbinding (`werk/offline.js:6-7`). Een 409 op een regel vergelijkt per veld: ongewijzigd aan de serverkant wordt opnieuw toegepast, hetzelfde veld gewijzigd wordt een conflict met de keuze Mijn versie of Hun versie (`werk/offline.js:17-18`, `werk/offline.js:324-335`).
- **Gegevens:** IndexedDB op het toestel; op de server zoals PDO-12 en PDO-18.
- **Toets:** `werk/toets-offline.mjs:14-19`, `werk/toets-projectdoc.mjs:425`.
- **Zekerheid:** `[gecontroleerd]` voor de genoemde regels; `werk/offline.js` is niet helemaal gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `soortVan`, `ontdoe`, `inRij`, `herstel`, `offlineKnop` | `werk/offline.js:29`, `werk/offline.js:44`, `werk/offline.js:283`, `werk/offline.js:325`, `werk/scherm.js:131` |
