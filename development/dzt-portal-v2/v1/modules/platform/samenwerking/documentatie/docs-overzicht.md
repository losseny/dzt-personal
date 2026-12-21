# Samenwerking: de bestanden in `docs/`

**Module:** [Samenwerking](../samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De map `docs/` telt 76 bestanden. Elk bestand staat hieronder één keer.

**Hoe gemaakt:** de lijst is uit de map gelezen en tegen deze tabel gecontroleerd `[gecontroleerd]`. Het aantal regels is geteld. De kolom Waarover komt uit de titel en de eerste regels van elk bestand; alleen `docs/AI_COLLABORATION.md` en `docs/overdracht/README.md` zijn helemaal gelezen. De kolom Hoort bij is ingedeeld tegen `aanpak/indeling.md`. Namen van klanten en personen en e-mailadressen uit de documenten zijn niet overgenomen; een naam in een bestandsnaam staat er als pad.

Geen van deze bestanden wordt door de server gelezen of geserveerd: `server.mjs` noemt `docs/` alleen in commentaar (`server.mjs:3`, `server.mjs:976`, `server.mjs:1606`, `server.mjs:1610`) `[gecontroleerd]`. De code verwijst er wel naar in commentaar, bijvoorbeeld `uren.mjs:2`, `facturen.mjs:2`, `google-login.mjs:2`, `overstap.mjs:4` en `locatie/routes.mjs:2`.

## Samenwerking tussen de agents

| Bestand | Regels | Waarover | Hoort bij (module) |
|---|---|---|---|
| `docs/AI_COLLABORATION.md` | 89 | De afspraken tussen Claude Code en OpenAI Codex van 15 december 2026: wie doet wat, branches, review, overdracht, toetsen, een rode keten, uitrol, andere sessies | samenwerking |
| `docs/CODEX_ONBOARDING.md` | 199 | De eerste dag voor Codex: wat het portaal is, de code, lokaal starten met de proefserver, toetsen, werkwijze, API-conventies | samenwerking |
| `docs/ARCHITECTURE.md` | 109 | De architectuur op 15 december 2026: het geheel, de repository, apps en hun bestanden, hoe een aanvraag loopt, database, servicewerkers, server-HTML, omgevingen, het slot op productie | samenwerking; raakt server, uitrol-en-bewaking |
| `docs/FRONTEND_BACKEND_CONTRACT.md` | 202 | Het contract tussen frontend en backend: algemene regels, `GET /api/ik`, statische paden en een paragraaf per route die een scherm van Codex raakt | samenwerking; raakt server, achtergrond-en-ai, uren, identiteit, verlof |
| `docs/overdracht/README.md` | 49 | De vorm van een aanvraag aan de backend, van een oplevering van een UI-wijziging en van het antwoord | samenwerking |
| `docs/overdracht/2026-12-16-ai-overzicht.md` | 43 | Overdracht van Codex: het AI-overzicht bij de achtergrondtaken, met een aanvraag aan de server | samenwerking; raakt achtergrond-en-ai |
| `docs/overdracht/2026-12-18-eigenaarslot.md` | 16 | Overdracht van Claude: de pagina van het tweede slot van de eigenaar | samenwerking; raakt identiteit |
| `docs/overdracht/2026-12-18-uren-per-taak.md` | 18 | Overdracht van Claude: uren per taak of ticket | samenwerking; raakt uren |
| `docs/overdracht/2026-12-19-command-naar-portaal.md` | 31 | Overdracht van Claude: Command naar het portaal | samenwerking; raakt command |
| `docs/overdracht/2026-12-19-verlof.md` | 19 | Overdracht van Claude: verlof, vrije uren en overwerk in de Uren-app | samenwerking; raakt verlof |

## Handboek voor een mens

| Bestand | Regels | Waarover | Hoort bij (module) |
|---|---|---|---|
| `docs/handboek/README.md` | 209 | Het begin van het handboek van 19 december 2026: wat het portaal is, hoe het draait (dienst, wachter, tunnel, database, back-up, geheimen, AI), waar alles staat, de harde grenzen, nakijkpunten | samenwerking; raakt uitrol-en-bewaking |
| `docs/handboek/moduleoverzicht.md` | 114 | Per map van de repo: waarvoor hij dient, de ingang, tabellen, toets en schakelaar | samenwerking |
| `docs/handboek/uitrollen.md` | 201 | Het stappenplan van worktree tot productie, de release note (stap 8), terugdraaien | uitrol-en-bewaking; samenwerking (release note) |
| `docs/handboek/storingsdraaiboek.md` | 246 | Wat te doen als het portaal weg is, traag is of een onderdeel stilvalt | uitrol-en-bewaking |

## Bouwplan, fasen en status van het begin (oktober 2026)

| Bestand | Regels | Waarover | Hoort bij (module) |
|---|---|---|---|
| `docs/DZT-Command-Center-Bouwplan-Claude-Code.md` | 2700 | Het integrale bouwdocument van 12 oktober 2026 (versie 1.0), de specificatie waar `CLAUDE.md:8` naar verwijst | samenwerking; raakt alle modules |
| `docs/status.md` | 115 | De actieve fase en vrijgave, bijgewerkt op 14 oktober 2026 | samenwerking |
| `docs/inventarisatie.md` | 82 | De inventarisatie van fase 0A (12 oktober 2026) | samenwerking |
| `docs/databronnen-en-eigenaarschap.md` | 39 | Per gegeven wie schrijft en wie leest (fase 0A) | datamodel; geheimen-en-koppelingen |
| `docs/design-referentie.md` | 44 | De gemeten designreferentie van fase 0A | schil |
| `docs/testnulmeting.md` | 49 | De testnulmeting van fase 0A | toetsen-en-poorten |
| `docs/fase-0b-opdracht.md` | 74 | De opdracht van fase 0B, het gezamenlijke fundament | samenwerking; raakt datamodel, identiteit |
| `docs/oplevering-0b.md` | 112 | De oplevering van fase 0B | samenwerking; raakt datamodel, identiteit |
| `docs/decisions/2026-10-12-doelbeeld-eigen-crm.md` | 43 | Het besluit van 12 oktober 2026 over het doelbeeld: één eigen CRM | klanten; samenwerking |
| `docs/cc-v4-migratieplan.md` | 178 | Het plan van 13 oktober 2026 om het Command Center op te nemen in DZT Uren | command |
| `docs/wachtrij-review-15okt.md` | 102 | De wachtrij na de integrale review van 15 oktober 2026 | samenwerking; raakt meer modules |
| `docs/archief/ketting-cc-CLAUDE.md` | 787 | De werkregels van het oude Command Center (v3.0), als archief | samenwerking (archief); raakt command, kansen, prive |

## Opdrachten en opleveringen per module

| Bestand | Regels | Waarover | Hoort bij (module) |
|---|---|---|---|
| `docs/module-1-uren-opdracht.md` | 74 | De opdracht van module 1, uren | uren |
| `docs/oplevering-module-1.md` | 144 | De oplevering van module 1 | uren |
| `docs/module-6-facturen-opdracht.md` | 147 | De opdracht van module 6, facturen; de Exact-koppeling is volgens de kop vervallen | facturen |
| `docs/module-kantoor-opdracht.md` | 147 | De opdracht van de module Kantoor | kantoor-motor |
| `docs/module-ketens-opdracht.md` | 90 | De opdracht van de module Ketens | regels-en-ketens |

## Onderzoeken, ontwerpen en plannen

| Bestand | Regels | Waarover | Hoort bij (module) |
|---|---|---|---|
| `docs/onderzoek-eigen-login.md` | 139 | Het plan voor een eigen login naast Cloudflare Access | identiteit |
| `docs/onderzoek-exact-api.md` | 166 | Onderzoek naar de API van Exact voor verkoopfacturen | facturen |
| `docs/vragen-fleur-exact.md` | 49 | Vragen aan de boekhouder over facturen naar Exact | facturen |
| `docs/ontwerp-exact-doorsturen.md` | 315 | Het ontwerp van facturen doorsturen naar Exact (de module is volgens `CLAUDE.md:1130` verwijderd) | facturen |
| `docs/onderzoek-offline.md` | 90 | Onderzoek naar offline werken met synchronisatie | command; uren |
| `docs/ontwerp-je-dag.md` | 311 | Het ontwerp van Je dag | vandaag-en-dag |
| `docs/plan-vandaag-assistent.md` | 143 | Het plan Vandaag als assistent | vandaag-en-dag |
| `docs/voorstel-doorzetten-inplannen.md` | 163 | Het voorstel Doorzetten, Inplannen en Volgen | vandaag-en-dag |
| `docs/lessen-19okt-assistent-en-ontwerp.md` | 227 | De lessen van 19 oktober 2026 over de assistent, het ontwerp en betrouwbaarheid | kantoor-motor; vandaag-en-dag |
| `docs/plan-locatie-assistent.md` | 1229 | Het plan voor de locatiebewuste assistent | werknemers-en-locatie |
| `docs/ontwerp-offerte-import.md` | 255 | Het ontwerp van offertes importeren uit een PDF | offertes |
| `docs/ontwerp-opvolgen-kaarten.md` | 232 | Het ontwerp van Opvolgen als klantkaarten | kansen |
| `docs/dzt-os-api-status.md` | 257 | De status van de assistent-API en de briefing op 25 oktober 2026 | assistent-en-gesprek |
| `docs/overstap-2027.md` | 56 | Het stappenplan van de overstap van Harvest per 1 januari 2027 | harvest-en-overstap |
| `docs/command-naar-portaal-19dec.md` | 40 | De inventaris van 19 december 2026: wat van Command naar het portaal is gegaan | command |
| `docs/intake-droogloop-19dec.md` | 123 | De uitkomst van een droogloop van de intake van de supportmailbox op 19 december 2026 | service |
| `docs/mega-prompt-vm.md` | 93 | Een opdrachttekst van 3 december 2026 voor een Claude-sessie op de kantoor-VM over de AI-route en de team-MCP (bevat e-mailadressen; niet overgenomen) | achtergrond-en-ai; uren-mcp |
| `docs/werk-fase1-dennie.md` | 189 | Wat de eigenaar zelf moet doen voor DZT Werk fase 1 op de host van Service | service |

## Stijl

| Bestand | Regels | Waarover | Hoort bij (module) |
|---|---|---|---|
| `docs/DESIGN_SYSTEM.md` | 70 | De wegwijzer van het design system: waar de stijl staat, tokens, componenten, standen, wijzigen | schil |
| `docs/dzt-stijl-norm.md` | 460 | De bindende ontwerpspecificatie van 31 oktober 2026 | schil |
| `docs/dzt-stijl-plan.md` | 496 | Het rapport en plan uit zeven stijlaudits | schil |
| `docs/dzt-stijl-audits.json` | 2521 | De ruwe bevindingen van de stijlaudits | schil |

## Handleidingen voor gebruikers

| Bestand | Regels | Waarover | Hoort bij (module) |
|---|---|---|---|
| `docs/uren-mcp.md` | 152 | Werken met Claude in DZT: koppelen en wat de koppeling kan | uren-mcp |
| `docs/aanwezigheid-iphone.md` | 205 | Thuis, kantoor of weg instellen op Cloudflare en de iPhone | werknemers-en-locatie |
| `docs/deel-iphone.md` | 102 | Een WhatsApp-bericht delen naar het portaal | gedeeld-uit-whatsapp |
| `docs/idee-iphone.md` | 125 | De idee-recorder op de iPhone | verslag-en-opnames |

## Mail (`docs/mail/`)

| Bestand | Regels | Waarover | Hoort bij (module) |
|---|---|---|---|
| `docs/mail/BEHEER.md` | 81 | Beheer en herstel van DZT Mail | mail-kern |
| `docs/mail/IMPLEMENTATIESTATUS.md` | 229 | De implementatiestatus van DZT Mail op 13 oktober 2026 | mail-kern |
| `docs/mail/onderzoek-inbox-13okt.md` | 62 | Onderzoek naar mail indelen in bakken en concepten door AI | mail-weging-en-concepten |
| `docs/mail/werklijst-concept.md` | 82 | Het concept Van mailbox naar werklijst | mail-kern |
| `docs/mail/werklijst-bouwopdracht.md` | 127 | De bouwopdracht van de werklijst | mail-kern |
| `docs/mail/pakket/START-HIER.md` | 144 | Het begin van het implementatiepakket van DZT Mail (13 oktober 2026) | mail-kern |
| `docs/mail/pakket/CLAUDE-pakket.md` | 25 | De uitvoeringsinstructies bij het pakket | mail-kern |
| `docs/mail/pakket/VERIFICATIE.md` | 41 | Het verslag van de verificatie van het pakket | mail-kern |
| `docs/mail/pakket/PACKAGE-MANIFEST.json` | 434 | Het manifest van het pakket | mail-kern |
| `docs/mail/pakket/contracts/openapi.json` | 5446 | Het voorgestelde contract van `/api/v1` | mail-kern |
| `docs/mail/pakket/contracts/proposed-schema.sql` | 409 | De voorgestelde vorm van de gegevens; volgens de kop geen migratie | mail-kern |
| `docs/mail/pakket/examples/api-scenarios.json` | 892 | Voorbeeldscenario's bij het contract | mail-kern |
| `docs/mail/pakket/docs/01-FUNCTIONELE-WERKING.md` | 130 | De functionele werking | mail-kern |
| `docs/mail/pakket/docs/02-DATA-EN-API.md` | 151 | Data, bevoegdheden en API | mail-kern |
| `docs/mail/pakket/docs/03-GMAIL-OAUTH-EN-SYNC.md` | 306 | Gmail aansluiten: OAuth, synchronisatie en ontvangst | mail-kern |
| `docs/mail/pakket/docs/04-CONCEPTEN-HANDTEKENING-EN-VERZENDEN.md` | 320 | Concepten, handtekeningen, beantwoorden en verzenden | mail-weging-en-concepten |
| `docs/mail/pakket/docs/05-KOPPELINGEN-EN-AUTOMATISERING.md` | 206 | Koppelingen en automatisering | mail-naar-werk |
| `docs/mail/pakket/docs/06-VM-DEPLOYMENT-EN-BEHEER.md` | 260 | Deployment op de VM en beheer | mail-kern; uitrol-en-bewaking |
| `docs/mail/pakket/docs/07-BOUWFASES-EN-ACCEPTATIE.md` | 151 | Bouwfasen en acceptatie | mail-kern |
