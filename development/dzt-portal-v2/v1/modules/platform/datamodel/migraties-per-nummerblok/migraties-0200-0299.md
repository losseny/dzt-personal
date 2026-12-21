# Datamodel: migraties 200 tot en met 299

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Uit een telling over de bestanden. Maakt = `CREATE TABLE`; Wijzigt = `ALTER TABLE` op een tabel die het bestand niet zelf maakt; F = aantal `CREATE FUNCTION`; T = aantal `CREATE TRIGGER`; Vlaggen = aantal rijen voor `feature_flag`; Rechten = aantal rijen voor `rol_permissie`; Terug = er is een bestand met dezelfde naam in `migraties/terug/`.

| Migratie | Regels | Maakt | Wijzigt | F | T | Vlaggen | Rechten | Terug | Groep |
|---|---|---|---|---|---|---|---|---|---|
| `201-kantoor.sql` | 62 | `kantoor_bericht`, `kantoor_open`, `kantoor_schrijft`, `kantoor_teller`, `kantoor_afgewezen`, `kantoor_gemeld` |  |  |  | 2 | 1 |  | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `202-kantoor-les.sql` | 12 | `kantoor_les` |  |  |  |  |  |  | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `203-kantoor-lead.sql` | 23 | `kantoor_lead` |  |  |  |  |  |  | [DAT-22](../functionaliteiten/sales/dat-22-sales-kansen-en-acquisitie.md) |
| `204-kantoor-over.sql` | 4 |  | `kantoor_bericht` |  |  |  |  |  | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `205-kantoor-lead-vervolg.sql` | 13 |  | `kantoor_lead` |  |  |  |  |  | [DAT-22](../functionaliteiten/sales/dat-22-sales-kansen-en-acquisitie.md) |
| `206-kantoor-onderzoek.sql` | 4 |  | `kantoor_bericht` |  |  |  |  |  | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `207-open.sql` | 12 | `linear_stil` | `kantoor_bericht` |  |  |  |  |  | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `208-open-rust.sql` | 9 | `open_rust` |  |  |  |  |  |  | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
