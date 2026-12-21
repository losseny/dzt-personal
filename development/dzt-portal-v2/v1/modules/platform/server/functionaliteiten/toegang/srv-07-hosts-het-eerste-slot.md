# SRV-07 Hosts: welk adres welke paden doorlaat

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één proces bedient meerdere adressen. De host van het verzoek bepaalt welke paden bestaan en welke pagina op `/` staat. Wat op een adres niet in de lijst staat, krijgt 404 met `{ fout: 'onbekend' }`, nog voor de identiteit.
- **Stand in v1:** aan.
- **Wie:** geldt voor iedereen, ook de eigenaar.
- **Schermen:** geen eigen scherm; het bepaalt welke schil een adres toont.
- **Routes, functie of taak:** de constanten en de functies `urenMag`, `salesMag`, `portaalMag`, `urenMcpMag` (`server.mjs:223-277`) en de controles in de afhandeling (`server.mjs:1331-1348`, `server.mjs:1404`, `server.mjs:1577-1587`).
- **Regels:**

| Host (constante) | Wat er bestaat | Pagina op `/` | Vindplaats |
|---|---|---|---|
| `127.0.0.1:8096` en `localhost:8096` (`LOKAAL`) | alles; geen filter op host | `index.html` | `server.mjs:323`, `server.mjs:1187` |
| `app.dztechnologies.dev` (`PUBLIEK`) | alles; geen filter op host | `index.html` | `server.mjs:226`, `server.mjs:1187` |
| `uren.dztechnologies.dev` (`PUBLIEK_OUD`, `UREN`) | `UREN_PAD`, `UREN_SCHIL` en alles onder `/auth/` | `/urenapp` | `server.mjs:227`, `server.mjs:238-242`, `server.mjs:1335-1336`, `server.mjs:1583` |
| `learning.dztechnologies.dev` (`LEARNING`) | `LEARNING_PAD`, `LEARNING_SCHIL` en `/` | `/learning` | `server.mjs:231-235`, `server.mjs:1332-1333`, `server.mjs:1579-1582` |
| `service.dztechnologies.dev` en `projecten.dztechnologies.dev` (`SUPPORT`, `PROJECTEN`, samen `WERK_HOSTS`) | `WERK_PAD`, `WERK_SCHIL` en `/` | `/werk` | `server.mjs:247-251`, `server.mjs:1338-1339`, `server.mjs:1584` |
| `sales.dztechnologies.dev` (`SALES`) | `SALES_PAD`, `SALES_SCHIL` en `SLOT_PAD` | `/salesapp` | `server.mjs:255-258`, `server.mjs:1341-1342`, `server.mjs:1585` |
| `portal.dztechnologies.dev` (`PORTAAL`) | `portaalMag` (eigen lijst plus die van Uren, Werk en Learning), `portaalEigenaarMag`, `commandOpPortaal`, `WEBOFFERTE_PAGINA`, `SLOT_PAD` | `/portaal`; `/command` geeft `index.html` | `server.mjs:266-277`, `server.mjs:1258`, `server.mjs:1404`, `server.mjs:1586-1587` |
| `mijn.dztechnologies.dev` (`KLANT`) | `/`, `/welkom`, `/aanmelden`, `/.well-known/dzt-login.json`, `/auth/klant/…`, `KLANT_STATISCH`, de webofferte, de akkoordpagina, de offertelink, `/api/opleverakkoord/…`, `KLANT_ROUTES`, lettertypen, iconen en logo | `/mijn` | `server.mjs:356-361`, `server.mjs:1347-1348`, `server.mjs:1577` |
| `portal-mcp.dztechnologies.dev` en `uren-mcp.dztechnologies.dev` (`URENMCP`, `URENMCP_OUD`) | alleen `POST /mcp` en `POST /` | geen | `server.mjs:273-275`, `server.mjs:1294-1302` (SRV-08) |

  - Een host die in geen van deze lijsten staat, krijgt geen filter op pad maar ook geen identiteit: `maakWie` geeft dan `email: null` (`server.mjs:436`).
  - Op Learning wordt de lijst na de identiteit nog een keer getoetst (`server.mjs:1579-1582`).
  - Het eerste slot op het portaal laat de paden van Command en Sales door op pad en methode; wie het is beslist het tweede slot (SRV-13) (`server.mjs:1399-1404`).
  - Op elk adres behalve de MCP-hosts bestaan voor de hostfilters: `GET /api/health`, de lettertypen, `/logo-icon.png`, `/dzt-app.css`, `/dzt-schil.js`, `/logo-wit.png`, `/opslot.js` en de vaste link `/kennis/<32 hextekens>` (`server.mjs:1305`, `server.mjs:1321-1330`).
  - `basis` (het adres voor terugkeer-URL's) is `https://<host>` alleen voor `PUBLIEK` en `PUBLIEK_OUD`; voor elk ander adres is het `http://` met het lokale adres (`server.mjs:1318`). `veilig` is waar als `basis` met `https:` begint of de host `KLANT` is (`server.mjs:1319`).
- **Gegevens:** geen tabellen.
- **Toets:** `portaal/toets.mjs:3-50` (de lijsten van het portaal), `urenapp/toets.mjs:45-49` (de Uren-host), `toets.mjs:2742-2750` (`maakWie` per host). Beide moduletoetsen staan in de keten (`package.json:18`).
- **Zekerheid:** `[gecontroleerd]` voor de werking. De inhoud van de lange lijsten (`UREN_PAD`, `WERK_PAD`, `PORTAAL_PAD`, `PORTAAL_EIGENAAR_ROUTES`) is gelezen maar niet pad voor pad vergeleken met de routes van de modules `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Hostconstanten | `server.mjs:226-273`, `server.mjs:356` |
| `urenMag`, `salesMag`, `portaalMag` | `server.mjs:242`, `server.mjs:258`, `server.mjs:276` |
| Hostfilters in de afhandeling | `server.mjs:1331-1348`, `server.mjs:1404` |
| Startpagina per host | `server.mjs:1577-1587` |
