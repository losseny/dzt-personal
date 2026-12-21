# Kansen: open vragen en niet onderzocht

**Module:** [Kansen](kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Voor Dennie of Losseny**

- Staan de flags `salesapp`, `cc.opvolgen` en `sales.eigen_pipeline` in productie aan? Staan `sales_aud` en het geheim `cloudflare-kv` erin?
- Moet het recht `sales.gebruiken` nog een rol krijgen (`migraties/1030-salesapp.sql:9-10`)? Wie hoort `deal.schrijven` te hebben naast admin?
- Is de import van de Notion-Pipeline afgesloten (Notion archief), of draait hij nog?
- Moet het scherm Opvolgen in Command blijven naast Vandaag in Sales?
- Welke zones van Opvolgen (Net stil, Afgekoeld, Bijna vergeten) zijn besloten? Het commentaar zegt "voor te leggen aan Dennie" (`app.js:8558`).
- Wordt een actief feit of een vrijgegeven case ergens gebruikt? Zo ja, door wie?

**Buiten de code**

- Het formulier op neryx.io en de opslag in Cloudflare KV (90 dagen) staan in een andere repo (`webaanvraag/aanvraag.mjs:5`); niet onderzocht.
- De plannen waar de code naar verwijst staan buiten de repo: `plannen/sales-dashboard-29okt.md`, `plannen/acquisitie-uitbreiden-2nov.md`, `plannen/sales-naar-database-2nov.md`, `plannen/overzicht-per-module-3nov.md`, `plannen/dashboards-opschonen-19nov.md`, `plannen/klantreis-een-waarheid-20nov.md` (`salesapp/routes.mjs:2`, `acquisitie/routes.mjs:2`, `migraties/1070-sales-db.sql:1`, `salesapp/salesapp.js:101`, `salesapp/salesapp.js:337`, `migraties/1280-offerte-kans-koppelen.sql:1`).
- Het aantal kansen, aanvragen en leads in productie.

**Niet onderzocht**

- `docs/`: alleen gezocht op de namen van de module; treffers in onder meer `docs/ARCHITECTURE.md`, `docs/cc-v4-migratieplan.md`, `docs/command-naar-portaal-19dec.md`, `docs/FRONTEND_BACKEND_CONTRACT.md` en `docs/ontwerp-opvolgen-kaarten.md` zijn niet gelezen.
- De lezers van andere modules die DZT Sales gebruikt: `leesTrechter`, `stilleKlanten`, `openLeads`, `dossierLijst`, `kwartaalVoorBoard`, de klantdata, `GET /api/open`, `GET /api/orders`, `GET /api/todo`.
- `maakConcepten`, `metTransactie` en `vraagClaudeCli` (het AI-voorstel), `gmail.concept` (het opvolgconcept) en `inbox_meld`.
- De router in `server.mjs`: of een route in een transactie loopt (van belang voor KNS-05, KNS-11 en KNS-29).
- Hoe Financiën en Klanten de lezer `pipeline` en `leesKansen` gebruiken.
