# Project-documenten: open vragen

**Module:** [Project-documenten](project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens

1. Is het de bedoeling dat een partner wachtwoorden van zijn project kan tonen en regels kan wijzigen (`server.mjs:342-343`, `werk/toets-partner.mjs:14`)?
2. Moeten projecten die in de schaduw zijn gezien een map krijgen als de documentatiemap op `aan` gaat (`docmap/docmap.mjs:110`)?
3. Mag de notitie van een plek in het installatierapport staan (`werk/projectdoc-rapport.mjs:103`)?
4. Is er een scherm gepland om een Drive-document te koppelen, of blijft dat via Claude (`documenten/routes.mjs:4`)?
5. Wat is de bedoeling van de twee plekken voor documenten: `documenten` en `projectdoc` met soort `document` (knelpunt 19)?

## Buiten de code (de stand in productie)

6. Welke stand heeft de instelling `project_docmap` en wat is `vanaf_id`?
7. Staan de vlaggen `projectdoc.punten`, `neryx.doc` en `neryx.doc.schrijven` aan?
8. Zijn de Drive-toestemmingen `google-drive-lezen` en `google-drive-docmap` gegeven? Hoeveel documenten staan op `geen_toestemming`, `fout` of `te_groot`?
9. Hoeveel Neryx-boxen zijn er en hoeveel open waarnemingen per soort?

## Niet onderzocht

- `werk/engineering.mjs` (de rekenregels van kabels, de xlsx-lezer en `engineeringHtml`) was bij het schrijven alleen op de genoemde regels gelezen, omdat het bij Projecten hoorde. Sinds het besluit van Losseny van 21 december 2026 hoort het bij deze module; het is op 21 december 2026 helemaal gelezen en beschreven in PDO-33, PDO-34, PDO-37, PDO-38 en PDO-39.
- `werk/offline.js` is alleen op de regels over de documentatie gelezen.
- Wat Mijn DZT met `voor_klant`, vervangingen en kabels doet (`klantportaal/routes.mjs`).
- `schrijf` en `intern` in `urenmcp/mcp.mjs`; de mutatielaag (`muteer`) van de server.
- De plannen in `plannen/` waar de code naar verwijst (buiten de repo).
- De andere lezers van `projectdoc` (kantoorscherm, licenties, vraag DZT, klanten, beveiliging, storingen).
