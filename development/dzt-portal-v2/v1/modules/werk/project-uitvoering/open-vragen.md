# Project-uitvoering: open vragen en niet onderzocht

**Module:** [Project-uitvoering](project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens

1. Staat de vlag `werk` in productie aan? Zonder die vlag geven oplevering, pakbon en Onderweg 404 (`migraties/1020-werk.sql:135`).
2. Op welke projecten staat de oplevering aan en op welke bronnen staat `dagstatus` aan? (`scripts/oplevering.mjs`, `voortgang_bron.dagstatus`).
3. Staat `ontvangst.verzendmail` nog op schaduw en `oplevering.akkoord.mail` nog uit? Is het de bedoeling dat in de schaduw vervoerder en datum al bij de regel staan (knelpunt 4)?
4. Wat is de stand van het beleid `orders.inkoopstatus`, dat bepaalt of een licentie vanzelf binnen gaat?
5. Moet de DKIM-controle aan (punt 293, `licentie/licentie.mjs:213`)?
6. Hoort de licentielijst bij het project (deze module) of bij Sales: het overzicht is alleen voor de eigenaar op `/sales` (`licentie/licentie.mjs:342-348`), de kaart op de projectpagina voor het team.
7. Moet een stagiair Onderweg ook op `app.` kunnen openen (knelpunt 3)?

## Buiten de code

- De stand in productie: hoeveel bronnen, opleveringen, pakbonnen, ontvangstrijen en licenties er zijn en hoe vaak de rondes fouten geven `[onbekend]`.
- Of de afzenders en de opmaak van de Milestone-PDF's nog kloppen met wat de parser verwacht `[onbekend]`.

## Niet onderzocht

- `werk/projectdoc-rapport.mjs`, `werk/projectdoc.mjs` (`installatieVan`), `werk/engineering.mjs` (`leesXlsx`), `orders/inkooptaken.mjs` (`inkoopArtikelen`), `orders/inkoopstatus.mjs` buiten `isDigitaal`, `po/po.mjs`, `mail/concepten.mjs`, `mail/naar-gmail.mjs`, `klantportaal/klantmail.mjs`, `klantportaal/scherm.js` (wat Mijn DZT van Voortgang en oplevering toont), `push.mjs`, `drive.mjs`, `gmail.mjs`, `factuur_pdf.mjs`.
- De migraties `1331-project-auto.sql` buiten de licentiedelen en `1470-licenties-overzicht.sql` na regel 36.
- De toetsbestanden regel voor regel.
- `klanten/team.mjs` en `werk/projectauto.mjs`, die volgens de inventaris ook `licentie` lezen ([inventaris/tabellen/gebruik-per-tabel.md](../../../inventaris/tabellen/gebruik-per-tabel.md), regel 131).
- `regels/routes.mjs` (`leesPakbonnen`) en de rest van `regels/kern.mjs`.
