# SRV-15 Ingangen voor de identiteit

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een aantal verzoeken wordt afgehandeld voordat de server weet wie het is. Ze hebben een eigen sleutel, een eigen login of zijn openbaar. De server keurt alleen de vorm en geeft ze door aan de module.
- **Stand in v1:** aan; per ingang kan de module zelf een vlag toetsen.
- **Wie:** toestellen, bronnen en bezoekers zonder account van het portaal.
- **Schermen:** geen scherm van deze module.
- **Routes, functie of taak:** alle buiten de routetabel, in de volgorde van de code:

| Ingang | Wat de server doet | Module | Vindplaats |
|---|---|---|---|
| `PUT` onder `UPLOAD_PAD` | limiet per IP (`webupload <ip>`), daarna `webofferte.upload` | klantportaal | `server.mjs:1309-1314` |
| Pad `ASSISTENT` en alles eronder (niet op `KLANT`) | geeft door aan `assistent`, met een eigen JWT-controle | assistent-en-gesprek | `server.mjs:1315-1316` |
| `GET /kennis/<32 hextekens>` | 302 naar `kennisDoel(...)` | learning | `server.mjs:1328-1330` |
| Op `KLANT`: `/mijn-login.js`, `/welkom`, `/aanmelden`, `/.well-known/dzt-login.json` | pagina of sleutel van de klantlogin | klantportaal | `server.mjs:1351-1355` |
| Op `KLANT`: `POST /auth/klant/…` | vaste lijst van stappen, CSRF, vlag `KLANT_VLAG`, limiet per IP (`klant <ip>`), body tot 16.384 bytes | klantportaal | `server.mjs:1356-1373` |
| Op `KLANT`: de akkoordpagina en `POST /api/opleverakkoord/{code,in,rapport,akkoord}` | CSRF, limiet per IP (`opleverakkoord <ip>`), body tot 4096 bytes | project-uitvoering | `server.mjs:1376-1377`, `server.mjs:1390-1398` |
| Op `KLANT`: de linkpagina en `POST /api/offertelink` | CSRF, limiet per IP (`offertelink <ip>`), body tot 4096 bytes | klantportaal | `server.mjs:1380-1389` |
| `/auth/google`, `/auth/google/terug`, `POST /auth/uit` | alleen als de Google-login is meegegeven; limiet per IP; fouten worden een vaste code in `/?login=` | identiteit | `server.mjs:1405-1422` |
| `POST /api/seintje` | alleen met een geldige toestelsleutel; CSRF, body tot 1024 bytes, antwoord 204 | werknemers-en-locatie | `server.mjs:1424-1431` |
| `POST /api/wieiswaar/sein` | alleen met een geldige bronsleutel; CSRF, body tot 1024 bytes, antwoord 204 | profiel-en-team | `server.mjs:1432-1438` |
| `POST /api/werknemers/sein` | alleen met een geldige werkpleksleutel; CSRF, body tot 16.384 bytes, antwoord 204 | werknemers-en-locatie | `server.mjs:1439-1444` |
| `POST /api/rinkel/…` | sleutel in het adres; body tot 4096 bytes; eerst 200, dan verwerken | rinkel | `server.mjs:1445-1452` |
| `POST /api/idee` | toestelsleutel; antwoord 202 | verslag-en-opnames | `server.mjs:1453-1458` |
| `POST /api/deel` | toestelsleutel; antwoord 200 | gedeeld-uit-whatsapp | `server.mjs:1459-1464` |
| `/api/stemnotitie` en eronder | toestelsleutel; ingetrokken geeft 403; POST met CSRF en body tot 98.304 bytes, GET voor de status | verslag-en-opnames | `server.mjs:1465-1472` |
| `GET /api/neryx/documentatie`, `POST /api/neryx/waarneming` | sleutel per box; ingetrokken geeft 403; POST met CSRF en body tot 524.288 bytes | project-documenten | `server.mjs:1474-1481` |

- **Regels:**
  - Zonder geldige sleutel valt een verzoek door naar de gewone stroom en krijgt hetzelfde antwoord als een route die niet bestaat (commentaar `server.mjs:1424-1426`; de code keurt de sleutel in de voorwaarde van de `if`).
  - Het seintje en het sein van Wie is waar schrijven geen bon, geen audit en geen logregel (commentaar `server.mjs:1426`, `server.mjs:1433`); ze lopen buiten `muteer`.
  - De ingangen voor Rinkel, idee en deel doen geen CSRF-controle in `server.mjs` (`server.mjs:1447-1463`).
- **Gegevens:** geen tabellen in `server.mjs`.
- **Toets:** per module; in de gelezen kopregels van `toets.mjs` staat de Google-login (`toets.mjs:2771`).
- **Zekerheid:** `[gecontroleerd]` voor wat `server.mjs` doet. Wat elke ontvanger doet is niet gelezen. De toewijzing aan een module volgt `aanpak/indeling.md`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Blok voor de identiteit | `server.mjs:1309-1481` |
| Fabrieken van de ontvangers | `server.mjs:1083-1101`, `server.mjs:480-485`, `server.mjs:647-649` |
