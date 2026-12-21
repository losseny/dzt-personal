# PRJ-51 Een update vragen (Vraag update)

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Verplaatst (21 december 2026):** het bestand `werk/overleg.mjs` hoort sinds het besluit van Losseny van 21 december 2026 bij de module service; de beschrijving staat nu in [svc-61-een-update-vragen.md](../../../service/functionaliteiten/overleg/svc-61-een-update-vragen.md). De tekst hieronder is de beschrijving van voor de verplaatsing.

- **Wat:** het team vraagt de eigenaar van een stuk werk (ticket, dev-item of projecttaak) om een update, met hooguit één korte vraag. Het verzoek is geen regel in de tijdlijn en telt niet als voortgang. De eigenaar krijgt een inboxmelding.
- **Stand in v1:** alleen met de vlaggen `werk` en `werk.schrijver` (`schrijven`, `werk/routes.mjs:121-125`, `werk/overleg.mjs:159`); `werk.schrijver` begint uit (`migraties/1091-werk-schrijver.sql:6`).
- **Wie:** vragen: `werk.gebruiken` (de functie `schrijven` geeft `werk.gebruiken` terug, `werk/routes.mjs:116-124`, `werk/overleg.mjs:159`). Lezen per projecttaak: `werk.gebruiken` (`werk/overleg.mjs:192`).
- **Schermen:** Werk, Wie doet wat: per regel de knop Vraag update met een blad (`vraagUpdate`, `werk/scherm.js:3319-3324`, `werk/scherm.js:3326-3330`); het portaal (`portaal/portaal.js:143`).
- **Routes, functie of taak:** `POST /api/werkupdate` (`werk/overleg.mjs:158-178`); `GET /api/werkupdate` (met `?soort=&id=`) (`werk/overleg.mjs:191-195`), met `openVraag` (`werk/overleg.mjs:23-27`). De routes worden via `maakWerkRoutes` aangeboden (`werk/routes.mjs:248`).
- **Regels:**
  - Soort `werkitem` of `projectstap`; vraag hooguit 300 tekens (`werk/overleg.mjs:19`, `werk/overleg.mjs:160-161`).
  - Het werk bestaat, is open, heeft een eigenaar en die eigenaar is niet de vrager (`werk/overleg.mjs:162-166`). Een werkitem van soort `taak` (archief uit Linear) telt niet (`werk/overleg.mjs:33`).
  - Hooguit één open verzoek per stuk werk; een tweede klik geeft het bestaande terug met `al` en meldt niet opnieuw (`werk/overleg.mjs:167-174`, `migraties/1168-service-los.sql:27`).
  - Inboxmelding met een vaste sleutel `updatevraag:<id>` naar Service of Projecten (`werk/overleg.mjs:175`, `werk/overleg.mjs:33`, `werk/overleg.mjs:37`). Audit `werk.updatevraag` (`werk/overleg.mjs:176`).
  - Lezen geeft de laatste drie verzoeken, nieuwste eerst (`werk/overleg.mjs:22-27`).
- **Gegevens:** schrijft `werk_updatevraag`, `audit_event`; roept `inbox_meld` aan; leest `werkitem`, `projectstap`, `project`, `gebruiker`.
- **Toets:** `werk/toets-service.mjs:216`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werkupdate'`, `'GET /api/werkupdate'`, `doel`, `openVraag` | `werk/overleg.mjs:158`, `werk/overleg.mjs:191`, `werk/overleg.mjs:30`, `werk/overleg.mjs:23` |
| `vraagUpdate` | `werk/scherm.js:3319` |
