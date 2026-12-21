# MLK-02 Mailboxen en hun stand lezen

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de lijst van mailboxen waarop de gebruiker een grant heeft, met per mailbox de stand van de verbinding en de sync: verbonden, eerste import bezig, laatste geslaagde sync, volgende poging, foutcode, aantal fouten, gekozen folders en wat nog wordt aangevuld, archief en support. Daarbij of Gmail aan staat, of het is ingericht en of de gebruiker mailboxen mag aanwijzen.
- **Stand in v1:** aan (`mail/routes.mjs:564-565`). `[gecontroleerd]`.
- **Wie:** wie een grant heeft (`mailbox_grants`); `canRegister` is `mail.beheer` (`mail/routes.mjs:565`).
- **Schermen:** Command `#mail/instellingen` (MLK-11); de lijst in Command (`app.js:3463`, `app.js:3348-3352`); het losse venster `/mail` (`mailclient/scherm.js:32-38`); de teller in het menu (MLK-46).
- **Routes, functie of taak:** `GET /api/v1/mailboxes` (`mail/routes.mjs:564`); `GET /api/v1/mailboxes/:id/status` (`mail/routes.mjs:621-625`); `mailboxen` (`mail/routes.mjs:165-176`).
- **Regels:** alleen mailboxen met een grant van deze actor (`mail/routes.mjs:169-171`). `importing` is waar als de verbinding `connected` is en de sync niet in `delta` staat (`mail/routes.mjs:173`). De foutcode is die van de sync, anders die van de verbinding (`mail/routes.mjs:174`). Een status van een mailbox zonder grant geeft 404 (`mail/routes.mjs:622-623`). `gmail.enabled` komt vers uit de vlag `mail.gmail` (`mail/routes.mjs:564`).
- **Gegevens:** leest `mailbox_grants`, `mailboxes`, `gmail_connections`, `gmail_sync_state`, `mail_sync_labels`.
- **Toets:** `mail/toets.mjs:155` (fase 2: verbinden).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `mailboxen`, `'GET /mailboxes'`, `'GET /mailboxes/:id/status'` | `mail/routes.mjs:165`, `mail/routes.mjs:564`, `mail/routes.mjs:621` |
