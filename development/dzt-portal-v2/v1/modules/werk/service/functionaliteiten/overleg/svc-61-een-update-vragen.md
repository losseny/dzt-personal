# SVC-61 Een update vragen (Vraag update)

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het team vraagt de eigenaar van een stuk werk (ticket, dev-item of projecttaak) om een update, met hooguit één korte vraag. Het verzoek staat in een eigen tabel en is geen regel in de tijdlijn: het telt niet als voortgang, een stil ticket blijft stil tot het antwoord er is (`werk/overleg.mjs:6-7`). De eigenaar krijgt een inboxmelding. Een regel, geen AI (`werk/overleg.mjs:3`).
- **Stand in v1:** achter de flags `werk` en `werk.schrijver`: de route roept `schrijven` aan (`werk/overleg.mjs:159`, `werk/routes.mjs:116-124`); `werk.schrijver` begint false (`migraties/1091-werk-schrijver.sql:6`). Lezen per projecttaak alleen achter `werk` (`werk/overleg.mjs:192`). `[gecontroleerd]`.
- **Wie:** vragen: `werk.gebruiken`; `schrijven` geeft `mag(ik, 'werk.gebruiken')` terug en de route eist dat (`werk/routes.mjs:116-124`, `werk/overleg.mjs:159`). Een stagiair (`werk.eigen`) krijgt 404. Lezen per projecttaak: `werk.gebruiken` (`werk/overleg.mjs:192`). Het agent-account nooit (`werk/routes.mjs:117`).
- **Schermen:** Werk, Wie doet wat: per regel de knop Vraag update met een blad met één veld van hooguit 300 tekens; de knop staat uit op je eigen werk; zonder eigenaar staat er "Eerst toewijzen:"; staat er al een verzoek open, dan een label met wie het vroeg (`werk/scherm.js:3319-3324`, `werk/scherm.js:3326-3330`). Het ticketdetail krijgt de laatste drie verzoeken mee als `updatevraag` (`werk/routes.mjs:403`). Buiten Service: de Home van het portaal heeft een knop Vraag update bij de radar (`portaal/portaal.js:143`, zie [koppelingen](../../koppelingen.md)).
- **Routes, functie of taak:** `POST /api/werkupdate` (`werk/overleg.mjs:158-178`); `GET /api/werkupdate?soort=&id=` (`werk/overleg.mjs:191-195`) met `openVraag` (`werk/overleg.mjs:23-27`); `doel` zoekt het werk achter het verzoek (`werk/overleg.mjs:30-38`). De routes hangen in `maakWerkRoutes` (`werk/routes.mjs:20`, `werk/routes.mjs:248`).
- **Regels:**
  - Soort `werkitem` of `projectstap` met een geldig id; de vraag is leeg of hooguit 300 tekens (`werk/overleg.mjs:19`, `werk/overleg.mjs:160-161`, `migraties/1168-service-los.sql:16`, `migraties/1168-service-los.sql:20`).
  - Het werk bestaat (anders 404), is open (anders 409), heeft een eigenaar (anders 409 "wijs het eerst toe") en die eigenaar is niet de vrager (anders 400) (`werk/overleg.mjs:162-166`).
  - Een werkitem van soort `taak` telt niet als werk (`werk/overleg.mjs:20`, `werk/overleg.mjs:33`). Een projecttaak is open als de status niet `klaar` is en het project niet afgerond (`werk/overleg.mjs:35`).
  - Hooguit één open verzoek per stuk werk: de unieke index op `(soort, doel_id)` zolang `beantwoord` leeg is; een tweede klik geeft het bestaande verzoek terug met `al: true` en meldt niet opnieuw (`migraties/1168-service-los.sql:27`, `werk/overleg.mjs:167-174`). Is het verzoek tussen de botsing en het lezen net beantwoord, dan 409 (`werk/overleg.mjs:170-172`).
  - Inboxmelding van soort `update` aan de eigenaar met de vaste sleutel `updatevraag:<id>`; de link gaat naar Service bij een ticket en naar Projecten bij een dev-item of projecttaak (`werk/overleg.mjs:175`, `werk/overleg.mjs:33`, `werk/overleg.mjs:37`, `migraties/1168-service-los.sql:29-30`).
  - Audit `werk.updatevraag` met het id van het verzoek en de ontvanger (`werk/overleg.mjs:176`).
  - Lezen geeft de laatste drie verzoeken op dat stuk werk, nieuwste eerst, met naam van vrager, ontvanger en beantwoorder (`werk/overleg.mjs:22-27`).
- **Gegevens:** schrijft `werk_updatevraag`, `audit_event`; roept `inbox_meld` en `inbox_naam` aan; leest `werkitem`, `projectstap`, `project`, `gebruiker`.
- **Toets:** `werk/toets-service.mjs` (blok "Wie doet wat: badges zijn de lijst; de snelle acties; vraag update", `werk/toets-service.mjs:216`; onder meer 409 zonder eigenaar, 400 op eigen werk en een tweede verzoek, `werk/toets-service.mjs:233-237`).
- **Zekerheid:** `[gecontroleerd]`. Tot 21 december 2026 beschreven in de module projecten als PRJ-51.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werkupdate'`, `'GET /api/werkupdate'` | `werk/overleg.mjs:158`, `werk/overleg.mjs:191` |
| `doel`, `openVraag` | `werk/overleg.mjs:30`, `werk/overleg.mjs:23` |
| `vraagUpdate` (Wie doet wat) | `werk/scherm.js:3319` |
| `updatevraag` in het ticketdetail | `werk/routes.mjs:403` |
| tabel en unieke index | `migraties/1168-service-los.sql:14-28` |
