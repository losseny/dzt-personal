# IDT-24 Slot per adres: op elk adres bestaat alleen zijn eigen deel

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op elk adres van het portaal bestaan alleen de paden van de schil die daar woont. Elk ander pad geeft 404, voor iedereen, nog voor de server kijkt wie het is.
- **Stand in v1:** aan (`server.mjs:1294-1348`).
- **Wie:** geldt voor iedereen op dat adres.
- **Schermen:** geen eigen scherm; `/` geeft per adres een andere schil (`server.mjs:1580`, `server.mjs:1583-1586`).
- **Routes, functie of taak:** geen route; de controles in de afhandeling van elk verzoek (`server.mjs:1294-1302`, `server.mjs:1332-1348`) met de lijsten `LEARNING_PAD`, `LEARNING_SCHIL`, `UREN_PAD`, `UREN_SCHIL`, `WERK_PAD`, `WERK_SCHIL`, `SALES_PAD`, `SALES_SCHIL` en `KLANT_STATISCH` (`server.mjs:233-258`, `server.mjs:361`).
- **Regels:** MCP-adressen: alleen `POST /mcp` en `POST /`, voor al het andere, ook de gezondheidsroute (`server.mjs:275`, `server.mjs:1293-1295`). `learning.`: alleen `LEARNING_PAD`, `LEARNING_SCHIL` en `/` (`server.mjs:1333`, opnieuw na de identiteit in `server.mjs:1579-1582`). `uren.`: alleen `urenMag` en de paden onder `/auth/` (`server.mjs:242`, `server.mjs:1336`). `service.` en `projecten.`: alleen `WERK_PAD`, `WERK_SCHIL` en `/` (`server.mjs:249`, `server.mjs:1338-1339`). `sales.`: alleen `salesMag` en de paden van het tweede slot (`server.mjs:258`, `server.mjs:1342`). `mijn.`: alleen de paden van het klantportaal, de webofferte en het akkoord (`server.mjs:1348`). `app.` heeft geen lijst per adres: daar bestaat alles van Command, met de sloten per rol erna. Voor deze controles zijn op elk adres te halen: de gezondheidsroute (`server.mjs:1305`), de lettertypen en het logo (`server.mjs:1321-1323`) en `/dzt-app.css`, `/dzt-schil.js`, `/logo-wit.png` en `/opslot.js` (`server.mjs:1326`). De routes binnen een lijst kijken zelf nog naar de rechten (`server.mjs:236-237`, `server.mjs:244-246`). Wat er in elke lijst staat, hoort bij de module van die schil; zie [koppelingen](../../koppelingen.md).
- **Gegevens:** geen.
- **Toets:** `urenapp/toets.mjs:45` (de host `uren.`); `salesapp/toets.mjs`, `learning/toets.mjs`, `werk/toets-service.mjs`, `urenmcp/toets.mjs`, `klantportaal/toets.mjs` gebruiken de lijsten (niet regel voor regel gelezen).
- **Zekerheid:** `[gecontroleerd]` voor de controles in `server.mjs`. Of elk pad in elke lijst nog een route heeft, is niet nagelopen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De controles per adres | `server.mjs:1332-1348` |
| De MCP-adressen | `server.mjs:1294-1302` |
| `urenMag`, `salesMag`, `urenMcpMag` | `server.mjs:242`, `server.mjs:258`, `server.mjs:275` |
| De schil op `/` per adres | `server.mjs:1579-1587` |
