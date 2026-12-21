# UIT-38 Beheerscripts van andere modules

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Gewijzigd (21 december 2026):** de scripts in deze lijst horen sinds het besluit van Losseny van 21 december 2026 in de indeling bij hun eigen module en zijn daar beschreven. Welke module en welke functionaliteit: [controle/indeling-nagelopen/doorgevoerd.md](../../../../../controle/indeling-nagelopen/doorgevoerd.md). De tekst hieronder is de lijst van voor de verplaatsing.

- **Wat:** de map `scripts/` bevat naast de scripts van deze module (UIT-01, UIT-35, UIT-36, UIT-37) een script per onderdeel van het portaal: schakelaars zetten en lezen, sleutels maken, een eenmalige import, een droogloop of een meting. Ze horen inhoudelijk bij de module van dat onderdeel en zijn hier alleen als groep beschreven.
- **Stand in v1:** aan; elk script is een losse opdracht.
- **Wie:** wie een terminal heeft op de server. 32 van de scripts openen de database met de eigenaar-rol (`openDb({ rol: 'eigenaar' })`), bijvoorbeeld `scripts/kantoor.mjs:37` en `scripts/eigenaar-slot.mjs:14`; het commentaar geeft als reden dat de app zelf schakelaars en sleutels niet kan zetten (`scripts/kantoor.mjs:4`, `scripts/eigenaar-slot.mjs:1`).
- **Schermen:** geen scherm; veel hebben een eigen `npm run <naam>` in `package.json`.
- **Routes, functie of taak:** geen routes.
- **Regels:**
  - Het vaste patroon van een schakelscript: `stand` toont, `aan` of `uit` werkt een rij in `feature_flag` bij (`scripts/kantoor.mjs:46-50`). 18 scripts raken `feature_flag`.
  - Geen van de scripts in `scripts/` roept `eisProductie` aan (gezocht op de naam). Welke database een script raakt, hangt af van de omgeving: zonder `UREN_PG` of `UREN_PG_EIGENAAR` verbindt `openDb` met de database `dzt_uren` op `127.0.0.1:5432` (`db.mjs:17-26`).
  - De scripts en de module waar ze bij horen, volgens hun kopregel:

| Script | Onderdeel volgens de kopregel |
|---|---|
| `scripts/codex.mjs` | de publicatieroute voor Codex (`codex/`) |
| `scripts/concept-meting.mjs` | meting van AI-concepten in Mail |
| `scripts/deel.mjs` | Gedeeld uit WhatsApp (`deel/`) |
| `scripts/droogloop-offertewijziging.mjs` | droogloop van de offertewijziging uit mail |
| `scripts/eigenaar-slot.mjs` | het tweede slot van de eigenaar (`eigenaarslot/`) |
| `scripts/fit.mjs`, `scripts/groei.mjs`, `scripts/verbouwing.mjs` | privéonderdelen (alleen de vindplaats; inhoud niet beschreven) |
| `scripts/harvest-afkoppelen.mjs`, `scripts/harvest-betaald.mjs` | Harvest en facturen |
| `scripts/hr-plusmin.mjs`, `scripts/hr-vul.mjs` | HR (alleen de vindplaats; inhoud niet beschreven) |
| `scripts/idee.mjs` | de idee-recorder (`idee/`) |
| `scripts/inkoop.mjs` | inkoopfacturen terugvullen (`inkoop/`) |
| `scripts/intake-droogloop.mjs` | droogloop van de intake van Service |
| `scripts/kantoor.mjs`, `scripts/kantoor-bericht.mjs`, `scripts/kantoor-leads.mjs`, `scripts/vraag.mjs` | Kantoor en Vraag DZT |
| `scripts/ketens.mjs` | ketens (`ketens/`) |
| `scripts/klantmail.mjs` | de mail van de klantlogin (`klantportaal/`) |
| `scripts/learning.mjs` | Learning |
| `scripts/licentie-import.mjs` | licenties |
| `scripts/locatie.mjs` | Locatie |
| `scripts/mail.mjs`, `scripts/mail-tekstherstel.mjs` | Mail |
| `scripts/marketing.mjs` | Marketing |
| `scripts/meldingen.mjs` | meldingen aan de eigenaar |
| `scripts/neryx-box.mjs` | de map `neryx/` |
| `scripts/offerte-versie-samenvoegen.mjs` | offertes |
| `scripts/oplevering.mjs` | de oplevering per project |
| `scripts/opvolgen.mjs`, `scripts/sales-import.mjs`, `scripts/salesapp.mjs`, `scripts/webaanvraag.mjs` | Sales |
| `scripts/rinkel.mjs` | Wie belt er (`rinkel/`) |
| `scripts/sleutel-mcp.mjs` | het geheim van de MCP op afstand |
| `scripts/stemnotitie.mjs` | stemnotities |
| `scripts/strategie.mjs` | Strategie (alleen de vindplaats; inhoud niet beschreven) |
| `scripts/triage.mjs` | de triagezeef |
| `scripts/uren.mjs` | de schakelaars van Uren (beschreven in de module Uren, URN-46) |
| `scripts/werk.mjs` | Werk |
| `scripts/werknemers.mjs` | AI-werknemers |

- **Gegevens:** per script verschillend; hoort bij de module van het onderdeel.
- **Toets:** niet onderzocht per script.
- **Zekerheid:** `[gecontroleerd]` voor de lijst en de kopregels; van deze scripts is alleen `scripts/kantoor.mjs` en `scripts/eigenaar-slot.mjs` helemaal gelezen. Wat elk script precies doet is hier `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het patroon van een schakelscript | `scripts/kantoor.mjs:33-57` |
| Een script dat alleen op de server een stand zet | `scripts/eigenaar-slot.mjs:10-29` |
