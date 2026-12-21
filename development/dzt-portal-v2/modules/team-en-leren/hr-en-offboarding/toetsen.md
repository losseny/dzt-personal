# HR en offboarding: toetsen

**Module:** [HR en offboarding](hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `hr/toets.mjs` | ja (`package.json:18`); los `npm run toets:hr` (`package.json:23`) | Keuring van medewerker, item en bestand (`hr/toets.mjs:9-24`); venster en stand (`hr/toets.mjs:26-43`); de MCP-tools tegen een nep-API (`hr/toets.mjs:46-63`); tegen een toetsdatabase: geen DELETE, categorie alleen bij plus of min, een andere admin en de agent 404, één map per account, eind voor start, `opdracht_id`, bestand in een sandbox, `row_version`, weghalen en terugzetten, plus en min, de cijfers, de audit zonder inhoud en geen bon (`hr/toets.mjs:65-158`) |
| `offboarding/toets.mjs` | ja (`package.json:18`); los `npm run toets:offboarding` (`package.json:169`) | De parser op de vaste pagina `offboarding/fixture-pagina.json` (`offboarding/toets.mjs:15-92`); het stoplicht op vaste dagen (`offboarding/toets.mjs:94-128`); tegen een toetsdatabase met een nep-Notion: toegang, lezen en bewaren, afvinken, Ongedaan, een liegende en een haperende Notion, een veranderde taak, een pagina die niet te lezen is, twee vinkjes tegelijk, een oudere lezing, ingesprongen taken, de ronde en geen sleutel (`offboarding/toets.mjs:130-322`) |
| `verlof/toets.mjs` | `[onbekend]` (niet nagekeken) | Contracturen en verlofrecht via `PUT /api/hr/:id`; een andere admin 404 (`verlof/toets.mjs:144-147`) |
| `eigenaarslot/toets.mjs` | `[onbekend]` (niet nagekeken) | Met het slot dicht geeft `GET /api/hr` 401 (`eigenaarslot/toets.mjs:120-124`) |
| `portaal/toets.mjs` | `[onbekend]` (niet nagekeken) | Het menu-item `/command#offboarding` alleen met `x.command` (`portaal/toets.mjs:619`) |
| `zoek/toets.mjs` | `[onbekend]` (niet nagekeken) | Zoeken doorzoekt Offboarding nooit (`zoek/toets.mjs:19`) |

Proef met de hand: `PROEF_OFFBOARDING=1` geeft een nep-Notion over de fixture (`scripts/proef.mjs:279-281`, `scripts/proef.mjs:396-398`; `CLAUDE.md:1866`).

## Wat de toetsen niet dekken, voor zover te zien

- De schermen `hrScherm`, `hrMap` en `hrCijfers` in `portaal/portaal.js` en het scherm `offboarding/scherm.js`: geen toets gevonden die ze uitvoert.
- De rode teller in het menu en de chip op Je dag (`app.js:346`, `offboarding/scherm.js:175`).
- De scripts `scripts/hr-vul.mjs` en `scripts/hr-plusmin.mjs`.
- De keuring op BSN en IBAN in `hr_schrijven` (`mcp-tools.mjs:693`): in `hr/toets.mjs:46-63` niet gevonden.
- Of de cijfers kloppen met wat `leesOpenWerk` en `seizoenStand` geven: de toets controleert alleen de vorm (`hr/toets.mjs:141-142`).
