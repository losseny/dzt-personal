# Projecten: open vragen en niet onderzocht

**Module:** [Projecten](projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Wat alleen een mens kan beantwoorden (Dennie, Losseny):

- Welke vlaggen staan in productie aan: `werk`, `werk.schrijver`, `projecttaken.notion`, `klantportaal`? En welke stand heeft `project_auto` (de migratie begint in de schaduw)?
- Wordt `POST /api/projectstappen/:id/af` nog ergens gebruikt, of is hij overbodig naast de PUT?
- Moet wie projectleider mag zijn vast in de code staan (`COLLEGAS`), of uit de rechten komen?
- Beantwoord (besluit Losseny, 21 december 2026): hoort `werk/engineering.mjs` bij Projecten of bij Project-documenten? En `werk/aanvulling.mjs`, `werk/dubbel.mjs` en `werk/partner.mjs` bij Service of bij Projecten? Antwoord: `werk/engineering.mjs` bij Project-documenten, `werk/dubbel.mjs` en `werk/partner.mjs` bij Projecten, `werk/aanvulling.mjs` blijft bij Service (zie [indeling](../../../aanpak/indeling.md)).
- Beantwoord (besluit Losseny, 21 december 2026): hoort Vraag update en de overdracht (`werk/overleg.mjs`) bij Projecten of bij Service? De `CLAUDE.md`-sectie staat onder Service. Antwoord: bij Service (SVC-61 tot en met SVC-64).
- Verplaatst (21 december 2026) naar de [open vragen van Service](../service/open-vragen.md), omdat ze over `werk/overleg.mjs` gaan: of `werk.overdracht` in productie aan staat, hoe een overdracht ontstaat nu het scherm geen knop heeft om er een te maken; en of het leiderschap van een project bij de overdracht hoort (de code doet het, `CLAUDE.md:2822` zegt van niet).

Wat buiten de code ligt:

- Hoeveel projecten, taken en notities er in productie zijn en of de Notion-database Projecttaken gekoppeld is (`projecttaak_notion.bron`).
- Welke rollen in productie `werk.gebruiken`, `werk.beheren`, `beheer.stamdata` en `notitie.schrijven` hebben (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

Niet onderzocht:

- `werk/scherm.js` buiten de delen van Projecten (de router alleen op de regels van de paden); `werk/offline.js` alleen de regels met projectpaden.
- `werk/kern.mjs` buiten de gebruikte constanten en functies (`verdeel`, `blokkadesVan`, `ligtBij`, `urgentieSort` niet gelezen); `werk/aanvulling.mjs` alleen de kop; `werk/partner.mjs`, `werk/foto.mjs`, `werk/support.mjs` (`kennisVoor`), `klus/templates.mjs`, `learning/kennis.mjs` (`bewaarKennis`), `klanten/documenten.mjs` (`pdfUit`, `magZichtSql`), `mail/projectlog-regel.mjs`, `push.mjs`, `agenda.mjs`.
- De database-triggers voor de inbox op `projectstap` en `projectstap_opmerking` (`inbox_meld`, `inbox_genoemd`).
- `urenmcp/mcp.mjs` alleen op de aanroepen van deze routes; de tooldefinities niet helemaal.
- De toetsbestanden regel voor regel.
- `CLAUDE.md` alleen de secties over projecten P3, projectsoort, Service zonder Linear, de projectpagina opgeruimd en de Team-MCP; `docs/` niet (`docs/werk-fase1-dennie.md` alleen op naam gezien). Dat `docs/overdracht/` alleen op naam is gezien en hoeveel overdrachten er in productie zijn, staat sinds 21 december 2026 bij Service.
- De plannen in `plannen/` waar de code naar verwijst (buiten de repo).
