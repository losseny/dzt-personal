# Regels en ketens: open vragen en niet onderzocht

**Module:** [Regels en ketens](regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor Dennie of Losseny

1. Staan `ketens.postgres`, `ketens.beantwoord`, `ketens.wacht`, `ketens.volgende` en `mail.klaar_todo` in productie aan? De migraties beginnen op false (`migraties/1217-ketens-postgres.sql:7`, `migraties/303-mail-sync.sql:5-6`, `migraties/304-keten-vanzelf.sql:5-6`); het commentaar zegt dat PostgreSQL sinds 18 november 2026 de bron is (`ketens/routes.mjs:3`).
2. Is Notion voor de ketens en de todo's nog in gebruik? Zijn de geheimen `notion-lezen` en `notion-cc` ingetrokken (`server.mjs:1732-1737`)?
3. Wie past `regels/werkstromen.json` aan en hoe wordt dat gecontroleerd? De code zegt alleen dat Claude het schrijft, in git (`regels/routes.mjs:2`).
4. Is het scherm Ketens nog nodig, nu `#ketens` op het portaal naar Home gaat (`app.js:117`)? Waar rondt de eigenaar een keten af?
5. Draait het oude CC (ketting-cc) nog ergens? De code houdt er rekening mee (`ketens/mailsync.mjs:165-166`); `CLAUDE.md:827` zegt dat het sinds 18 november 2026 uit staat.
6. Moet de agent de signalen ooit zien, of `GET /api/regels` via een tool krijgen (`regels/routes.mjs:103`)?

## Buiten de code

7. Hoeveel treffers er in productie in `regel_treffer` staan en hoeveel schaduw-audits de rondes wacht en volgende schreven: niet onderzocht.
8. Of de urgent-push van een signaal in de praktijk aankomt: niet onderzocht.

## Niet onderzocht

9. Hoe het achtergrondregister `oordeel`, `reeks` en `reeks_sinds` bepaalt (`achtergrond.mjs`, module Achtergrond en AI).
10. Wat `leesOrdersVoorRegels` en `leesBijnaVerlopen` precies lezen (`orders/orders.mjs:133`, `licentie/licentie.mjs`).
11. Hoe `vrijeMomenten` vrije momenten zoekt (`agenda.mjs`), hoe `zetConcept` het concept in Gmail zet (`kantoor/motor.mjs`) en wat `klantWachtSinds` geeft (`mail/werklijst.mjs`).
12. Hoe Vandaag de ketens als zaken toont en welke acties erbij horen (`app.js:7903-8001`, `vandaag/`), behalve de aanroepen van deze module.
13. De toetsen zijn op koppen gelezen, niet per bewering.
