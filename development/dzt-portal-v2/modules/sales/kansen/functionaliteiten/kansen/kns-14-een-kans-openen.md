# KNS-14 Een kans openen

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het detail van één kans: fase, eigenaar, waarde, kans, sluiting, klant, partner, project, de volgende actie, de open en afgevinkte acties, de contactmomenten, het dossier (vijf tekstvelden), de notities, de gekoppelde offertes, de historie en de brongegevens.
- **Stand in v1:** aan; zie KNS-13 voor de flag. `[gecontroleerd]`.
- **Wie:** de eigenaar (`cc.eigenaar` en het adres van de eigenaar) altijd; een ander alleen met de flag `sales.eigen_pipeline` aan en het recht `deal.lezen` (lezen) of `deal.schrijven` (schrijven); nooit het agent-account (`salesdb/kansen.mjs:255-260`). De keuzelijsten voor het formulier krijgt alleen wie mag schrijven (`salesdb/kansen.mjs:299-304`); de anderen zien het formulier uitgeschakeld (`salesapp/salesapp.js:543-555`, `salesapp/salesapp.js:629`).
- **Schermen:** DZT Sales, adres `#kans/<id>` (`salesapp/salesapp.js:538-630`, `salesapp/salesapp.js:776-782`). Links ernaartoe staan in het bord, de kanban, de forecast, het klantdossier, de kaart in Werk (`werk/scherm.js:728`) en het antwoord van Opvolgen (`salesdb/kansen.mjs:114`).
- **Routes, functie of taak:** `GET /api/kansen/:id` (`salesdb/kansen.mjs:296-306`); `detail` (`salesdb/kansen.mjs:261-274`).
- **Regels:** acties, contactmomenten, notities en historie elk hooguit 200, open acties en het nieuwste eerst (`salesdb/kansen.mjs:264-268`). Offertes op `offerte.deal_id`, nieuwste eerst (`salesdb/kansen.mjs:269`). De Notion-link wordt uit `notion_id` gemaakt (`salesdb/kansen.mjs:271`). Klanten in de keuzelijst: actief, of de huidige klant of partner; projecten van de klant en de partner; accounts zonder de agent (`salesdb/kansen.mjs:301-303`). Een twijfel uit de import staat als melding bovenaan, behalve bij Lost (`salesapp/salesapp.js:625`). Terug houdt filter, zoekterm en scrollpositie (`salesapp/salesapp.js:494`, `salesapp/salesapp.js:779`, `salesapp/salesapp.js:789`).
- **Gegevens:** leest `deal`, `deal_actie`, `deal_contact`, `deal_notitie`, `deal_historie`, `offerte`, `klant`, `project`, `gebruiker`, `externe_ref`.
- **Toets:** `salesdb/toets-kansen.mjs:41`, `salesdb/toets-kansen.mjs:54`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/kansen/:id'`, `detail`, `kansOpId` | `salesdb/kansen.mjs:296`, `salesdb/kansen.mjs:261`, `salesdb/kansen.mjs:129` |
| `kansDetailBlok`, `laadScherm` | `salesapp/salesapp.js:538`, `salesapp/salesapp.js:503` |
