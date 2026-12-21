# Kansen: regels en grenzen

**Module:** [Kansen](kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Eén schrijver**

- `salesdb/kansen.mjs` is de enige schrijver van een kans en zijn acties, contactmomenten en notities (`salesdb/kansen.mjs:6-8`). Het bord, Opvolgen en de Team-MCP roepen `wijzigKans`, `zetActie` of de route aan (`salesapp/routes.mjs:131`, `opvolgen/routes.mjs:78`, `opvolgen/routes.mjs:88`, `urenmcp/mcp.mjs:598-602`). De import schrijft als enige ernaast, met de hand en als eigenaar (`salesdb/import.mjs:105-141`).
- Niets in de gelezen code schrijft naar Notion (`salesdb/import.mjs:2`, `opvolgen/routes.mjs:3-4`). `actieProps` en `actieTeken` bouwen nog een Notion-regel, maar alleen de toets gebruikt `actieTeken` (`opvolgen/kern.mjs:86-99`, `opvolgen/toets.mjs:11`).

**Sloten**

- Elke route van de module weigert het agent-account (`salesdb/kansen.mjs:256`, `salesapp/routes.mjs:39`, `acquisitie/routes.mjs:27`, `webaanvraag/aanvraag.mjs:107`; Opvolgen via `cc.eigenaar` en het adres, `opvolgen/routes.mjs:26`).
- Een route die uit staat of niet voor de vrager is, geeft 404 `onbekend`, niet 403 (`salesdb/kansen.mjs:256-258`, `salesapp/routes.mjs:39`, `opvolgen/routes.mjs:26`, `acquisitie/routes.mjs:27`, `webaanvraag/aanvraag.mjs:107`). Alleen een ontbrekend recht `deal.lezen` of `deal.schrijven` en een niet-eigenaar in het bord geven 403 (`salesdb/kansen.mjs:259`, `salesapp/routes.mjs:82`).
- Het Sales-adres laat alleen `SALES_PAD` en `SALES_SCHIL` door, plus het tweede slot (`server.mjs:1342`); het hoort bij de adressen die zonder ontgrendeling dicht gaan (`server.mjs:319`).
- Op het portaal bestaan de Sales-paden alleen voor de eigenaar, behalve `GET /api/kansen(/:id)` met `deal.lezen` (`server.mjs:280`, `server.mjs:289-290`, `server.mjs:314-315`, `server.mjs:1550`).

**Idempotentie en versies**

- Opdracht-uuid per handeling: contactmoment en actie in de tabel zelf (`salesdb/kansen.mjs:222`, `salesdb/kansen.mjs:247`); Opvolgen in `deal_opvolging` (`opvolgen/routes.mjs:69-70`); het bord via `audit_event` (`salesapp/routes.mjs:92-93`). De notitie, de nieuwe kans en de handelingen van Acquisitie hebben geen opdracht.
- `PUT /api/kansen/:id` eist `versie`; een andere `row_version` geeft 409 (`salesdb/kansen.mjs:171`, `salesdb/kansen.mjs:314`). Het bord en Opvolgen sturen wat het scherm zag (`van`); staat de kans anders, dan 409 (`salesdb/kansen.mjs:172`).
- De import is idempotent op `notion_id` en raakt een in DZT bewerkte kans niet aan (`salesdb/kern.mjs:129-134`, `salesdb/import.mjs:118`).

**Alleen toevoegend**

- De app (`dzt_uren`) mag `deal_notitie`, `deal_historie` en `deal_contact` niet wijzigen of wissen en `deal_actie` en `deal` niet wissen (`migraties/1166-saleskansen.sql:93-97`). Een aanvraag van de website blijft staan; alleen de stand verandert (`webaanvraag/aanvraag.mjs:105`).

**Niets versturen, niets vanzelf**

- Geen route van deze module verstuurt mail. Het opvolgconcept is een Gmail-concept (`opvolgen/routes.mjs:8-9`); het AI-voorstel een concept in Command (`salesapp/aivoorstel.mjs:4-5`). Acquisitie verstuurt niets (`acquisitie/routes.mjs:3`). De aanvragen van de website maken geen klant of kans (`webaanvraag/aanvraag.mjs:8-9`).
- Een contactmoment komt alleen van een vastgelegd contact, nooit van een veldwijziging of de import (`salesdb/kansen.mjs:214`, `salesdb/import.mjs:7`).

**Privacy**

- Het e-mailadres van een kans gaat niet naar het scherm, alleen `heeftEmail` (`salesdb/kansen.mjs:91`, `salesdb/kansen.mjs:100`). De AI-samenvatting uit Notion verliest adressen (`opvolgen/kern.mjs:19-23`).
- Het model van het AI-voorstel krijgt geen adres, bedrag of eerdere mails (`salesapp/aivoorstel.mjs:3-4`).
- In audit en log alleen ids, veldnamen en codes, geen bedragen of teksten (`salesdb/kansen.mjs:13`, `salesdb/kansen.mjs:191`, `salesdb/kansen.mjs:328`, `salesapp/routes.mjs:132`, `webaanvraag/aanvraag.mjs:10`). De aanvragen van de website tonen adres en telefoon alleen aan de eigenaar (`salesapp/kern.mjs:128`).

**Audit-acties van de module**

`deal.aangemaakt`, `deal.gewijzigd`, `deal.contact`, `deal.actie`, `deal.actieklaar`, `deal.notitie` (`salesdb/kansen.mjs:191`, `salesdb/kansen.mjs:210`, `salesdb/kansen.mjs:227`, `salesdb/kansen.mjs:240`, `salesdb/kansen.mjs:249`, `salesdb/kansen.mjs:328`); `deal.status`, `deal.opvolgconcept` (`opvolgen/routes.mjs:80`, `opvolgen/routes.mjs:110`); `deal.status`, `deal.waarde`, `deal.kans`, `deal.sluiting`, `deal.aivoorstel` (`salesapp/routes.mjs:125`, `salesapp/routes.mjs:132`); `acquisitie.lead`, `acquisitie.afgemeld`, `acquisitie.wachtrij`, `acquisitie.capaciteit`, `acquisitie.feit`, `acquisitie.feitstatus`, `acquisitie.bewijs`, `acquisitie.bewijsstatus` (`acquisitie/routes.mjs:73-143`); `webaanvraag.stand` (`webaanvraag/aanvraag.mjs:115`).
