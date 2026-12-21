# MCP-01 Het adres en de aanmelding van de koppeling

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een collega koppelt Claude aan een eigen adres van het portaal en meldt zich aan met zijn eigen account. Op dat adres bestaat alleen het MCP-verzoek; de rest van het portaal bestaat er niet.
- **Stand in v1:** aan: de twee hosts staan vast in de code (`server.mjs:273-274`). Zonder `config.urenmcp_aud` geeft het adres 503 (`server.mjs:417`, `server.mjs:433`, `server.mjs:1297`). Of die waarde in productie gezet is, is `[onbekend]`.
- **Wie:** iedereen met een geldige aanmelding via de eigen Access-app van dit adres en een actief account (`server.mjs:1296-1299`). Wat hij daarna mag, keurt elke tool zelf.
- **Schermen:** geen scherm; de collega vult het adres in bij de connectors van Claude (`docs/uren-mcp.md:6-11`, `[alleen documentatie]`).
- **Routes, functie of taak:** `POST /mcp` en `POST /` op de hosts `URENMCP` en `URENMCP_OUD` (`server.mjs:273-275`, `server.mjs:1293-1302`). Dit is geen route in de routetabel: `server.mjs` handelt de host af voor al het andere.
- **Regels:** De host wordt gekeurd voor de gezondheidsroute, de statische bestanden en de schil (`server.mjs:1293-1294`). Alleen `POST` op `/mcp` of `/` mag door (`urenMcpMag`, `server.mjs:275`). Een andere methode op die twee paden geeft 405; elk ander pad geeft 404 (`server.mjs:1295`). De identiteit komt uit de kop `cf-access-jwt-assertion`, gekeurd tegen de eigen Access-app (`server.mjs:417`, `server.mjs:433`). Het oude en het nieuwe adres gebruiken dezelfde keuring (`server.mjs:274`, `server.mjs:433`). Zonder e-mailadres uit de keuring: 401, of 503 als de keuring niet kan (`server.mjs:1296-1297`). Zonder actief account: 403 (`server.mjs:1298-1299`). De gebruiker gaat daarna door `eigenaarSlot.poort` (`server.mjs:1300-1301`). Het commentaar zegt dat de eigenaar hier een gewone medewerker is als het tweede slot aan staat (`server.mjs:1300`); de werking van `poort` in `eigenaarslot/slot.mjs:110` is niet gelezen `[onbekend]`.
- **Gegevens:** leest `gebruiker` via `gebruiker(id)` in `server.mjs:1298` (functie niet gelezen).
- **Toets:** `urenmcp/toets.mjs:61-77` (blok "het adres").
- **Zekerheid:** `[gecontroleerd]`; de werking van `eigenaarSlot.poort` en van `maakAccessCheck` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `URENMCP`, `URENMCP_OUD`, `isMcpHost`, `urenMcpMag` | `server.mjs:273-275` |
| de afhandeling van de host | `server.mjs:1293-1302` |
| `maakWie` met `urenmcpAud` | `server.mjs:410`, `server.mjs:417`, `server.mjs:433`, `server.mjs:1767` |
