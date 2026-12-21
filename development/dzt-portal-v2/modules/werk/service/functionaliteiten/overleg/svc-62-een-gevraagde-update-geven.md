# SVC-62 Een gevraagde update geven

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de open verzoeken om een update over werk dat nu op jouw naam staat, staan bovenaan Mijn werk met een antwoordveld. Het antwoord sluit het verzoek en komt als opmerking bij het werk (dat telt wel als voortgang); de vrager krijgt een inboxmelding (`werk/overleg.mjs:7`, `werk/overleg.mjs:197-200`).
- **Stand in v1:** lezen achter `werk` (`werk/overleg.mjs:182`, `werk/routes.mjs:116-118`); antwoorden ook achter `werk.schrijver` (`werk/overleg.mjs:203`), beginwaarde false (`migraties/1091-werk-schrijver.sql:6`). `[gecontroleerd]`.
- **Wie:** lezen: `werk.gebruiken` of `werk.eigen`; alleen de verzoeken over werk dat nu op je eigen naam staat (`werk/routes.mjs:116-119`, `werk/overleg.mjs:183-185`). Antwoorden: wie het werk nu heeft, of iedereen met `werk.gebruiken`; niet wie het werk vroeger had (`werk/overleg.mjs:202`, `werk/overleg.mjs:206`). Een stagiair mag beide routes (`server.mjs:337`).
- **Schermen:** Werk, Mijn werk: de kaart Update gevraagd met per verzoek de titel, wie het vroeg, wanneer en de vraag (`werk/scherm.js:416-420`); het antwoordveld met de knop Geef update, hooguit 4000 tekens (`werk/scherm.js:1248-1253`).
- **Routes, functie of taak:** `GET /api/werkupdates` (`werk/overleg.mjs:181-189`); `POST /api/werkupdate/:id/antwoord` (`werk/overleg.mjs:201-219`).
- **Regels:**
  - Lezen: alleen open verzoeken (`beantwoord` leeg) op werk dat nu op jouw naam staat en nog open is, oudste eerst (`werk/overleg.mjs:183-187`). Het verzoek volgt het werk: is het intussen aan jou toegewezen, dan zie je het ook als het aan een ander gevraagd was (`werk/overleg.mjs:180`, `werk/overleg.mjs:184-185`).
  - Antwoorden: het verzoek wordt vergrendeld met `FOR UPDATE`; een tweede antwoord geeft 409; de tekst is 1 tot 4000 tekens (`werk/overleg.mjs:204`, `werk/overleg.mjs:207-208`, `migraties/1168-service-los.sql:22`).
  - Het antwoord komt als regel "Update (op de vraag: …): …" bij het werk: bij een werkitem een interne `notitie` in `werkbericht` en `werkitem.gewijzigd` op nu; bij een projecttaak een opmerking in `projectstap_opmerking`, afgekapt op 4000 tekens (`werk/overleg.mjs:211-215`).
  - Inboxmelding van soort `update` aan de vrager met de vaste sleutel `updateantwoord:<id>`; audit `werk.updateantwoord` (`werk/overleg.mjs:216-217`).
- **Gegevens:** schrijft `werk_updatevraag` (`antwoord`, `beantwoord`, `beantwoord_door`), `werkbericht`, `werkitem.gewijzigd`, `projectstap_opmerking`, `audit_event`; roept `inbox_meld` aan; leest `werkitem`, `projectstap`, `project`, `gebruiker`.
- **Toets:** `werk/toets-service.mjs` (de ontvanger ziet het verzoek, antwoord, tweede antwoord 409, ook op een projecttaak, `werk/toets-service.mjs:242-251`); `werk/toets-offline.mjs:24` (`/api/werkupdates` mag offline bewaard worden).
- **Zekerheid:** `[gecontroleerd]`. Tot 21 december 2026 beschreven in de module projecten als PRJ-52.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/werkupdates'`, `'POST /api/werkupdate/:id/antwoord'` | `werk/overleg.mjs:181`, `werk/overleg.mjs:201` |
| `updKaart` (Mijn werk), `antwoordVeld` | `werk/scherm.js:418`, `werk/scherm.js:1248` |
| De routes voor een stagiair | `server.mjs:337` |
