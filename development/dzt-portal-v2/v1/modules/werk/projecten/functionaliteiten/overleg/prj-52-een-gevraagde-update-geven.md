# PRJ-52 Een gevraagde update geven

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Verplaatst (21 december 2026):** het bestand `werk/overleg.mjs` hoort sinds het besluit van Losseny van 21 december 2026 bij de module service; de beschrijving staat nu in [svc-62-een-gevraagde-update-geven.md](../../../service/functionaliteiten/overleg/svc-62-een-gevraagde-update-geven.md). De tekst hieronder is de beschrijving van voor de verplaatsing.

- **Wat:** de open verzoeken aan jou staan bovenaan Mijn werk met een antwoordveld. Het antwoord sluit het verzoek en komt als opmerking bij het werk; de vrager krijgt een inboxmelding.
- **Stand in v1:** lezen met de vlag `werk`; antwoorden ook met `werk.schrijver` (`werk/overleg.mjs:182`, `werk/overleg.mjs:203`).
- **Wie:** lezen: `werk.gebruiken` of `werk.eigen`, alleen de verzoeken over werk dat nu op je naam staat (`werk/routes.mjs:116-119`, `werk/overleg.mjs:183-185`). Antwoorden: wie het werk nu heeft, of het team (`werk/overleg.mjs:206`). Een stagiair mag beide (`server.mjs:337`).
- **Schermen:** Werk, Mijn werk, kaart Update gevraagd (`werk/scherm.js:416-420`); het antwoord (`werk/scherm.js:1252`).
- **Routes, functie of taak:** `GET /api/werkupdates` (`werk/overleg.mjs:181-189`); `POST /api/werkupdate/:id/antwoord` (`werk/overleg.mjs:201-219`).
- **Regels:**
  - Lezen: alleen open verzoeken op open werk (`werk/overleg.mjs:184-187`).
  - Antwoorden: 1 tot 4000 tekens; een tweede antwoord geeft 409 (`werk/overleg.mjs:207-208`). Bij een ticket een interne notitie in `werkbericht`; bij een projecttaak een opmerking in `projectstap_opmerking`, afgekapt op 4000 (`werk/overleg.mjs:211-215`). Inboxmelding `updateantwoord:<id>` aan de vrager en audit `werk.updateantwoord` (`werk/overleg.mjs:216-217`).
- **Gegevens:** schrijft `werk_updatevraag`, `werkbericht`, `werkitem.gewijzigd`, `projectstap_opmerking`, `audit_event`.
- **Toets:** `werk/toets-service.mjs:216`; `werk/toets-offline.mjs:24`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/werkupdates'`, `'POST /api/werkupdate/:id/antwoord'` | `werk/overleg.mjs:181`, `werk/overleg.mjs:201` |
| `updKaart`, `antwoordVeld` | `werk/scherm.js:418` |
