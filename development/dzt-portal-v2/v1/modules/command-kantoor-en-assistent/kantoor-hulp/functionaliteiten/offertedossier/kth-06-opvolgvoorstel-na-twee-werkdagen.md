# KTH-06 Opvolgvoorstel na twee werkdagen zonder antwoord

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** heeft een leverancier twee werkdagen na de verzending niet geantwoord, dan maakt het systeem één opvolgmail als antwoord aan allen in dat gesprek. Sinds 30 oktober 2026 (commentaar in de code) is dat een voorstel in DZT Mail dat niet in Gmail staat; de klik van de eigenaar in de stapel zet het in Gmail.
- **Stand in v1:** achter het beleid `opvolgconcept` in `mail_actie_beleid` (uit, schaduw of aan); beginwaarde `schaduw` (`migraties/510-offertedossier.sql:32`). Zonder rij geldt `uit` (`kantoor/dossier.mjs:37`). In de schaduw wordt alleen vastgelegd dat het zou gebeuren (`opvolg_code = 'schaduw'`, `kantoor/dossier.mjs:87-89`). Welke stand in productie geldt is `[onbekend]`.
- **Wie:** geen gebruiker; de ronde draait als de eigenaar (`kantoor/dossier.mjs:46`).
- **Schermen:** geen eigen scherm. Het voorstel komt in Concepten (de stapel van DZT Mail, module mail); de kaart van KTH-01 toont "zou opvolgen" of "opgevolgd" (`sales/schermen.js:2227`).
- **Routes, functie of taak:** `dossierRonde`, stap 3 (`kantoor/dossier.mjs:79-94`); `maakOpvolgconcept` met `voorstel: true` (`kantoor/dossier.mjs:149-179`, `kantoor/dossier.mjs:91`).
- **Regels:**
  - Alleen op een werkdag tussen 08:00 en 20:00 en niet in de rust van de eigenaar (`werkStil`, `kantoor/dossier.mjs:50`, `kantoor/dossier.mjs:81`, `push.mjs:16`, `push.mjs:107`). Buiten die tijd schuift het door naar de volgende werkochtend (`kantoor/dossier.mjs:49`).
  - Een inkoopvraag op `wacht`, `opvolgen_op` op of voor vandaag, nog niet opgevolgd, bij een offerte in concept en met een gesprek in DZT Mail (`kantoor/dossier.mjs:83-85`).
  - Eerst vastleggen, dan het concept: `opvolg_op` wordt gezet vóór het concept, zodat een crash geen tweede geeft (`kantoor/dossier.mjs:79`, `kantoor/dossier.mjs:87-88`).
  - Het concept is `reply_all` op het eerste uitgaande bericht in het gesprek (`kantoor/dossier.mjs:151`, `kantoor/dossier.mjs:163`), met de vaste tekst `opvolgTekst`: de aanhef van de leverancier uit `LEVERANCIERS` en twee vaste zinnen (`kantoor/dossier.mjs:35`, `kantoor/dossier.mjs:40`). De handtekening zet DZT Mail eronder (`kantoor/dossier.mjs:39`, `kantoor/dossier.mjs:166`).
  - Geen tweede concept: staat er al een concept in dat gesprek dat niet van een eigen halve poging is, dan `al_concept` (`kantoor/dossier.mjs:157-159`). Is de leverancier intussen niet meer op `wacht`, dan `al_antwoord` (`kantoor/dossier.mjs:156`). De idempotentiesleutel hangt aan inkoopvraag en tekst (`kantoor/dossier.mjs:162`).
  - Het concept krijgt `mail_drafts.voorstel = 'opvolg'` en gaat niet naar Gmail (`kantoor/dossier.mjs:168-169`); daarna teruglezen (`kantoor/dossier.mjs:170-171`). De uitkomst staat als code in `opvolg_code` (`kantoor/dossier.mjs:174`).
  - Er gaat een push via `pushDennie` (`kantoor/dossier.mjs:93`). De motor stuurt die alleen met een push-configuratie en de flag `cc.push.opvolging` (`kantoor/motor.mjs:1152-1154`); de server start de motor met `push: null` (`server.mjs:1814-1816`), dus er gaat geen push. `[gecontroleerd]`
  - Nooit versturen (`kantoor/dossier.mjs:14`).
- **Gegevens:** leest `offerte_inkoop`, `offerte`, `mail_threads`, `mail_messages`, `mail_drafts`, `mail_actie_beleid`; schrijft `offerte_inkoop.opvolg_op` en `opvolg_code`, `mail_drafts.voorstel`; maakt een concept via DZT Mail (`mailRoep`, `kantoor/dossier.mjs:19`).
- **Toets:** `kantoor/toets-dossier.mjs:95-113`.
- **Zekerheid:** `[gecontroleerd]`; de stand van het beleid in productie `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `dossierRonde` stap 3 | `kantoor/dossier.mjs:79` |
| `maakOpvolgconcept`, `opvolgTekst`, `sleutelVan`, `beleidVan` | `kantoor/dossier.mjs:149`, `kantoor/dossier.mjs:40`, `kantoor/dossier.mjs:36`, `kantoor/dossier.mjs:37` |
| `pushDennie` in de motor | `kantoor/motor.mjs:1152`, `kantoor/motor.mjs:1171` |
