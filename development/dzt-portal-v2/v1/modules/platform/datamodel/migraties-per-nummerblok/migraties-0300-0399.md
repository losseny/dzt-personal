# Datamodel: migraties 300 tot en met 399

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Uit een telling over de bestanden. Maakt = `CREATE TABLE`; Wijzigt = `ALTER TABLE` op een tabel die het bestand niet zelf maakt; F = aantal `CREATE FUNCTION`; T = aantal `CREATE TRIGGER`; Vlaggen = aantal rijen voor `feature_flag`; Rechten = aantal rijen voor `rol_permissie`; Terug = er is een bestand met dezelfde naam in `migraties/terug/`.

| Migratie | Regels | Maakt | Wijzigt | F | T | Vlaggen | Rechten | Terug | Groep |
|---|---|---|---|---|---|---|---|---|---|
| `301-ketens.sql` | 10 | `kantoor_recht` |  |  |  |  |  |  | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `302-keten-mail.sql` | 11 | `keten_mail` |  |  |  |  |  |  | [DAT-37](../functionaliteiten/mail-en-communicatie/dat-37-mail-naar-werk.md) |
| `303-mail-sync.sql` | 6 |  |  |  |  | 1 |  |  |  |
| `304-keten-vanzelf.sql` | 6 |  |  |  |  | 2 |  |  |  |
