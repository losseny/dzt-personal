# MLK-43 Relaties zoeken en het relatiebeeld

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** relaties per e-mailadres, met het domein als bedrijf en collega bij het eigen domein; zoeken op naam, bedrijf of e-mail; veel contact deze week. Per relatie een beeld met open werk, Je wacht op en de laatste gesprekken, per 20 verder terug.
- **Stand in v1:** aan (`mail/routes.mjs:467-472`, `mail/routes.mjs:690`). Het vak "Keten, offerte en notities" zegt "Volgt" (`app.js:6334-6335`). `[gecontroleerd]`.
- **Wie:** wie een grant heeft.
- **Schermen:** Command `#relatie` en `#relatie/<adres>` (`app.js:6281-6340`); de naam op een kaart in de werklijst (`app.js:5405`, `app.js:5411`).
- **Routes, functie of taak:** `GET /api/v1/relaties?q=` (`mail/routes.mjs:690`); `GET /api/v1/relaties/<adres>?voor=` (`mail/routes.mjs:467-472`); `relaties` (`mail/werklijst.mjs:409-418`); `relatiebeeld` (`mail/werklijst.mjs:421-448`); `relatieVan` (`mail/werklijst.mjs:158-162`).
- **Regels:** contact telt de laatste 90 dagen: wie schreef (niet weggezet, geen ruis) en aan wie de gebruiker schreef (`mail/werklijst.mjs:381-397`). Automatische adressen vallen weg (`mail/werklijst.mjs:38`, `mail/werklijst.mjs:416`). Gratis maildomeinen worden geen bedrijf (`mail/werklijst.mjs:36-37`, `mail/werklijst.mjs:161`). Zoeken tot 100 tekens; hooguit 30 resultaten (`mail/werklijst.mjs:409-410`). De sleutel van het beeld moet een e-mailadres zijn; zonder gesprekken 404 (`mail/routes.mjs:468-470`, `mail/werklijst.mjs:423`, `mail/werklijst.mjs:429`). Alleen gesprekken met stand `werk` tonen hun items (`mail/werklijst.mjs:431-433`). Per 20 gesprekken met `?voor=` (`mail/werklijst.mjs:444-446`). Het eigen adres is nooit de supportmailbox (`mail/werklijst.mjs:405-406`).
- **Gegevens:** leest `mail_messages`, `mail_threads`, `mailbox_grants`, `mailboxes`, `mail_regel_stand`, `mail_bak`, `mail_werkitem`.
- **Toets:** `mail/toets.mjs:845-851`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `relaties`, `relatiebeeld`, `relatieVan`, `CONTACT`, `VRIJ` | `mail/werklijst.mjs:409`, `mail/werklijst.mjs:421`, `mail/werklijst.mjs:158`, `mail/werklijst.mjs:381`, `mail/werklijst.mjs:36` |
| `toonRelatie`, `toonRelatiebeeld`, `relatieZoeker` | `app.js:6281`, `app.js:6296`, `app.js:6269` |
