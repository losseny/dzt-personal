# HR en offboarding: regels en grenzen

**Module:** [HR en offboarding](hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Toegang

- Alleen de eigenaar: recht `cc.eigenaar` en het e-mailadres van `EIGENAAR`, geen agent. Ieder ander krijgt 404 `onbekend`, ook een andere admin (`hr/routes.mjs:30`, `offboarding/routes.mjs:75`, `fit/routes.mjs:17`, `server.mjs:316`; e-mailadres niet overgenomen).
- De agent nooit (`AGENT_NOOIT`, `server.mjs:392-393`).
- HR op het portaaladres alleen via `PORTAAL_EIGENAAR_ROUTES` (`server.mjs:304`).
- Met het tweede slot dicht vervalt het e-mailadres van de eigenaar, dus ook HR en Offboarding (`eigenaarslot/slot.mjs:43`).
- De MCP-tools van HR alleen in de lokale MCP (`mcp-tools.mjs:74`, `mcp.mjs:274`).

## Wat de module nooit doet

- Nooit een HR-rij echt weghalen: de app heeft geen DELETE op `hr_medewerker` en `hr_item` (`migraties/1323-hr.sql:47-51`).
- Geen bon in `command_receipt` voor HR: de inhoud blijft alleen in `hr_item` (`server.mjs:1137`).
- Geen HR-gegevens op het toestel: `/api/hr` staat niet in `dztOffline.pagina` (`portaal/portaal.js:12`); `/api/offboarding` staat in `NIET_LOKAAL` (`offboarding/scherm.js:5`).
- Geen samengesteld cijfer in de stand (`hr/kern.mjs:97-99`; toets `hr/toets.mjs:43`).
- Offboarding schrijft in Notion alleen `to_do.checked` van één taak uit de laatste lezing (`offboarding/routes.mjs:99`, `offboarding/routes.mjs:109`).
- Offboarding wordt niet doorzocht (`zoek/zoek.mjs:19`).

## Audit

Alleen ids, map, status en standen; nooit de inhoud (`hr/routes.mjs:15`; toets `hr/toets.mjs:155-156`).

| Actie | Object | Details | Vindplaats |
|---|---|---|---|
| `hr.map` | `hr_medewerker` | `gebruiker` | `hr/routes.mjs:73` |
| `hr.map.wijzig` | `hr_medewerker` | `velden` (alleen namen) | `hr/routes.mjs:100` |
| `hr.item` | `hr_item` | `medewerker`, `map`, `bron` | `hr/routes.mjs:119` |
| `hr.item.wijzig`, `hr.item.weg`, `hr.item.terug` | `hr_item` | `map`, `status` | `hr/routes.mjs:137` |
| `notion.vink` | `notion_blok` | `van`, `naar`, `schrijven`, `teruggelezen` | `offboarding/routes.mjs:113` |

## Gelijktijdigheid en herhaling

- HR: `row_version` met `FOR UPDATE`; een andere versie geeft 409 (`hr/routes.mjs:90-93`, `hr/routes.mjs:126-128`).
- HR: dezelfde `opdracht_id` geeft hetzelfde item (`hr/routes.mjs:109-112`).
- Offboarding: één lezing tegelijk in het proces (`offboarding/routes.mjs:23`); twee vinkjes wachten op elkaar (`offboarding/routes.mjs:98`); een lezing die begon voor een vinkje schrijft het vinkje niet weg (`offboarding/routes.mjs:53-55`).
- Offboarding: een vinkje is een expliciete stand, nooit omdraaien; een herhaling doet niets (`offboarding/routes.mjs:92`, `offboarding/routes.mjs:107`).

## Privacy in de code

- In het log van de cijfers en van de lezing alleen een foutcode (`hr/cijfers.mjs:47`, `offboarding/routes.mjs:62`).
- `hr_schrijven` weigert een IBAN of een BSN dat de elfproef doorstaat (`mcp-tools.mjs:646-650`, `mcp-tools.mjs:693`).
- Een bestand opent met `content-security-policy: sandbox` (`hr/routes.mjs:145-146`).
- Volgens het commentaar staat de naam van wie vertrekt alleen in het antwoord van de server, niet in `scherm.js` (`offboarding/scherm.js:1`, `offboarding/kern.mjs:9`). Er staan wel namen hard in `offboarding/kern.mjs:18`, `offboarding/kern.mjs:22-26`, `offboarding/scherm.js:44-45` en `app.js:554` (namen niet overgenomen).
