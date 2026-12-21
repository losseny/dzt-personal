# Kansen: koppelingen

**Module:** [Kansen](kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Andere modules**

- Offertes (`sales.mjs`, `sales/`): Opvolgen leest per kans de nieuwste offerte op `offerte.deal_id` en het detail van een kans de offertes (`opvolgen/routes.mjs:46-47`, `salesdb/kansen.mjs:269`); DZT Sales leest `GET /api/offertes` voor Klaar en Vandaag (`salesapp/routes.mjs:54`, `salesapp/salesapp.js:345`) en `offerte_versie` voor Stand (`salesapp/routes.mjs:50`). De import koppelt offertes aan een kans op `notion_deal_id` (`salesdb/import.mjs:137`). Een trigger koppelt een nieuwe offerte aan de enige kans van de klant met dat documentnummer (`migraties/1280-offerte-kans-koppelen.sql:9-21`). De Gmail-koppeling van Offertes maakt het opvolgconcept (`opvolgen/routes.mjs:4-5`, `server.mjs:592`). De pagina `/sales` stuurt `#vandaag` naar `/salesapp#vandaag` (`sales/sales.js:150-153`). In de documentatie hoort `sales.mjs` bij de module Offertes ([aanpak/indeling.md](../../../aanpak/indeling.md), regel 90).
- Orders en PO: Vandaag in Sales leest `GET /api/orders` voor Hapert (`salesapp/salesapp.js:345`, `salesapp/salesapp.js:353`).
- Kantoor (`kantoor/`): de LinkedIn-leads (`openLeads`, `kantoor_lead`), de trechter (`leesTrechter`), de stille klanten (`stilleKlanten`) en de offertedossiers (`dossierLijst`) komen van het Kantoor (`salesapp/routes.mjs:19-20`, `server.mjs:188`, `opvolgen/routes.mjs:13`). Acquisitie leest en telt `kantoor_lead` en schrijft er niet in (`acquisitie/routes.mjs:30`, `acquisitie/routes.mjs:38-48`). Het Kantoor roept `POST /api/opvolgen` in het proces aan voor een dealstap en een dealconcept en gebruikt `keurActie` (`server.mjs:604`, `kantoor/kern.mjs:9`, `kantoor/kern.mjs:563`); het leest de lijst van Opvolgen (`server.mjs:633`).
- Klanten (`klanten/`): het laatste mailcontact per klant telt mee voor "dagen stil" (`server.mjs:592`); de klantdata geeft namen van contactpersonen en Notion-klanten voor het bord (`salesapp/routes.mjs:60`, `salesapp/routes.mjs:65-67`); `GET /api/klanten` voor de stille klanten (`salesapp/routes.mjs:56`). De klantprofielen lezen de kansen via `leesKansen` (`klanten/routes.mjs:31`, `klanten/routes.mjs:62`) en gebruiken `PIPELINE_BRON` (`klanten/kern.mjs:10`).
- Werk (`werk/`, `klanten/team.mjs`): het klantdossier leest `GET /api/werkklant/:id` voor de contactpersonen (`salesapp/salesapp.js:509`); links naar `/werk#klant/<id>`, `/werk#project/<id>` en `/werk#projecten` (`salesapp/salesapp.js:493`, `salesapp/salesapp.js:658`, `salesapp/salesapp.js:743`). Werk toont een kaart Kansen op de klantkaart en de projectpagina (`werk/scherm.js:715-733`, KNS-24).
- Financiën: het kwartaaldoel (`kwartaalVoorBoard`) in Stand voor de eigenaar en de aanname per fase uit `finance.instelling.kansen` (`server.mjs:1002`, `salesapp/routes.mjs:43`); Financiën krijgt de lezer `pipeline` (`server.mjs:993`).
- Mail: de conceptstapel (`GET /api/v1/concepten`) voor Klaar (`server.mjs:1001`); het AI-voorstel wordt een concept via `maakConcepten` en `metTransactie` en het model via `vraagClaudeCli` (`salesapp/routes.mjs:27-29`). De spamlijst `mail_afzender_regels` voor de adreskeuring (`opvolgen/routes.mjs:99`, `salesapp/routes.mjs:111`).
- Vandaag: Open (`GET /api/open`) voor geld en dossiers in Vandaag in Sales (`salesapp/routes.mjs:57`); `GET /api/todo` voor de todo's op High (`salesapp/salesapp.js:345`).
- Inbox: het belletje van een aanvraag via `inbox_meld` met app `sales` en soort `aanvraag` (`webaanvraag/aanvraag.mjs:93-94`, `migraties/1225-webaanvraag.sql:26-30`); de schil laadt `/inbox.js` (`salesapp/salesapp.html:172`).
- Schil en Home: `dzt-schil.js` levert `h`, `vul`, `toast` en `api` en het menu (`salesapp/salesapp.js:11`, `dzt-schil.js:672`, `dzt-schil.js:677`); het portaal toont `/#kansen` (`portaal/portaal.js:2579-2591`). Command stuurt `#opvolgen` op het portaal naar `/salesapp#vandaag` (`app.js:121`).
- Fit: `isFitEigenaar` bepaalt wie de eigenaar is voor DZT Sales, Acquisitie en de aanvragen (`fit/routes.mjs:17`, `salesapp/routes.mjs:18`, `acquisitie/routes.mjs:19`, `webaanvraag/aanvraag.mjs:13`).
- Team-MCP (`urenmcp/mcp.mjs`): de tool `ticket_naar_sales` leest of maakt een kans via `GET /api/kansen/:id` of `POST /api/kansen` (`urenmcp/mcp.mjs:598-602`, `urenmcp/mcp.mjs:1210`).
- Geheimen en koppelingen: `NOTION_BRONNEN` uit `koppeling.mjs` (`salesdb/kansen.mjs:16`, `salesdb/import.mjs:12`); de geheimen `cloudflare-kv` en `notion-lezen` (`scripts/webaanvraag.mjs:9`, `scripts/sales-import.mjs:7`).
- Uitrol en bewaking: de scripts in `scripts/` (KNS-12, KNS-25, KNS-38).

**Extern**

- Notion: alleen lezen, alleen door de import met de hand: de Pipeline, de Opvolg-acties en de inhoud van de pagina's (`salesdb/import.mjs:15-42`). De id's van de twee databronnen staan in de code (`opvolgen/kern.mjs:11-12`). In het detail van een kans een link naar `www.notion.so` (`salesdb/kansen.mjs:271`).
- Gmail: het opvolgconcept als concept, nooit verstuurd (`opvolgen/routes.mjs:107`).
- Cloudflare KV (`api.cloudflare.com`): de aanvragen van neryx.io, alleen lezen, met een eigen token (`webaanvraag/aanvraag.mjs:19`, `webaanvraag/aanvraag.mjs:40-47`); het token wordt bij opslaan nagegaan bij Cloudflare (`scripts/webaanvraag.mjs:30`).
- Cloudflare Access: een eigen Access-app voor het Sales-adres (`server.mjs:431`).
- Een taalmodel via `vraagClaudeCli` (`sonnet`) voor het AI-voorstel (`salesapp/routes.mjs:37`); wat er precies heen gaat staat in KNS-11.

**Claude (MCP)**

- Geen eigen MCP-tool. De tool `ticket_naar_sales` van de Team-MCP gebruikt de kansroutes (zie hierboven).
