# Kansen: flags en instellingen

**Module:** [Kansen](kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `salesapp` | DZT Sales (`GET /api/salesapp`, `POST /api/salesappdeal`) en Acquisitie; uit = 404 | false | `migraties/1030-salesapp.sql:6-8`; `salesapp/routes.mjs:31`, `salesapp/routes.mjs:39`, `acquisitie/routes.mjs:27` |
| `cc.opvolgen` | Opvolgen (`GET` en `POST /api/opvolgen`), ook het opvolgconcept vanuit Sales; uit = 404. In `/api/ik` het veld `opvolgen` voor menu en teller | false | `migraties/504-opvolgen.sql:16-17`; `opvolgen/routes.mjs:17`, `opvolgen/routes.mjs:26`, `server.mjs:657` |
| `sales.eigen_pipeline` | Kansen lezen en schrijven voor iedereen behalve de eigenaar; op het portaal het menu Kansen | false | `migraties/006-koppelingen-en-flags.sql:9`; `salesdb/kansen.mjs:258`, `server.mjs:666` |
| `instelling` `acquisitie` `capaciteit` | Nieuwe gesprekken per week; 1 tot 50 | 10 | `migraties/1065-acquisitie.sql:56`; `acquisitie/routes.mjs:28`, `acquisitie/routes.mjs:99` |
| `finance.instelling.kansen` | Aanname van de kans per fase (gelezen, niet gezet) | niet in deze module; terugval `KANS_STANDAARD` Lead 10, Qualified 25, Proposal 50, Negotiation 75 | `salesapp/routes.mjs:43`, `salesapp/bord.mjs:12` |
| `config.sales_aud` | De Access-app van het Sales-adres; zonder: niemand binnen | geen | `server.mjs:431`, `server.mjs:1767`, `scripts/salesapp.mjs:15-16` |
| Geheim `cloudflare-kv` | Token om de aanvragen te lezen | geen | `webaanvraag/aanvraag.mjs:15`, `server.mjs:2215` |
| Geheim `notion-lezen` | Notion-leessleutel voor de import | geen | `scripts/sales-import.mjs:15` |

**Vaste grenzen uit de code**

| Grens | Waarde | Vindplaats |
|---|---|---|
| Stil voor Opvolgen | 10 dagen | `opvolgen/kern.mjs:13` |
| Volgende stap in Opvolgen hooguit vooruit | 365 dagen | `opvolgen/kern.mjs:15` |
| Opvolgmail voorstellen na | 45 dagen stil | `salesapp/kern.mjs:101`; in het scherm ook 45 en 10 (`salesapp/salesapp.js:111-112`) |
| Sluiting rood na | meer dan 7 dagen voorbij | `salesapp/salesapp.js:115` |
| Venster voor winkans en doorlooptijd | 12 maanden | `salesapp/kern.mjs:14` |
| Opvolgconcept | één per kans per dag | `opvolgen/routes.mjs:96-97` |
| AI-voorstel | één per kans per dag; tekst 120 tot 1500 tekens; model `sonnet`, 90 s | `salesapp/routes.mjs:108`, `salesapp/aivoorstel.mjs:7`, `salesapp/routes.mjs:37` |
| Lengtes van een kans | naam 200; samenvatting 400; dossierveld 20000; documentnummer 60; actie 200; contactnotitie 2000; notitie 4000; zoekterm 100 | `salesdb/kansen.mjs:45`, `salesdb/kansen.mjs:71-74`, `salesdb/kansen.mjs:219`, `salesdb/kansen.mjs:245`, `salesdb/kansen.mjs:286`, `salesdb/kansen.mjs:323` |
| Waarde | 0 tot 100.000.000 euro, twee decimalen | `salesdb/kansen.mjs:60` |
| Lijsten in het detail | 200 per soort | `salesdb/kansen.mjs:264-268` |
| Periode van Acquisitie; signaal houdbaar; signaal oud | 90; 90; 60 dagen | `acquisitie/kern.mjs:6-8` |
| Aanvragen per ronde; sleutels per ronde; pagina's namespaces; time-out | 25; 10.000; 20; 20 s | `webaanvraag/aanvraag.mjs:50`, `webaanvraag/aanvraag.mjs:74`, `webaanvraag/aanvraag.mjs:65`, `webaanvraag/aanvraag.mjs:41` |
| Aanvragen in Vandaag | hooguit 50 | `webaanvraag/aanvraag.mjs:101` |
| Afgekeurde sleutels bewaard | 100 dagen | `achtergrond.mjs:274` |
| Import: pagina's per lijst; diepte; blokpagina's | 50 van 100; 2 lagen; 10 | `salesdb/import.mjs:18-19`, `salesdb/import.mjs:34`, `salesdb/import.mjs:40` |
| Verversen van DZT Sales bij terugkeer | hooguit eens per 60 s | `salesapp/salesapp.js:795` |
| Zichtbare regels per groep in Klaar en Vandaag | 5 | `salesapp/salesapp.js:292` |

Op het toestel bewaart de module niets (zie [kansen.md](kansen.md)).
