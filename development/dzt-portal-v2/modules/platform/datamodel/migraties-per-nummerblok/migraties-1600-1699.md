# Datamodel: migraties 1600 tot en met 1699

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Uit een telling over de bestanden. Maakt = `CREATE TABLE`; Wijzigt = `ALTER TABLE` op een tabel die het bestand niet zelf maakt; F = aantal `CREATE FUNCTION`; T = aantal `CREATE TRIGGER`; Vlaggen = aantal rijen voor `feature_flag`; Rechten = aantal rijen voor `rol_permissie`; Terug = er is een bestand met dezelfde naam in `migraties/terug/`.

| Migratie | Regels | Maakt | Wijzigt | F | T | Vlaggen | Rechten | Terug | Groep |
|---|---|---|---|---|---|---|---|---|---|
| `1611-inlog-fouten.sql` | 13 | `inlog_fout` |  |  |  |  |  |  | [DAT-09](../functionaliteiten/platform/dat-09-identiteit-rollen-en-rechten.md) |
| `1612-klanttoestel-30-dagen.sql` | 4 |  |  |  |  |  |  |  |  |
| `1613-webaanvraag-afgekeurd.sql` | 8 | `web_aanvraag_afgekeurd` |  |  |  |  |  |  | [DAT-22](../functionaliteiten/sales/dat-22-sales-kansen-en-acquisitie.md) |
| `1640-regel-link-https.sql` | 7 |  | `regel_treffer` |  |  |  |  | ja | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `1650-autovacuum-drukke-tabellen.sql` | 14 |  | `command_receipt`, `inbox`, `instelling`, `mail_messages`, `mail_regel_stand`, `mail_threads`, `project`, `todo`, `werkitem` |  |  |  |  | ja | [DAT-10](../functionaliteiten/platform/dat-10-audit-en-idempotentie.md), [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md), [DAT-11](../functionaliteiten/platform/dat-11-vlaggen-en-instellingen.md), [DAT-34](../functionaliteiten/mail-en-communicatie/dat-34-mail-kern.md), [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md), [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md), [DAT-37](../functionaliteiten/mail-en-communicatie/dat-37-mail-naar-werk.md), [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
