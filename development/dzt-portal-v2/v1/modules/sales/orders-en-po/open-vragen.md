# Orders en PO: open vragen en niet onderzocht

**Module:** [Orders en PO](orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens (Dennie, Losseny)

1. Staan de beleidssleutels `po` en `orders.inkoopstatus` in productie nog op `schaduw`, of op `aan`? Beide beginnen in de schaduw (`migraties/1136-po.sql:31`, `migraties/1157-orders-inkoopstatus.sql:19`).
2. Staat de flag `werk` in productie aan? Zonder die flag geven alle routes van inkooporders 404 (`inkooporder/inkooporder.mjs:119`, `migraties/1020-werk.sql:135`).
3. Is het bedoeld dat een PO die in de schaduw is verwerkt na het omzetten naar `aan` niet opnieuw wordt opgepakt (`po/po.mjs:234`)? Zie knelpunt 5.
4. Moet de PO-regel meer afzenders kennen dan de ene in `AFZENDERS` (`po/po.mjs:30-31`)?
5. Mag de agent nog bij orders (de functie `poort`) of niet (de server)? De code en het commentaar spreken elkaar tegen (`orders/orders.mjs:8-9`, `server.mjs:386-387`).
6. Wat gebeurt er met de Harvest-signalen en de Harvest-estimates na de overstap op 1 januari 2027 (`orders/orders.mjs:18-19`, `orders/orders.mjs:316`)?

## Buiten de code

7. Is `UREN_PYTHON` gezet op de server, of geldt het vaste pad (`po/po.mjs:28`)?
8. Is er een Drive-toestemming voor de documentatiemap (`inkooporder/inkooporder.mjs:168`)?
9. Hoeveel rijen staan er in `po_order`, `order_inkoop_actie` en `inkooporder` en met welke codes? Niet geteld.
10. Is het archief `harvest_factuur` gevuld? Leeg betekent "niet gelezen" in Orders (`harvest.mjs:217`).

## Niet onderzocht

- De documenten waar de code naar verwijst en die buiten de repo staan: `root-CLAUDE.md` ("PO binnen als regel") en `mail-toets.md` ("PO binnen") (`po/po.mjs:2`).
- `klanten/inkoop.mjs` (`orderTabel`, `inkoopRegel`, `leesInkoopWerk`), `werk/kern.mjs` (`blokkadesVan`), `kantoor/leveranciers.mjs` (`LEVERANCIERS`), `mail/notion-todo.mjs`, de conceptenlaag, `docmap/docmap.mjs`, `werk/projectdoc-rapport.mjs`, `factuur_pdf.mjs`: alleen de aanroep gelezen.
- De routes van Werk achter + Taak en `PUT /api/projectstappen/:id`.
- Hoe `mail/acties.mjs` de herkenning `order` met reden `dossier` zet.
- De toetsbestanden regel voor regel.
- Hoe de stand van `mail_actie_beleid` in het portaal wordt gezet.
