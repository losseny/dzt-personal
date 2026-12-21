# MLK-08 Folders kiezen om te syncen

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** naast de Inbox kiest de gebruiker eigen Gmail-labels en Verzonden om mee te nemen. Een nieuw gekozen folder wordt eenmalig aangevuld: Verzonden 48 uur terug, een eigen label een jaar.
- **Stand in v1:** achter de flag `mail.gmail` (false): `labels` en `kiesLabels` roepen `enabled` aan (`mail/gmail/index.mjs:406`, `mail/gmail/index.mjs:415`). `[gecontroleerd]`.
- **Wie:** wie de mailbox verbond, als editor (`mail/gmail/index.mjs:407`, `mail/gmail/index.mjs:418`).
- **Schermen:** Command `#mail/instellingen`, Folders kiezen; alleen bij een verbonden gewone mailbox (`app.js:4261-4282`, `app.js:4390`).
- **Routes, functie of taak:** `GET /api/v1/mailboxes/:id/labels` (`mail/routes.mjs:695`); `POST /api/v1/mailboxes/:id/labels` (`mail/routes.mjs:696`); `labels`, `kiesLabels` (`mail/gmail/index.mjs:405-428`); `listLabels` (`mail/gmail/client.mjs:107-112`); het aanvullen in `sync` (`mail/gmail/index.mjs:307-314`, `mail/gmail/index.mjs:345-358`).
- **Regels:** de lijst toont alleen eigen labels en `SENT` (als Verzonden), met wat gekozen is (`mail/gmail/index.mjs:408-410`). Hooguit 50 id's, alleen tekst (`mail/gmail/index.mjs:414`); alleen id's die Gmail nu teruggeeft, anders `gmail_unknown_label` (`mail/gmail/index.mjs:415-416`). Wat niet meer gekozen is, gaat uit `mail_sync_labels`; wat nieuw is, komt in `aanvul_labels` en de volgende poging is meteen (`mail/gmail/index.mjs:420-424`). Audit `gmail.folders_chosen` (`mail/gmail/index.mjs:425`). Aanvullen gebeurt pas na een bijgewerkte delta in dezelfde ronde (`mail/gmail/index.mjs:376-377`); Verzonden met `aanvul_sent_dagen` of 2 dagen, een ander label 365 dagen (`mail/gmail/index.mjs:310`). Na de laatste folder worden alle regel-uitkomsten van die mailbox gewist, zodat de regels opnieuw kijken (`mail/gmail/index.mjs:352-353`). Een bericht in een gekozen folder telt als bron, net als de Inbox (`mail/gmail/index.mjs:218-219`).
- **Gegevens:** schrijft `mail_sync_labels`, `gmail_sync_state`, `audit_events`, `mail_regel_stand` (wissen).
- **Toets:** `mail/toets.mjs:300` (folders kiezen om te syncen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /mailboxes/:id/labels'`, `'POST /mailboxes/:id/labels'` | `mail/routes.mjs:695`, `mail/routes.mjs:696` |
| `labels`, `kiesLabels`, het aanvullen in `sync` | `mail/gmail/index.mjs:405`, `mail/gmail/index.mjs:413`, `mail/gmail/index.mjs:307` |
| `folderKeuze` | `app.js:4261` |
