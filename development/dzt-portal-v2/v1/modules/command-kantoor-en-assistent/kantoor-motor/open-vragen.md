# Kantoor-motor: open vragen en niet onderzocht

**Module:** [Kantoor-motor](kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens (Dennie, Losseny)

1. Staan `kantoor.motor`, `kantoor.meldingen`, `kantoor.afgehandeld`, `kantoor.offerte` en `board.tips` in productie aan? De migraties zetten ze op false (`migraties/201-kantoor.sql:61-62`, `migraties/508-kantoor-afgehandeld.sql:7`, `migraties/507-kantoor-offerte.sql:8`, `migraties/616-board-tips.sql:31`).
2. Wordt het scherm `#kantoor` nog gebruikt nu het op het portaal naar Concepten gaat (`app.js:121`)? Hoe vaak het Chief-gesprek op Vandaag de routes gebruikt, is uit de code niet te zien.
3. Moeten de dagzin, de pushes in de meldronde, `keurOverleg` en Vraag DZT van oktober blijven bestaan (zie knelpunt 6)?
4. Welke lijst van collega's voor toewijzen en statusvraag is bedoeld: twee of drie (knelpunt 3)?
5. Mag de kopie van `GET /api/kantoor` op het toestel staan (knelpunt 8)?
6. Wat staat er in `kantoor-kennis/<id>.md` op de server en wie houdt het bij (`kantoor/motor.mjs:50`)?
7. Draait de geplande taak die leads zoekt nog en waar staat hij (`kantoor/leads.mjs:2-3`)?
8. Roept een geplande taak `npm run kantoor:bericht` nog aan voor de LinkedIn-lijst van marketing, of is dat vervangen (`scripts/kantoor-bericht.mjs:2-3`, `docs/module-kantoor-opdracht.md:49`)?

## Buiten de code

- Of het stemmodel en `sherpa-onnx-node` op de server staan (`kantoor/stem.mjs:14`, `kantoor/stem.mjs:55-56`).
- De inhoud van `kantoor/dzt-voor-het-team.md` is strategie en niet overgenomen; of de eerste regel "goedgekeurd: ja" in productie zo staat, is niet nagegaan. Het bestand hoort sinds 21 december 2026 bij de module Assistent en gesprek (ASS-50); op het meetpunt staat de regel er (`kantoor/dzt-voor-het-team.md:1`).
- De instellingen `mailteam` en `leads_uitsluiten` in de productiedatabase.

## Niet onderzocht

- De bestanden van Kantoor-hulp (`kantoor/dossier.mjs`, `kantoor/offerte-binnen.mjs`, `kantoor/prijsaanvraag.mjs`, `kantoor/feedback*.mjs`, `kantoor/dashboardkeuze.mjs`).
- De aangeroepen routes en functies in andere modules: `vandaag/open.mjs`, `vandaag/dag.mjs`, `dag/routes.mjs`, `ketens/schrijf.mjs`, `opvolgen/routes.mjs`, `werk/lezers.mjs` (behalve regel 17 en 107-108), `mail/routes.mjs` (behalve regel 151), `groei/leerlijnen.mjs`, `ai-route.mjs`, `privacyfilter.mjs`.
- De scripts in `scripts/` buiten hun kop.
- De toetsbestanden regel voor regel.
- Welke voorvoegsels de rijen van Open hebben (knelpunt 9).
