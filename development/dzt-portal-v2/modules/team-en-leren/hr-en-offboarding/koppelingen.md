# HR en offboarding: koppelingen

**Module:** [HR en offboarding](hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

| Module | Wat | Vindplaats |
|---|---|---|
| `verlof` | Leest `hr_medewerker.contract_min` en `verlofrecht_min`; noemt wie nog geen contracturen heeft | `verlof/routes.mjs:137-138`, `verlof/beheer.mjs:15` |
| `uren` | Bron van de cijfers: `uur` en `uur_week` | `hr/cijfers.mjs:51-53` |
| `service` | `leesOpenWerk` en `perPersoon` (open, over de datum, stil); `werkitem` als bron | `hr/cijfers.mjs:8`, `hr/cijfers.mjs:54-55`, `hr/cijfers.mjs:59` |
| `projecten` | `projectstap` als bron van afgerond werk | `hr/cijfers.mjs:56-57` |
| `profiel-en-team` | `seizoenStand` en `kwartaalVan` (punten en plaats) | `hr/cijfers.mjs:9`, `hr/cijfers.mjs:60` |
| `learning` | `inLearning` en de tabellen van Learning | `hr/cijfers.mjs:11`, `hr/cijfers.mjs:61-71` |
| `kantoor-hulp` (check-in) | `feedback` met soort `week` | `hr/cijfers.mjs:58` |
| `mail-weging-en-concepten` | `werkdagenTussen` | `hr/cijfers.mjs:10`, `offboarding/kern.mjs:13` |
| `mail-naar-werk` | `feestdag` uit `mail/planblok.mjs`; `maakTodoNotion` als Notion-client van Offboarding | `hr/cijfers.mjs:12`, `offboarding/routes.mjs:16`, `server.mjs:1721` |
| `prive` | `isFitEigenaar` uit `fit/routes.mjs` als poort | `hr/routes.mjs:18`, `offboarding/routes.mjs:15`, `fit/routes.mjs:17` |
| `server` | `audit` en `eis` uit `hulp.mjs`; aanroep van de routes; geen bon; grootte van de invoer; STATISCH | `hulp.mjs:5`, `hulp.mjs:18-20`, `server.mjs:961`, `server.mjs:995`, `server.mjs:1137`, `server.mjs:1199`, `server.mjs:1621` |
| `identiteit` | `PORTAAL_EIGENAAR_ROUTES`, `AGENT_NOOIT`, de sloten van het portaaladres | `server.mjs:304`, `server.mjs:392-393`, `server.mjs:1404`, `server.mjs:1550` |
| `eigenaarslot` (tweede slot van de eigenaar) | Met het slot dicht geen toegang | `eigenaarslot/slot.mjs:32`, `eigenaarslot/slot.mjs:43` |
| `home` | Het portaal toont de HR-schermen en de router | `portaal/portaal.js:2517-2755`, `portaal/portaal.js:2795`, `portaal/portaal.js:2798` |
| `command` | Het scherm `#offboarding`, de teller, het overzicht en de chip op Je dag; `NIET_LOKAAL` | `app.js:254-255`, `app.js:345-346`, `app.js:554`, `app.js:3661-3662`, `app.js:5088`, `index.html:1886` |
| `schil` | HR en Offboarding in het portaalmenu | `dzt-schil.js:687`, `dzt-schil.js:690`, `dzt-schil.js:697` |
| `zoeken-en-inbox` | Zoeken doorzoekt Offboarding nooit | `zoek/zoek.mjs:19` |
| `uitrol-en-bewaking` | `scripts/hr-vul.mjs`, `scripts/hr-plusmin.mjs` (HRO-12); `scripts/proef.mjs` met een nep-Notion over de fixture | `scripts/proef.mjs:279-281`, `scripts/proef.mjs:396-398` |
| `geheimen-en-koppelingen` | Het geheim `notion-cc` | `server.mjs:1719` |

## Extern

| Dienst | Wat gaat erheen en terug | Vindplaats |
|---|---|---|
| Notion API | `GET /v1/blocks/<id>/children` (lezen van de pagina), `GET /v1/blocks/<id>` (één taak vers lezen), `PATCH /v1/blocks/<id>` met alleen `to_do.checked` | `offboarding/routes.mjs:30`, `offboarding/routes.mjs:101`, `offboarding/routes.mjs:109` |
| `www.notion.so` en `linear.app` | Alleen links op het scherm (Open in Notion, Open in Linear); er wordt niets heen gestuurd | `offboarding/kern.mjs:16-18`, `offboarding/scherm.js:97-98` |

## Claude (MCP)

| Tool | Wat | Vindplaats |
|---|---|---|
| `hr_lezen` | Mappen of één map met stand, cijfers en items | `mcp-tools.mjs:653-668` |
| `hr_schrijven` | Map maken of bijwerken, item toevoegen, wijzigen of weghalen | `mcp-tools.mjs:670-707` |

Alleen in de lokale MCP (`mcp-tools.mjs:74`, `mcp.mjs:274`). Voor Offboarding is er geen MCP-tool.
