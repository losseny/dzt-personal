# MLK-10 Verzonden eenmalig verder terug aanvullen

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op een gekozen dag haalt de sync Verzonden eenmalig verder terug dan de gewone 48 uur, zodat oudere gesprekken als beantwoord herkend worden.
- **Stand in v1:** aan, maar alleen als iemand het verzoek zet met het beheerscript (`scripts/mail.mjs:61-70`) en de mailbox Verzonden als folder heeft (`mail/verzonden.mjs:17`, `mail/verzonden.mjs:26`). De migratie zette het verzoek eenmalig op 60 dagen vanaf 20 oktober 2026 (`migraties/130-mail-stil.sql:14`). `[gecontroleerd]`.
- **Wie:** wie het script `npm run mail -- verzonden` draait (`scripts/mail.mjs:61-62`); geen recht in de app.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `vraagVerzonden` (`mail/verzonden.mjs:11-18`); `plaatsVerzonden`, aangeroepen in elke tik van `mail-sync` (`mail/verzonden.mjs:21-27`, `server.mjs:1850`); het lezen in `sync` (`mail/gmail/index.mjs:310`, `mail/gmail/index.mjs:349-350`).
- **Regels:** 1 tot 365 dagen; de datum moet een echte kalenderdag zijn (`mail/verzonden.mjs:12-15`). Op of na die dag zet `plaatsVerzonden` SENT achteraan in `aanvul_labels` met het aantal dagen en de volgende poging op nu (`mail/verzonden.mjs:22-26`). Als SENT klaar is, wordt `aanvul_sent_dagen` weer leeg (`mail/gmail/index.mjs:349-350`).
- **Gegevens:** schrijft `gmail_sync_state`; leest `mail_sync_labels`.
- **Toets:** `mail/toets.mjs:2721`, `mail/toets.mjs:2807-2808`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `vraagVerzonden`, `plaatsVerzonden` | `mail/verzonden.mjs:11`, `mail/verzonden.mjs:21` |
