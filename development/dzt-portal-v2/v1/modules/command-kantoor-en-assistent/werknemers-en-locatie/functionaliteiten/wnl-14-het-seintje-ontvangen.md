# WNL-14 Het seintje ontvangen

**Module:** [Werknemers en locatie](../werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een toestel meldt dat het verbinding maakte met of verbrak van het netwerk thuis of op kantoor. De server zet daarmee de huidige stand van de eigenaar.
- **Stand in v1:** achter `aanwezig` in `locatie_beleid`, beginwaarde `uit` (`migraties/701-locatie-aanwezig.sql:5`). Met `uit` valt het verzoek door alsof de route niet bestaat (`locatie/routes.mjs:39`). In `schaduw` en `aan` wordt de stand gezet. De stand in productie is `[onbekend]`.
- **Wie:** geen persoon: een toestel met een geldige, actieve sleutel (`locatie/routes.mjs:34-44`). De route staat vóór de identiteit (`server.mjs:1424-1427`). Dat het toestel een iPhone met een opdracht is, staat alleen in de documentatie (`CLAUDE.md:1106`) `[alleen documentatie]`.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `POST /api/seintje` (`server.mjs:1427-1431`); `maakSeintje` met `toestel` en `zet` (`locatie/routes.mjs:30-62`); `keurSeintje` (`locatie/kern.mjs:24-27`).
- **Regels:**
  - De kop `x-dzt-toestel` moet precies 43 tekens uit `A-Z a-z 0-9 _ -` zijn; anders geen databasevraag (`locatie/routes.mjs:35-36`).
  - Eén databasevraag leest `aanwezig` en zoekt het actieve toestel met deze SHA-256; een fout telt als geen sleutel (`locatie/routes.mjs:37-38`). Zonder toestel of met `aanwezig` = `uit` gaat het verzoek verder door de gewone stroom (`locatie/routes.mjs:39`, `server.mjs:1427`).
  - Rem: hooguit 30 seintjes per toestel per uur, in het geheugen van het proces, los van de teller van het inloggen; daarboven 429 (`locatie/kern.mjs:17`, `locatie/routes.mjs:31`, `locatie/routes.mjs:40-42`).
  - `csrf(req)` en een lichaam van hooguit 1024 bytes (`server.mjs:1428-1429`).
  - Het lichaam is precies `{ "seintje": … }` met een van `thuis-in`, `thuis-uit`, `kantoor-in` of `kantoor-uit`; elk ander veld (ook een positie of een netwerknaam) geeft 400 (`locatie/kern.mjs:14`, `locatie/kern.mjs:23-27`).
  - In één transactie: de ene rij lezen met `FOR UPDATE`, de nieuwe stand uitrekenen ([WNL-15](wnl-15-de-stand-bepalen-thuis-kantoor-of-weg.md)) en overschrijven; een genegeerd seintje schrijft niets (`locatie/routes.mjs:46-58`).
  - Antwoord 204 zonder lichaam, ook als het seintje genegeerd is (`server.mjs:1430`).
  - Geen bon, geen audit en geen logregel, omdat een tijdstempel zegt waar de eigenaar was (`locatie/routes.mjs:4-6`, `server.mjs:1426`).
  - Is het een nieuwe aankomst op kantoor (stand `kantoor` met een nieuwe "sinds"), dan start de herinnering ([WNL-19](wnl-19-de-herinnering-bij-aankomst-op-kantoor.md)) zonder dat het antwoord erop wacht; een fout daarin blijft stil (`locatie/routes.mjs:53`, `locatie/routes.mjs:59`, `server.mjs:1083-1084`).
  - Op de hosts van Learning, Uren, Support, Sales en het klantportaal geeft de server al eerder 404 voor dit pad (`server.mjs:1333`, `server.mjs:1336`, `server.mjs:1339`, `server.mjs:1342`, `server.mjs:1348`).
- **Gegevens:** leest `locatie_beleid`, `locatie_toestel`; leest en schrijft `locatie_aanwezig`.
- **Toets:** `locatie/toets.mjs:64-69` (keuring), `locatie/toets.mjs:133-200` (de route, met de rem op `locatie/toets.mjs:187`).
- **Zekerheid:** `[gecontroleerd]` voor de code; hoe Cloudflare Access het toestel doorlaat staat buiten de repo (`docs/aanwezigheid-iphone.md`, niet gelezen) `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De ingang vóór de identiteit | `server.mjs:1424-1431` |
| `maakSeintje`, `toestel`, `zet` | `locatie/routes.mjs:30`, `locatie/routes.mjs:34`, `locatie/routes.mjs:46` |
| `keurSeintje` | `locatie/kern.mjs:24` |
| De opbouw met `bijKantoor` | `server.mjs:1083-1084` |
