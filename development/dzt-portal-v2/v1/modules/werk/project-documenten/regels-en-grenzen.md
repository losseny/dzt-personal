# Project-documenten: regels en grenzen

**Module:** [Project-documenten](project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Toegang

- **De documentatie** (`werk/projectdoc.mjs`): het team (`werk.gebruiken`) of een partner die aan het project gekoppeld is; nooit het agent-account; de vlag `werk` aan (`werk/projectdoc.mjs:164-166`). Zonder toegang 404 "onbekend", niet 403 (`werk/projectdoc.mjs:165`).
- **Documenten en de documentatiemap**: alleen het team, geen partner (`documenten/routes.mjs:57`, `docmap/docmap.mjs:141`).
- **Tweede slot voor de partner**: alleen de paden in `PARTNER_ROUTES` (`server.mjs:341-344`).
- **Op de hosts van het portaal**: de paden van deze module staan in `WERK_PAD` (`projectdoc`, `projectdocrij`, `projectdocpunt`, `projectdocgevonden`, `projectdocmelding`, `projectdocfoto`, `projectdocrapport`, `projectdocengineering`, `projectdockabels`, `projectdockabel`, `projectdockabellijst`, `projectdocschema`, `projectdocmodel`, `projectdoctekeningen`, `projectdoctekening`, `projectdocumenten`, `projectdocument`, `docmap`) (`server.mjs:250`, `server.mjs:276`, `server.mjs:1339`).
- **Neryx**: een eigen sleutel per box, vóór de identiteit; zonder geldige sleutel of met de vlag uit valt het verzoek door (`server.mjs:1474-1481`, `neryx/doc.mjs:71-84`).

## Weghalen alleen door de eigenaar

`alleenEigenaar`: `cc.eigenaar` en het e-mailadres gelijk aan `EIGENAAR` (`werk/projectdoc.mjs:162`). Geldt voor een regel (`werk/projectdoc.mjs:384`), een plek (`werk/projectdoc.mjs:217`), een foto (`werk/projectdoc.mjs:459`), een modelfoto (`werk/projectdoc.mjs:521`), een tekening (`werk/projectdoc.mjs:591`) en een kabel (`werk/projectdoc.mjs:675`). Een document kan niet weg, alleen op `vervallen` (`documenten/routes.mjs:6`).

## Nooit een wachtwoord naar buiten

- Het wachtwoord staat versleuteld; de lijst geeft alleen `heeft_wachtwoord` (`werk/projectdoc.mjs:85`); tonen kost een klik en een audit (`werk/projectdoc.mjs:395-401`).
- Geen login of wachtwoord in `projectdoc_versie` (`werk/projectdoc.mjs:143`), het rapport (`werk/projectdoc.mjs:778`), Neryx (`neryx/doc.mjs:88-90`), de MCP (`urenmcp/mcp.mjs:757-759`) of op het toestel (`werk/offline.js:23`, `werk/offline.js:50-51`).
- Een tekst die op een wachtwoord lijkt, wordt in een plek geweigerd (`werk/projectdoc.mjs:109`, `werk/projectdoc.mjs:117`, `werk/projectdoc.mjs:129`).
- Toon wachtwoord krijgt geen bon in `command_receipt` (`server.mjs:1137`).

## Gelijktijdig wijzigen

- `row_version` bij een document (`documenten/routes.mjs:107`), een regel, vervangen en weghalen (`werk/projectdoc.mjs:175-182`), een plek (`werk/projectdoc.mjs:203-204`) en een kabel (`werk/projectdoc.mjs:665`, `werk/projectdoc.mjs:679-680`). Een foto, een tekening, de stippen en meerdere kabels tegelijk gaan zonder versie.
- Koppelen van een document onder `pg_advisory_xact_lock(1191, project)` (`documenten/routes.mjs:79`).
- Kabels lezen met `FOR UPDATE` bij schrijven (`werk/projectdoc.mjs:152`); een project met `FOR NO KEY UPDATE` bij een tekening, een kabel en het inlezen (`werk/projectdoc.mjs:536`, `werk/projectdoc.mjs:634`, `werk/projectdoc.mjs:701`).

## Idempotentie

- Een document met dezelfde `drive_file_id` of dezelfde `bron` plus `extern_id` is hetzelfde record (`documenten/routes.mjs:80-81`, `migraties/1191-documenten.sql:17`, `migraties/1191-documenten.sql:31`).
- De documentatiemap: een map of bestand met dezelfde naam wordt niet opnieuw gemaakt (`docmap/docmap.mjs:51-61`); `drive_map_id` alleen als het leeg is (`docmap/docmap.mjs:86`).
- Een open waarneming van Neryx per box, soort en sleutel (`migraties/1425-neryx-documentatie.sql:35`).
- De import weigert een project dat al documentatie heeft (`werk/projectdoc-import.mjs:16`).
- Inlezen van kabels voegt samen per kabelnummer en haalt nooit iets weg (`werk/projectdoc.mjs:695-697`).

## Audit

Acties die deze module schrijft: `document.gekoppeld`, `document.bijgewerkt`, `document.gewijzigd` (`documenten/routes.mjs:91`, `documenten/routes.mjs:99`, `documenten/routes.mjs:116`); `project.docmap` (`docmap/docmap.mjs:89`); `projectdoc.nieuw`, `projectdoc.wijzig`, `projectdoc.vervang`, `projectdoc.voorklant`, `projectdoc.weg`, `projectdoc.wachtwoord`, `projectdoc.foto`, `projectdoc.fotoweg`, `projectdoc.modelfoto`, `projectdoc.modelfotoweg`, `projectdoc.tekening`, `projectdoc.tekeningwijzig`, `projectdoc.tekeningweg`, `projectdoc.kabel`, `projectdoc.kabels`, `projectdoc.kabelweg`, `projectdoc.engineering`, `projectdoc.punt.nieuw`, `projectdoc.punt.wijzig`, `projectdoc.punt.weg`, `projectdoc.melding.koppel`, `projectdoc.gevonden.toevoegen`, `projectdoc.gevonden.negeren` (`werk/projectdoc.mjs:196-682`); `neryx.bijgewerkt` (`neryx/doc.mjs:122`). In de audit staan ids, velden en codes, geen wachtwoord (`werk/projectdoc.mjs:399`, `documenten/routes.mjs:6`, `neryx/doc.mjs:9`). Een kabel neemt de oude en nieuwe stand mee (`werk/projectdoc.mjs:159-160`).

## Vaste grenzen

Zie [flags en instellingen](flags-en-instellingen.md) voor de getallen.

## Wat de module nooit doet

- Niets delen of verwijderen in Drive; de documentatiemap schrijft alleen onder de hoofdmap (`docmap/docmap.mjs:9`); de kopieerronde leest alleen (`documenten/routes.mjs:139`).
- Neryx wijzigt nooit stand, plek, notitie of login en haalt niets weg (`neryx/doc.mjs:8`).
- Een offerte wordt niet als document gekoppeld (`documenten/routes.mjs:85`, `documenten/routes.mjs:95`).
