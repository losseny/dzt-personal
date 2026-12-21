# Mail naar werk: koppelingen

**Module:** [Mail naar werk](mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

| Module | Wat | Vindplaats |
|---|---|---|
| mail-kern | De routes van de facade die deze module aanroepen: het gespreksblad met `koppeling` en `projectvoorstellen`, `POST /threads/:id/projectvoorstel` en `/beslis`, `GET` en `POST /werkblok`, `POST /werkblok/weg`, `POST /threads/:id/actions/undo`, `POST /werkitems/:id/ongedaan`, het koppelen van een gesprek (`naZijnKeuze`); de werklijst met `dichteDagen` en `blokken`; het losse mailvenster | `mail/routes.mjs:662-667`, `mail/routes.mjs:689`, `mail/routes.mjs:698-711`, `mail/routes.mjs:737-743`, `mail/werk.mjs:103`, `mail/werklijst.mjs:373-375`, `mailclient/scherm.js:98-143` |
| mail-weging-en-concepten | De weging (`mail_weging`, bak `todo`), `isAutomaat` en `lijktPrive`, de actieronde die `mail_actie` plant en de herkenning van een offertewijziging aanroept, `nieuweTekst` en `vraagClaudeCli`, de concepten (`maakConcepten`, `schrijfAfsluiting`), `mail_actie_beleid`; de uitvoerder roept `voerWijzigingUit` uit `mail/offertewijziging.mjs` aan (sinds 21 december 2026 bestand van mail-weging-en-concepten, MLW-49); de droogloop `scripts/droogloop-offertewijziging.mjs` gebruikt `herkenWijziging`, `keurWijziging` en `stelVoor` | `mail/mailronde.mjs:18-19`, `mail/koppelregel.mjs:7`, `mail/acties.mjs:304-305`, `mail/notion-todo.mjs:17-19`, `mail/notion-todo.mjs:214-216`, `scripts/droogloop-offertewijziging.mjs:5`, `server.mjs:1904-1905` |
| Projecten en werk | `projectstap` en `volgendNr` (taken van de mailronde), het scherm Projecten met Uit mail, het projectlog (`project_log`, `POST /api/projectlog/:id/ongedaan`), de projectdocumenten (`documenten`), `maakTicket` voor een teamticket, `werk.schrijver` | `mail/mailronde.mjs:20`, `werk/scherm.js:1912-1942`, `werk/scherm.js:2330-2334`, `werk/projectlog.mjs:8`, `werk/projectlog.mjs:65-72`, `mail/notion-todo.mjs:21-22` |
| Klanten | `klantSleutels` wordt gebruikt door Nieuwe klant?, dat `mail_koppelregel` met reden `geen_klant` leest; `crmAan` en de toewijzing uit `klanten/kern.mjs` | `klanten/nieuw.mjs:14`, `klanten/nieuw.mjs:84-94`, `mail/koppelregel.mjs:6`, `mail/koppelregel.mjs:8` |
| Vandaag en Je dag | `vandaag/todo.mjs` gebruikt `maakLosseTodo` en `maakGesprekTodo`; `vandaag/moment.mjs` gebruikt `VRIJ` en `feestdag` en levert `dagsoort`; `vandaag/doorzet.mjs` gebruikt `TODO_BRON` en `mailLink` | `vandaag/todo.mjs:15`, `vandaag/moment.mjs:15`, `mail/planblok.mjs:31`, `vandaag/doorzet.mjs:21` |
| Uren | `fysiekePlek` en `REIS` uit `uren.mjs`; `isWerkdag` uit de herinnering van de Uren-app | `mail/planblok.mjs:26`, `mail/mailronde.mjs:21` |
| Agenda en vertrekadres | `leesAgenda`, `klok`, `dagVan`, `plusDagen`, `amsTijd` en het potlood (`maakPotlood`) uit `agenda.mjs`; `echteRoute` en `MAX_ROUTES_PER_DAG` uit `vertrekadres.mjs` | `mail/planblok.mjs:24-25`, `server.mjs:1723` |
| Kantoor | `COLLEGAS` en `maakIssue` uit `kantoor/linear.mjs`; `maakGesprekTodo` in de tips. De melding van een offertewijziging en de hulp uit de prijsaanvraag en `kantoor/offerte-binnen.mjs` horen sinds 21 december 2026 bij `mail/offertewijziging.mjs` (mail-weging-en-concepten) | `mail/notion-todo.mjs:20`, `kantoor/tips.mjs:26` |
| Reiskosten | Een todo en een werkblok via deze module | `reiskosten.mjs:15-16`, `server.mjs:1926-1931` |
| Groei (leren) | Een werkblok voor een leerstuk | `server.mjs:1010-1011`, `mail/planblok.mjs:444` |
| Teambord, locatie | Lezen `TODO_VLAG` of de tabel `todo` | `teambord/routes.mjs:25`; `locatie/herinnering.mjs` volgens [inventaris/tabellen/gebruik-per-tabel.md](../../../inventaris/tabellen/gebruik-per-tabel.md) |
| Notities, dossier, PO | `maakGesprekTodo` | `notitie-dossier.mjs:27`, `notitie-ai.mjs:15`, `po/po.mjs:25` |
| Inkoop | `FACTUURLABEL` | `inkoop/exact.mjs:19` |
| Andere modules met `feestdag` | Verlof, offboarding, escalatie, HR-cijfers, beveiliging, Amex, kantoorscherm, locatie, Open, stil | zie MLN-24 |
| Achtergrond | `SOORT` en `CLAIMT_PERIODE` | `achtergrond.mjs:39-41`, `achtergrond.mjs:60` |

## Extern

| Dienst | Wat gaat erheen en terug | Vindplaats |
|---|---|---|
| Claude (model `sonnet` via `vraagClaudeCli`) | Mailronde: onderwerp, project en de laatste vier berichten per gesprek; terug een oordeel in JSON. Werk project bij: de laatste zes berichten; terug één regel. De aanroep van de offertewijziging staat sinds 21 december 2026 bij mail-weging-en-concepten (MLW-48) | `mail/mailronde.mjs:179`, `mail/projectvoorstel.mjs:47` |
| Notion (`api.notion.com`) | Kleine to-do's zoeken, maken, lezen en bijwerken, zolang `todo.postgres` uit staat of voor wat niet in de tabel staat; de import | `mail/notion-todo.mjs:35`, `mail/notion-todo.mjs:50-63`, `mail/todo-db.mjs:75`, `mail/todo-db.mjs:113-138` |
| Gmail | Bijlagen ophalen; het factuur- of orderlabel zetten en weghalen; links naar `mail.google.com` in taken en todo's | `mail/projectbijlage.mjs:55`, `mail/notion-todo.mjs:268`, `mail/notion-todo.mjs:394`, `mail/mailronde.mjs:220`, `mail/notion-todo.mjs:36` |
| Google Drive | Mappen maken en bijlagen uploaden in de eigen map | `mail/projectbijlage.mjs:58-61`, `server.mjs:1890-1891` |
| Google Agenda | Lezen voor het werkblok; zetten, teruglezen en weghalen van werkblok en potlood | `mail/planblok.mjs:273`, `mail/planblok.mjs:325`, `mail/notion-todo.mjs:247` |
| Route-dienst (`echteRoute`) | Reistijd van het vertrekadres naar een plek | `mail/planblok.mjs:245` |
| Linear | Een teamticket als `werk.schrijver` uit staat | `mail/notion-todo.mjs:290-305` |

## Claude (MCP)

Deze module heeft geen eigen MCP-tools. De tools `todo_maken`, `todo_lezen`, `todo_ongedaan` en `todo_status` gaan via `vandaag/todo.mjs`, dat `maakGesprekTodo` uit deze module gebruikt (`mcp-tools.mjs:192`, `mcp-tools.mjs:212`, `mcp-tools.mjs:304`, `mcp-tools.mjs:309`, `vandaag/todo.mjs:149`). De beschrijving van `gesprek_lezen` en `gesprek_koppelen` noemt de koppelregel (`mcp-tools.mjs:292-300`).
