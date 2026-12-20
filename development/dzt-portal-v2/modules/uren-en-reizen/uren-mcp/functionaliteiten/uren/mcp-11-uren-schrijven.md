# MCP-11 uren_schrijven: uren in je eigen week zetten

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude zet één of meer uren in de eigen week van de collega, bijvoorbeeld uit een Excel. Per regel komt terug of het lukte. Een uur kan ook aan een ticket of aan een projecttaak hangen.
- **Stand in v1:** achter de flag `uren.mcp` (beginwaarde `false`, `migraties/1111-uren-mcp.sql:8-9`). De tool staat altijd in `tools/list` (`urenmcp/mcp.mjs:1544`) en weigert bij de aanroep als de flag uit staat (`urenmcp/mcp.mjs:124`). De stand in productie is `[onbekend]`. De velden `ticket` en `taak` vragen ook de groep werk (`urenmcp/mcp.mjs:345-347`).
- **Wie:** de kring met het recht `uur.eigen` (`urenmcp/mcp.mjs:120`, `urenmcp/mcp.mjs:123`). Altijd het eigen account: een ander `gebruiker_id` wordt geweigerd (`urenmcp/mcp.mjs:133`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude. Het geschreven uur toont "via Claude" in de Uren-app (`urenapp/urenapp.js:517`) en in Command (`app.js:708`).
- **Routes, functie of taak:** tool `uren_schrijven` (`urenmcp/mcp.mjs:1076-1086`), functie `schrijven` (`urenmcp/mcp.mjs:334-371`); roept `POST /api/uren` of, met een ticket, `POST /api/werk/:id/uren` aan (`urenmcp/mcp.mjs:363`).
- **Regels:** De tool keurt eerst (`keur`, `urenmcp/mcp.mjs:121-125`): het account zit in de kring, het heeft `uur.eigen` en `uren.mcp` staat aan. Eén tot `MAX_PER_DAG` (200) regels per aanroep (`urenmcp/mcp.mjs:336`, `urenmcp/mcp.mjs:1085`). Elke regel heeft een eigen transactie en een eigen uitslag; een fout in één regel stopt de andere niet (`urenmcp/mcp.mjs:338-339`, `urenmcp/mcp.mjs:354`, `urenmcp/mcp.mjs:368`). `taak` en `ticket` kunnen niet samen (`urenmcp/mcp.mjs:345`). Bij `ticket` moet de sleutel een ticket zijn, geen projecttaak (`urenmcp/mcp.mjs:348-349`). Zonder omschrijving bij een ticket wordt de notitie "<sleutel> · <titel>", afgekapt op 2000 tekens (`urenmcp/mcp.mjs:353`). Het plafond van 200 schrijfacties per dag wordt binnen de transactie geteld (`urenmcp/mcp.mjs:355`, `urenmcp/mcp.mjs:145-150`). `keurRegel` (`urenmcp/mcp.mjs:151-162`): geldige datum, 1 tot 1440 hele minuten, een project-id en een taak-id, een notitie van hooguit 2000 tekens, een bestaand project, niet privé (notitie, projectnaam en klantnaam tegen `PRIVE`) en samen met wat er die dag al staat hooguit 1440 minuten. Staat er voor die persoon al een regel met dezelfde dag, project, taak, duur en notitie die geen correctie is, dan komt er geen tweede: het antwoord geeft het bestaande id met `staat_er_al` (`urenmcp/mcp.mjs:359-361`). Met `taak` gaat de sleutel als `koppel` mee naar de route (`urenmcp/mcp.mjs:362`). Na het schrijven zet de tool `uur.bron` op `claude` (`urenmcp/mcp.mjs:364`) en schrijft hij de audit `urenmcp.geschreven` met `bron` en bij een ticket het id van het werkitem (`urenmcp/mcp.mjs:365`). De overige keuringen (week open, project en taak actief) doet de aangeroepen route; die is hier niet beschreven (`urenmcp/mcp.mjs:8-9`).
- **Gegevens:** leest `project`, `klant`, `uur`, `werkitem`, `audit_event`; schrijft `uur.bron` en `audit_event`. Het uur zelf schrijft de route.
- **Toets:** `urenmcp/toets.mjs:94-108` (blok "projecten en schrijven"), `urenmcp/toets.mjs:129` (een ingediende week), `urenmcp/toets.mjs:175-178` (plafond), `urenmcp/toets.mjs:235` en `urenmcp/toets.mjs:253` (ticket en taak).
- **Zekerheid:** `[gecontroleerd]` voor wat `urenmcp/mcp.mjs` doet; de routes `POST /api/uren` en `POST /api/werk/:id/uren` horen bij andere modules.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `schrijven` | `urenmcp/mcp.mjs:334` |
| `keurRegel` | `urenmcp/mcp.mjs:151` |
| `binnenPlafond` | `urenmcp/mcp.mjs:145` |
| `vind` | `urenmcp/mcp.mjs:229` |
| `eigen` | `urenmcp/mcp.mjs:133` |
| het schema | `urenmcp/mcp.mjs:1081-1085` |
