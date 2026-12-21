# MLK-13 Een Gmail-folder als lijst

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een gekozen Gmail-folder (MLK-08) als eigen lijst, alleen lezen, zonder bakken of knoppen.
- **Stand in v1:** aan (`mail/routes.mjs:693`). `[gecontroleerd]`.
- **Wie:** wie een grant heeft op de mailbox.
- **Schermen:** Command `#mail`, de chips van de Gmail-folders (`app.js:3464`, `app.js:3498-3499`); rijen zonder bakknoppen (`app.js:3475`).
- **Routes, functie of taak:** `GET /api/v1/inbox?filter=label&mailboxId=&labelId=&cursor=` (`mail/routes.mjs:693`); `folderLijst` (`mail/routes.mjs:291-323`).
- **Regels:** `labelId` alleen letters, cijfers, `_` en `-`, hooguit 100 tekens (`mail/routes.mjs:294`). Het nieuwste bericht met dat label, niet in spam of prullenbak, ook uitgaand (`mail/routes.mjs:311-312`). Pagina's van 50 met een eigen cursor (`mail/routes.mjs:296-300`, `mail/routes.mjs:313-322`). `needsReview` is altijd false en er is geen taak (`mail/routes.mjs:321`).
- **Gegevens:** leest `mail_threads`, `mail_messages`, `mail_sync_labels`, `mailbox_grants`, `mail_read_receipts`.
- **Toets:** `mail/toets.mjs:318-324`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `folderLijst` | `mail/routes.mjs:291` |
