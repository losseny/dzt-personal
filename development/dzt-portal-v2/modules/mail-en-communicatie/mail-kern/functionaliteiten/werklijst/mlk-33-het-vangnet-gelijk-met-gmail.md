# MLK-33 Het vangnet: gelijk met Gmail

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** loopt DZT gelijk met Gmail? De server vergelijkt de geschiedenis-id van Gmail met die van de sync en meldt de achterstand in minuten, de laatste mail in DZT en in Gmail. Daarbij de stand van elke mail van vandaag: klaar, werk, weggezet (met reden), beantwoord of nog niet beoordeeld.
- **Stand in v1:** aan voor de route (`mail/routes.mjs:653-655`); de vergelijking zelf vraagt `mail.gmail` (`mail/gmail/index.mjs:521`). `[gecontroleerd]`.
- **Wie:** `editor` van een verbonden gewone mailbox (`mail/werklijst.mjs:118-121`).
- **Schermen:** de kop van de werklijst met Vergelijk nu en Nu ophalen (`app.js:5938-5997`, `app.js:5920-5932`); de eindstaat (`app.js:6186-6195`).
- **Routes, functie of taak:** `GET /api/v1/vangnet` (`mail/routes.mjs:653`); `POST /api/v1/vangnet/vergelijk` (`mail/routes.mjs:655`); `vangnet` (`mail/werklijst.mjs:117-155`); `standVandaag` (`mail/werklijst.mjs:106-110`); `gelijkMetGmail` (`mail/gmail/index.mjs:520-531`); `laatsteInbox` (`mail/gmail/client.mjs:133-135`).
- **Regels:** gelijk als de sync in delta staat en zijn history-id minstens die van Gmail is (`mail/gmail/index.mjs:525`). `achter_sinds` onthoudt wanneer het verschil voor het eerst gezien is (`mail/gmail/index.mjs:526-527`). De vergelijking per mailbox wordt een minuut in het geheugen bewaard; Vergelijk nu haalt hem vers (`mail/werklijst.mjs:35`, `mail/werklijst.mjs:126`). Achter telt pas vanaf `ACHTER_NA_MIN` (3) minuten (`mail/werklijst.mjs:32`, `mail/werklijst.mjs:136`). De stand per mail volgt `STAND`: klaar, niet meer in de Inbox (ook klaar), de eigen keuze Ter info of Spam of de afzenderregel, open werkitems, beantwoord, de regels of de AI van deze versie, anders nog niet beoordeeld (`mail/werklijst.mjs:41-71`). De supportmailbox telt niet mee (`mail/werklijst.mjs:119`).
- **Gegevens:** leest `mailbox_grants`, `mailboxes`, `gmail_connections`, `gmail_sync_state`, `mail_threads`, `mail_messages`, `mail_bak`, `mail_afzender_regels`, `mail_regel_stand`, `mail_weging`, `mail_werkitem`, `mail_bak_correcties`; schrijft `gmail_sync_state` (`gmail_history_id`, `gelijk_op`, `achter_sinds`).
- **Toets:** `mail/toets.mjs:357-358`, `mail/toets.mjs:812`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `vangnet`, `standVandaag`, `STAND`, `VAN`, `ACHTER_NA_MIN` | `mail/werklijst.mjs:117`, `mail/werklijst.mjs:106`, `mail/werklijst.mjs:58`, `mail/werklijst.mjs:72`, `mail/werklijst.mjs:32` |
| `gelijkMetGmail`, `laatsteInbox` | `mail/gmail/index.mjs:520`, `mail/gmail/client.mjs:133` |
| `vangnetKop`, `syncRegel` (puur) | `app.js:5938`, `mailweergave.js:522` |
