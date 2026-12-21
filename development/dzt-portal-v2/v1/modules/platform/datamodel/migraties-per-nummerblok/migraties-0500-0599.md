# Datamodel: migraties 500 tot en met 599

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Uit een telling over de bestanden. Maakt = `CREATE TABLE`; Wijzigt = `ALTER TABLE` op een tabel die het bestand niet zelf maakt; F = aantal `CREATE FUNCTION`; T = aantal `CREATE TRIGGER`; Vlaggen = aantal rijen voor `feature_flag`; Rechten = aantal rijen voor `rol_permissie`; Terug = er is een bestand met dezelfde naam in `migraties/terug/`.

| Migratie | Regels | Maakt | Wijzigt | F | T | Vlaggen | Rechten | Terug | Groep |
|---|---|---|---|---|---|---|---|---|---|
| `501-meldingen.sql` | 15 | `push_dag` |  |  |  | 1 |  |  | [DAT-13](../functionaliteiten/platform/dat-13-push-en-meldingen.md) |
| `502-fit.sql` | 159 | `personal_fit.programs`, `personal_fit.sessions`, `personal_fit.calendar_links`, `personal_fit.checkins`, `personal_fit.commands`, `personal_fit.sync_state` |  |  |  | 1 |  |  | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `503-fit-coach.sql` | 9 |  | `push_dag` |  |  | 2 |  |  | [DAT-13](../functionaliteiten/platform/dat-13-push-en-meldingen.md) |
| `504-opvolgen.sql` | 17 | `deal_opvolging` |  |  |  | 1 |  |  | [DAT-22](../functionaliteiten/sales/dat-22-sales-kansen-en-acquisitie.md) |
| `505-triage.sql` | 16 | `triage_actie` |  |  |  | 2 |  |  | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `507-kantoor-offerte.sql` | 9 |  | `kantoor_gemeld`, `kantoor_open` |  |  | 2 |  |  | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `508-kantoor-afgehandeld.sql` | 7 |  | `kantoor_gemeld` |  |  | 1 |  |  | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `509-kantoor-prijsaanvraag.sql` | 6 |  | `kantoor_gemeld`, `kantoor_open` |  |  |  |  |  | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `510-offertedossier.sql` | 36 | `offerte_inkoop` | `kantoor_gemeld`, `mail_actie_beleid`, `offerte` |  |  | 1 |  |  | [DAT-23](../functionaliteiten/sales/dat-23-offertes.md), [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md), [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `511-bundels.sql` | 29 | `push_urgent` | `push_dag` |  |  |  |  |  | [DAT-13](../functionaliteiten/platform/dat-13-push-en-meldingen.md) |
| `512-bundels-nacht.sql` | 7 |  | `push_urgent` |  |  |  |  |  | [DAT-13](../functionaliteiten/platform/dat-13-push-en-meldingen.md) |
| `513-push-vertrek.sql` | 26 | `push_vertrek` |  |  |  | 1 |  |  | [DAT-13](../functionaliteiten/platform/dat-13-push-en-meldingen.md) |
| `514-kantoor-prive.sql` | 3 |  | `kantoor_bericht` |  |  |  |  |  | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `515-kantoor-meeting.sql` | 5 |  | `kantoor_bericht` |  |  |  |  |  | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `599-mail-potlood-beleid.sql` | 10 |  | `mail_actie_beleid` |  |  |  |  |  | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
