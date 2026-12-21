# Tweede lezer: uren-en-reizen

**Hoort bij:** [tweede-lezer.md](tweede-lezer.md). **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Steekproef:** 13 van de 1897 beweringen in dit domein, getrokken met `scripts/steekproef.py` (startwaarde 20261221).

**Oordeel:** `klopt`, `klopt deels` of `klopt niet`, met in de toelichting wat er in de code staat.

| # | Functionaliteit | Soort | Bewering | Oordeel | Toelichting |
|---|---|---|---|---|---|
| 1 | [VRL-13 Het saldo tijd-voor-tijd](../../modules/uren-en-reizen/verlof/functionaliteiten/vrl-13-het-saldo-tijd-voor-tijd.md) | Regels | Nooit uitbetaald en niet naar de salarisverwerking staat in commentaar `[alleen documentatie]` (`verlof/routes.mjs:7`, `migraties/1550-verlof.sql:6`) | klopt | Alleen commentaar: `verlof/routes.mjs:7` zegt "nooit uitbetaald"; `migraties/1550-verlof.sql:6` zegt "niet uitbetaald, niet naar VCSW". Dat VCSW de salarisverwerking is, staat niet op deze regels. In `verlof/` staat geen code die het afdwingt. |
| 2 | [VRL-08 Aanvragen goedkeuren of afwijzen](../../modules/uren-en-reizen/verlof/functionaliteiten/vrl-08-aanvragen-goedkeuren-of-afwijzen.md) | Regels | Audit `verlof.goedkeuren` of `verlof.afwijzen` met de stand (`verlof/routes.mjs:237`) | klopt | `audit(c, ik, `verlof.${actie}`, ..., { status })` op `verlof/routes.mjs:237`; dezelfde regel schrijft ook `verlof.intrekken`. |
| 3 | [URN-15 Beoordelen: de lijst van ingediende weken](../../modules/uren-en-reizen/uren/functionaliteiten/urn-15-beoordelen-de-lijst-van-ingediende-weken.md) | Schermen | Command `#beoordelen` (`app.js:1587-1604`) | klopt | `toonBeoordelen` staat op `app.js:1587-1604`: ingediende weken en de laatste weken van het team. |
| 4 | [URN-42 Offline in Command: uren in de wachtrij](../../modules/uren-en-reizen/uren/functionaliteiten/urn-42-offline-in-command-uren-in-de-wachtrij.md) | Schermen | Command (`app.js:5096-5300`). | klopt deels | De reeks is de offline-laag van Command, geen scherm: `WACHTBAAR` (`app.js:5096`), `zonderServer`, `metWachtrij`, notities lokaal en `KLAARZETTEN`. Het blok offline begint al op `app.js:5082` en `klaarzetten` loopt door tot ongeveer `app.js:5314`; de grens 5300 valt midden in die functie. |
| 5 | [DEC-01 Bonnen van een periode lezen](../../modules/uren-en-reizen/declaraties/functionaliteiten/dec-01-bonnen-van-een-periode-lezen.md) | Wie | de eigen bonnen met `decl.eigen`; die van een ander met `rit.overzicht` (`declaraties.mjs:78`). | klopt | `declaraties.mjs:78`: eigen gebruiker `decl.eigen`, een ander `rit.overzicht`, anders 403. |
| 6 | [DEC-07 Een bon corrigeren na goedkeuring](../../modules/uren-en-reizen/declaraties/functionaliteiten/dec-07-een-bon-corrigeren-na-goedkeuring.md) | Routes, functie of taak | `corrigeerbaar` (`hulp.mjs:74-87`). | klopt | `corrigeerbaar` staat in `hulp.mjs:74-87` en wordt voor een bon aangeroepen in `declaraties.mjs:130`. |
| 7 | [DEC-20 De dagmail aan de eigenaar](../../modules/uren-en-reizen/declaraties/functionaliteiten/dec-20-de-dagmail-aan-de-eigenaar.md) | Routes, functie of taak | `dagmail` (`declaraties/bundel.mjs:125-143`), aangeroepen in `bundelRonde` (`declaraties/bundel.mjs:155`) | klopt | `dagmail` op `declaraties/bundel.mjs:125-143`; aangeroepen in `bundelRonde` op regel 155 (alleen als de instelling aan staat en er een relay is). |
| 8 | [HAR-15 Harvest afkoppelen](../../modules/uren-en-reizen/harvest-en-overstap/functionaliteiten/har-15-harvest-afkoppelen.md) | Regels | zonder sleutel logt hij `al_afgekoppeld` en stopt zonder fout (`scripts/harvest-afkoppelen.mjs:22-23`) | klopt | `scripts/harvest-afkoppelen.mjs:22-23`: zonder token of account `log({ status: 'al_afgekoppeld' })` en `process.exit(0)`. |
| 9 | [URN-46 De schakelaars van Uren zetten op de server](../../modules/uren-en-reizen/uren/functionaliteiten/urn-46-de-schakelaars-van-uren-zetten-op-de-server.md) | Schermen | geen scherm; `npm run uren -- …` (`scripts/uren.mjs:1-13`) | klopt | `scripts/uren.mjs:1-13` is commentaar met de opdrachten `npm --prefix C:\dzt-uren run uren -- ...`; geen scherm. |
| 10 | [MCP-60 feedback_geven: feedback op het portaal](../../modules/uren-en-reizen/uren-mcp/functionaliteiten/zoeken-notities-portaal/mcp-60-feedback-geven.md) | Routes, functie of taak | roept `POST /api/feedback` aan (`urenmcp/mcp.mjs:519`, `kantoor/feedback.mjs:194`). | klopt | `urenmcp/mcp.mjs:519` roept `intern('POST /api/feedback', ...)` aan (een interne aanroep, geen HTTP); de route staat op `kantoor/feedback.mjs:194`. |
| 11 | [MCP-14 mijn_werk: je open projecttaken en tickets](../../modules/uren-en-reizen/uren-mcp/functionaliteiten/werk/mcp-14-mijn-werk.md) | Routes, functie of taak | tool `mijn_werk` (`urenmcp/mcp.mjs:1117-1119`), functie `mijnWerk` (`urenmcp/mcp.mjs:530-535`) | klopt | `registerTool('mijn_werk', ...)` op `urenmcp/mcp.mjs:1117-1119`; `async mijnWerk(ik)` op 530-535. |
| 12 | [MCP-59 notitie_aanvullen: tekst onderaan een notitie](../../modules/uren-en-reizen/uren-mcp/functionaliteiten/zoeken-notities-portaal/mcp-59-notitie-aanvullen.md) | Regels | Er is geen tool om een notitie te wijzigen of weg te halen (`urenmcp/mcp.mjs:473`, `urenmcp/mcp.mjs:1427-1445`). | klopt | Commentaar op `urenmcp/mcp.mjs:473` ("nooit wijzigen of verwijderen"); in het blok `g.notities` (1427-1445) staan alleen `notities_zoeken`, `notitie_lezen`, `notitie_schrijven` en `notitie_aanvullen`. |
| 13 | [RIT-10 Ritten nalopen](../../modules/uren-en-reizen/ritten-en-reiskosten/functionaliteiten/ritten/rit-10-ritten-nalopen.md) | Stand in v1 | aan; geen flag (`ritnalopen.mjs:18-54`). | klopt | `GET /api/ritnalopen` op `ritnalopen.mjs:18-54` kijkt alleen naar het recht `rit.eigen`; geen vlag in het bestand. |

## Uitkomst

**Gelezen door:** tweede lezer (AI-agent, model Opus), 21 december 2026.

| Oordeel | Aantal |
|---|---|
| klopt | 12 |
| klopt deels | 1 |
| klopt niet | 0 |

De vindplaatsen en regelnummers kloppen bijna allemaal precies. De enige afwijking is URN-42: een reeks regels met de offline-laag van Command wordt als scherm opgegeven en de grens valt midden in een functie.
