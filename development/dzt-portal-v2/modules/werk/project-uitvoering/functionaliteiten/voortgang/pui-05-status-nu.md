# PUI-05 Status nu: status-PDF en mailvoorstel

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de beheerder maakt een status-PDF van de voortgang in Reports bij het project; met een ontvanger komt er ook een mailvoorstel in Command.
- **Stand in v1:** achter de flag `voortgang` (true). Er wordt niets verstuurd (commentaar `voortgang/routes.mjs:6-8`). `[gecontroleerd]`.
- **Wie:** de eigenaar of de projectleider (`voortgang/routes.mjs:199`).
- **Schermen:** knop Status nu in het vak Voortgang, alleen met items (`werk/scherm.js:3695`).
- **Routes, functie of taak:** `POST /api/voortgang/:id/status` (`voortgang/routes.mjs:196-205`); `maakStatus` (`voortgang/routes.mjs:115-140`), `statusHtml` (`voortgang/voortgang.mjs:94-108`), `mailTekst` (`voortgang/voortgang.mjs:111-123`).
- **Regels:**
  - Zonder items 409 (`voortgang/routes.mjs:201`).
  - De PDF komt in `klant_document` met soort `rapport`, bron `voortgang` en titel `Progress <project> vN` of `Voortgang <project> vN` met een oplopend nummer (`voortgang/routes.mjs:118-122`, `voortgang/voortgang.mjs:90`). Dezelfde PDF geeft hetzelfde document (`voortgang/routes.mjs:120-122`).
  - De PDF toont tellingen, per groep als er meer groepen zijn, plus alle items zonder notitie (`voortgang/voortgang.mjs:93-108`).
  - Een voortgangsdocument krijgt zicht `openbaar` (`migraties/1430-klantstand-en-zicht.sql:16`).
  - Het mailvoorstel: alleen met een ontvanger die op dat moment nog contactpersoon is en als de eigenaar een mailbox met de rol `editor` heeft; anders een code `geen_ontvanger`, `ontvanger_geen_contact` of `geen_mailbox` (`voortgang/routes.mjs:125-129`, `voortgang/routes.mjs:108-109`).
  - Eén voorstel per project per dag (sleutel `voortgang-<project>-<dag>`); een tweede status op dezelfde dag zet alleen de nieuwe bijlage zolang het concept nog niet in Gmail staat (`voortgang/routes.mjs:130-137`). Het concept krijgt `bron = 'ai'` en `voorstel = 'voortgang'` (`voortgang/routes.mjs:138`).
  - De mailtekst is vast, Nederlands of Engels, zonder model (`voortgang/voortgang.mjs:110-123`).
  - `voortgang_bron.laatste_status` wordt de dag (`voortgang/routes.mjs:124`). Audit `document.opgeslagen` en `voortgang.status` (`voortgang/routes.mjs:123`, `voortgang/routes.mjs:203`).
- **Gegevens:** schrijft `klant_document`, `voortgang_bron`, `mail_drafts`; leest `klant_contact`, `app_users`, `mailbox_grants`, `mailboxes`, `gebruiker`.
- **Toets:** `voortgang/toets.mjs:150`, `voortgang/toets.mjs:181`.
- **Zekerheid:** `[gecontroleerd]`; `mail/concepten.mjs` (`maak`, `bewaar`) niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/voortgang/:id/status'`, `maakStatus`, `mailboxVan` | `voortgang/routes.mjs:196`, `voortgang/routes.mjs:115`, `voortgang/routes.mjs:108` |
| `statusHtml`, `mailTekst`, `titelVan` | `voortgang/voortgang.mjs:94`, `voortgang/voortgang.mjs:111`, `voortgang/voortgang.mjs:90` |
