# TPO-08 Een eigen database per run

**Module:** [Toetsen en poorten](../toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke toets (en elke proefserver) krijgt een eigen, verse database in het toetscluster met de twee rollen van productie. Aan het eind van het proces gaat die database weer weg.
- **Stand in v1:** aan. 110 bestanden buiten `toetsdb.mjs` roepen `toetsDatabase(` aan (eigen telling met zoeken in de `.mjs`-bestanden op 20 december 2026); drie daarvan zijn geen toets: `scripts/proef.mjs:31-32`, `klantportaal/proef.mjs:58` en `webofferte/proef-upload.mjs`.
- **Wie:** elk script dat de functie importeert. Geen rol of recht van het portaal.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; de functie `toetsDatabase({ eigenaar, leeg })` (`toetsdb.mjs:94-127`).
- **Regels:**
  - Het proces krijgt eerst een lagere prioriteit dan normaal; lukt dat niet, dan blijft de prioriteit zoals hij was (`toetsdb.mjs:96`).
  - De naam is `toets_<milliseconden>_<zes willekeurige tekens>` (`toetsdb.mjs:98`).
  - De rollen `dzt_uren_eigenaar` en `dzt_uren` worden aangemaakt met `LOGIN NOSUPERUSER`; bestaan ze al, dan gaat het script door (`toetsdb.mjs:102-104`).
  - De database krijgt als eigenaar `dzt_uren_eigenaar`, of de rol uit de parameter `eigenaar` (`toetsdb.mjs:94`, `toetsdb.mjs:116`).
  - De database is een kopie van het sjabloon (zie [TPO-09](tpo-09-het-sjabloon-van-gemigreerde-databases.md)), of leeg als `leeg` waar is, als de eigenaar een andere rol is of als er geen sjabloon is (`toetsdb.mjs:113-117`).
  - Het antwoord is `{ poort, naam, url(rol), opruimen }`; `url(rol)` geeft een verbindingstekst zonder wachtwoord op `127.0.0.1` (`toetsdb.mjs:126`).
  - De aanroeper zet zelf `UREN_PG` en `UREN_PG_EIGENAAR` op die verbindingsteksten (`toetsdb.mjs:15-16`, voorbeeld `toets.mjs:17-18`).
  - `opruimen` verwijdert de database met `psql` en `DROP DATABASE IF EXISTS … WITH (FORCE)`, hooguit één keer; een fout daarbij wordt genegeerd (`toetsdb.mjs:119-123`).
  - `opruimen` draait bij het einde van het proces; `SIGINT`, `SIGTERM` en `SIGBREAK` beëindigen het proces met code 130 (`toetsdb.mjs:124-125`).
- **Gegevens:** maakt een database in het toetscluster; geen tabellen van productie.
- **Toets:** geen eigen toets; `toets.mjs:15` en de andere toetsen gebruiken het.
- **Zekerheid:** `[gecontroleerd]`. Niet uitgevoerd.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toetsDatabase` | `toetsdb.mjs:94-127` |
| De rollen | `toetsdb.mjs:102-104` |
| `CREATE DATABASE` met of zonder sjabloon | `toetsdb.mjs:113-117` |
| `opruimen` | `toetsdb.mjs:119-125` |
