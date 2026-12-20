# ZOE-30 Haken voor Home: Postvak en Nieuw op je naam

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het script van het belletje biedt drie haken aan andere schermen, zodat Home een melding op dezelfde manier toont en opent als het belletje.
- **Stand in v1:** aan.
- **Wie:** wie Home opent en `GET /api/inbox` mag.
- **Schermen:** Home in het portaal (`portaal/portaal.js`, module home): het paneel Postvak met de laatste vier meldingen (`portaal/portaal.js:448-454`) en de regels "Nieuw" voor een ongelezen melding van de soort `taak` (`portaal/portaal.js:402-406`).
- **Routes, functie of taak:** `window.dztInbox = { SOORT, kies }` (`inbox/inbox.js:358`), `window.dztInboxKop` (`inbox/inbox.js:10`) en `window.dztGesprekken` (`inbox/inbox.js:354`). Home leest zelf `GET /api/inbox` (`portaal/portaal.js:262`).
- **Regels:**
  - `dztInbox.kies(x)` zet een ongelezen melding op gelezen en opent hem met `open` ([ZOE-23](zoe-23-een-melding-openen-in-zijn-module.md)) (`inbox/inbox.js:358`).
  - `dztInbox.SOORT` zijn de labels van de soorten; Home gebruikt ze als ze er zijn en anders een eigen korte lijst (`portaal/portaal.js:449`, `portaal/portaal.js:454`).
  - `dztInboxKop(x)` geeft de titel met de mens vooraan ([ZOE-22](zoe-22-het-venster-inbox.md)); Home gebruikt de eerste regel (`portaal/portaal.js:453`).
  - Bestaat `dztInbox` niet, dan volgt Home de gewone link (`portaal/portaal.js:213`, `portaal/portaal.js:453`).
  - Home bewaart het antwoord van `/api/inbox` in de kopie op het toestel voor lezen zonder verbinding (`portaal/portaal.js:12`); zie [offline en toestellen](../../offline-en-toestellen.md).
- **Gegevens:** geen eigen opslag.
- **Toets:** geen toets gevonden voor de haken.
- **Zekerheid:** `[gecontroleerd]` voor de haken. De panelen van Home zijn alleen op deze regels gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `window.dztInbox` | `inbox/inbox.js:358` |
| `window.dztInboxKop` | `inbox/inbox.js:10` |
| `window.dztGesprekken` | `inbox/inbox.js:354` |
| Postvak op Home | `portaal/portaal.js:448-454` |
| Nieuw op je naam op Home | `portaal/portaal.js:402-406` |
