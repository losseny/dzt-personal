# Datamodel: migraties 1400 tot en met 1499

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Uit een telling over de bestanden. Maakt = `CREATE TABLE`; Wijzigt = `ALTER TABLE` op een tabel die het bestand niet zelf maakt; F = aantal `CREATE FUNCTION`; T = aantal `CREATE TRIGGER`; Vlaggen = aantal rijen voor `feature_flag`; Rechten = aantal rijen voor `rol_permissie`; Terug = er is een bestand met dezelfde naam in `migraties/terug/`.

| Migratie | Regels | Maakt | Wijzigt | F | T | Vlaggen | Rechten | Terug | Groep |
|---|---|---|---|---|---|---|---|---|---|
| `1400-project-docmap.sql` | 14 | `project_docmap` |  |  |  |  |  |  | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `1405-mail-ronde.sql` | 22 | `mail_ronde_log` |  |  |  | 2 |  | ja | [DAT-34](../functionaliteiten/mail-en-communicatie/dat-34-mail-kern.md) |
| `1410-inkooporder.sql` | 34 | `inkooporder` |  |  |  |  |  |  | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |
| `1415-kennis-bijlagen.sql` | 30 | `kennis_bijlage` |  |  |  | 2 |  | ja | [DAT-41](../functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md) |
| `1420-projectdoc-punten.sql` | 46 | `projectdoc_punt`, `projectdoc_versie` | `projectdoc` |  |  | 1 |  | ja | [DAT-32](../functionaliteiten/werk/dat-32-projectdocumentatie.md) |
| `1425-neryx-documentatie.sql` | 43 | `neryx_box`, `neryx_waarneming` | `projectdoc`, `projectdoc_versie` |  |  | 2 |  | ja | [DAT-32](../functionaliteiten/werk/dat-32-projectdocumentatie.md) |
| `1430-klantstand-en-zicht.sql` | 19 |  | `klant_document`, `voortgang_bron` | 1 | 1 |  |  | ja | [DAT-27](../functionaliteiten/klanten/dat-27-klanten-en-klantdossier.md), [DAT-40](../functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md) |
| `1431-escalatie-mail.sql` | 9 |  |  |  |  | 1 |  | ja |  |
| `1435-securitybot.sql` | 80 | `advisory`, `advisory_treffer`, `projectdoc_software`, `beveiliging_cursor` | `werkitem` |  |  | 2 |  |  | [DAT-14](../functionaliteiten/platform/dat-14-beveiliging.md), [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1436-chat-koppelbaar.sql` | 13 |  | `chat_gesprek` |  |  | 1 |  | ja | [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) |
| `1437-gmail-reactie.sql` | 6 |  |  |  |  |  |  |  |  |
| `1438-gmail-reactie-bestaand.sql` | 7 |  |  |  |  |  |  |  |  |
| `1439-chat-slack.sql` | 20 | `chat_reactie` | `chat_bericht` |  |  |  |  | ja | [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) |
| `1445-securitybot-melding.sql` | 39 | `beveiliging_dagmail` | `advisory_treffer`, `inbox`, `mail_drafts` |  |  | 1 |  |  | [DAT-14](../functionaliteiten/platform/dat-14-beveiliging.md), [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md), [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md) |
| `1448-inkoop-label-verplaatst.sql` | 6 |  | `inkoopfactuur` |  |  |  |  | ja | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |
| `1452-gmail-reactie-van-ander.sql` | 6 |  |  |  |  |  |  |  |  |
| `1455-triage-bel-zonder-dennie.sql` | 13 |  |  | 1 |  |  |  | ja |  |
| `1456-triage-filter.sql` | 22 |  |  | 1 |  |  |  | ja |  |
| `1460-securitybot-voorstel-uit.sql` | 7 |  |  |  |  | 1 |  |  |  |
| `1465-toegang-verbinding.sql` | 21 | `toegang_verbinding` |  |  |  |  |  |  | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1470-licenties-overzicht.sql` | 37 | `licentie_herinnering` | `inbox`, `licentie` |  |  |  |  | ja | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md), [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) |
| `1475-kantoor-herinnering.sql` | 7 |  | `locatie_aanwezig` |  |  |  |  |  | [DAT-42](../functionaliteiten/kantoor-en-team/dat-42-locatie-en-aanwezigheid.md) |
| `1480-wie-is-waar.sql` | 24 | `wieiswaar_stand`, `wieiswaar_bron` |  |  |  |  |  |  | [DAT-42](../functionaliteiten/kantoor-en-team/dat-42-locatie-en-aanwezigheid.md) |
| `1485-securitybot-teammail.sql` | 27 | `beveiliging_teammail` |  |  |  | 1 |  |  | [DAT-14](../functionaliteiten/platform/dat-14-beveiliging.md) |
| `1490-licentie-addon-slc.sql` | 5 |  | `licentie` |  |  |  |  | ja | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
| `1495-licentie-mail.sql` | 19 | `licentie_mail` |  |  |  | 1 |  | ja | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
