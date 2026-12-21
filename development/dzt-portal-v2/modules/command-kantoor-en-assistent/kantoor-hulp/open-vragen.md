# Kantoor-hulp: open vragen en niet onderzocht

**Module:** [Kantoor-hulp](kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens (Dennie, Losseny)

1. Staan het beleid `opvolgconcept`, `dossierofferte` en `prijsaanvraag` in productie op uit, schaduw of aan? En de flags `kantoor.offerte` en `kantoor.motor`? En het recht `prijsaanvraag` van de secretaris?
2. Zijn de pushes van het dossier en van de offerte binnen bewust uit sinds de bundels (`server.mjs:1814`), of hoort een deel daarvan in de bundels terug te komen?
3. Waar komt een voorstel van de soort `opvolgconcept` in het Kantoor vandaan? Hoort de stand `voorstel` in `opvolg_code` en `calculator_code` ergens gezet te worden (knelpunten 2 en 3)?
4. Hoe vaak draait de geplande feedbackronde, met welke instructie? Gebruikt hij `feedback-werk.mjs`? De instructie staat buiten de repo (`CLAUDE.md:3997`).
5. Is de grens van drie opgeloste meldingen per dag ergens afgedwongen buiten de repo?
6. Mogen collega's met alleen `offerte.lezen` in Opvolgen de naam van de leverancier zien (knelpunt 8)?
7. Moet een stagiair Kies je dashboard kunnen gebruiken op `app.` (knelpunt 18)?

## Buiten de code

- Hoeveel dossiers, inkoopvragen, meldingen, check-ins en keuzes er in productie staan: niet onderzocht.
- De inhoud van `LEVERANCIERS` (`kantoor/leveranciers.mjs`, module kantoor-motor): niet gelezen.

## Niet onderzocht

- De rest van `kantoor/motor.mjs`, `kantoor/routes.mjs`, `kantoor/kern.mjs` en `kantoor/bronnen.mjs` buiten de genoemde regels (module kantoor-motor).
- Het scherm van Feedback in het portaal buiten de genoemde regels (`portaal/portaal.js:1501-1670`), de schil buiten `dzt-schil.js:650-800`, `kies/scherm.js` buiten de kop en de twee aanroepen; `sales/schermen.js` buiten `dossierKaart`.
- Wat `POST /api/offerteconcept` met een concept doet (module sales).
- Hoe de server een antwoord met `bestand` uitlevert (KTH-28).
- Of de servicewerker of een wachtrij een melding laat wachten zonder verbinding.
- De plannen in `plannen/` waar de code naar verwijst (buiten de repo).
